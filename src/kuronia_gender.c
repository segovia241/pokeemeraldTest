#include "global.h"
#include "kuronia_gender.h"
#include "bg.h"
#include "gpu_regs.h"
#include "main.h"
#include "menu.h"
#include "menu_helpers.h"
#include "palette.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// See kuronia_gender.h. The art and the timeline come from tools/kuronia/gender_screen.py.
//
// As in Tessera, the look of each of the two is a point of one animation, the timeline: a pose is a time in it, and
// going to a pose is travelling the timeline, forwards or backwards, to its time. The figures are written to OAM by
// hand, eight pieces each with a palette of its own, on one affine matrix per figure. Each band is a background whose
// two offsets change every line (that is how its height shrinks), by a DMA at each h-blank. The bar at the foot is
// see-through and the figures fade, both through BLDALPHA: its value changes at the bar's first line.

struct GenderFrame
{
    s16 tip;            // where the band's point is
    u16 bandStep;       // 256 / the band's height
    u8 bandLit;
    u8 bodyLit;
    s16 x, top;         // the figure's middle and its top
    u16 bodyStep;       // 256 / the figure's size
    u8 opacity;         // of 16
};

#include "data/kuronia_gender_timeline.h"

enum { BOY, GIRL, BOTH };
enum { POSE_IDLE, POSE_FRONT, POSE_BACK, POSE_CHOSEN, POSE_DISMISSED };
enum { STATE_OPENING, STATE_PRESENTING, STATE_CHOOSING, STATE_DECIDING, STATE_CONFIRMING, STATE_LEAVING };
enum { C_NONE, C_BAR, C_TEXT, C_SHADOW, C_BUTTON, C_EDGE };
enum { WIN_BAR, WIN_BUTTONS };

#define BAR_Y        130
#define BAND_MIDDLE  64
#define BAND_TOP     14
#define BAND_BOTTOM  114
#define BAND_WIDTH   272
#define FIGURE_TILES 448
#define PIECES       8
#define PAL_BANDS    2
#define PAL_BACKDROP 10

// the poses' times in the timeline, from Tessera's option scenes, in frames
static const u8 sPoseTimes[BOTH][5] =
{
    [BOY]  = {[POSE_IDLE] = 60, [POSE_FRONT] = 50, [POSE_BACK] = 70, [POSE_CHOSEN] = 0, [POSE_DISMISSED] = 120},
    [GIRL] = {[POSE_IDLE] = 60, [POSE_FRONT] = 70, [POSE_BACK] = 50, [POSE_CHOSEN] = 120, [POSE_DISMISSED] = 0},
};

static const u32 sFigureGfx[BOTH][FIGURE_TILES * TILE_SIZE_4BPP / 4] = {INCBIN_U32("graphics/kuronia/gender/boy.4bpp"), INCBIN_U32("graphics/kuronia/gender/girl.4bpp")};
static const u16 sFigurePals[BOTH][2 * PIECES * 16] = {INCBIN_U16("graphics/kuronia/gender/boy.bin"), INCBIN_U16("graphics/kuronia/gender/girl.bin")};
static const u32 sSceneGfx[] = INCBIN_U32("graphics/kuronia/gender/scene.4bpp");
static const u32 sBandMaps[BOTH][1024] = {INCBIN_U32("graphics/kuronia/gender/band_boy.bin"), INCBIN_U32("graphics/kuronia/gender/band_girl.bin")};
static const u16 sBandPals[] = INCBIN_U16("graphics/kuronia/gender/bands.bin");       // four lit and four dim, for each
static const u16 sBackdropMap[] = INCBIN_U16("graphics/kuronia/gender/backdrop.bin");
static const u16 sBackdropPal[] = INCBIN_U16("graphics/kuronia/gender/backdrop_pal.bin");
// The bar's color is laid whole over 3/16 of what is behind, so it is a little darker than Tessera's; the letters pass white
static const u16 sTextPal[16] = {[C_BAR] = RGB(1, 2, 4), [C_TEXT] = RGB(30, 30, 30), [C_SHADOW] = RGB(8, 8, 8), [C_BUTTON] = RGB(3, 5, 7), [C_EDGE] = RGB(14, 17, 18)};
static const u16 sBarSolid = RGB(1, 3, 5);

// Global so that the translations' tables can name them (translations/*.txt). Tessera's own texts.
const u8 gKGenderText_Prompt[] = _("Are you a boy? Or are you a girl?");
const u8 gKGenderText_ConfirmBoy[] = _("So, you're a boy, are you?");
const u8 gKGenderText_ConfirmGirl[] = _("So, you're a girl, are you?");
const u8 gKGenderText_Yes[] = _("Yes");
const u8 gKGenderText_No[] = _("No");

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 0 },
    { .bg = 1, .charBaseIndex = 1, .mapBaseIndex = 26, .screenSize = 1, .priority = 2 },
    { .bg = 2, .charBaseIndex = 1, .mapBaseIndex = 28, .screenSize = 1, .priority = 2 },
    { .bg = 3, .charBaseIndex = 1, .mapBaseIndex = 30, .priority = 3 },
};
static const struct WindowTemplate sWindows[] =
{
    [WIN_BAR]     = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 16, .width = 30, .height = 4, .paletteNum = 0, .baseBlock = 1 },
    [WIN_BUTTONS] = { .bg = 0, .tilemapLeft = 21, .tilemapTop = 9, .width = 9, .height = 7, .paletteNum = 0, .baseBlock = 121 },
    DUMMY_WIN_TEMPLATE
};

struct LineOffsets { u16 boyX, boyY, girlX, girlY; };

static EWRAM_DATA struct
{
    struct LineOffsets lines[2][DISPLAY_HEIGHT + 1];    // one shown while the other is written
    MainCallback callback;
    u8 shown;
    bool8 ready;
    u8 state;
    u8 front;
    bool8 no;
    u8 openTime;
    u8 time[BOTH], target[BOTH];
    u8 bandLit[BOTH], bodyLit[BOTH];
    u16 blend;          // over the bar
    u16 barBlend;
} sG = {0};

static void SetPose(u32 who, u32 pose)
{
    sG.target[who] = sPoseTimes[who][pose];
}

static void PoseFront(void)
{
    SetPose(sG.front, POSE_FRONT);
    SetPose(sG.front ^ 1, POSE_BACK);
}

static bool32 Settled(void)
{
    return sG.time[BOY] == sG.target[BOY] && sG.time[GIRL] == sG.target[GIRL];
}

static void DrawBar(const u8 *text, bool32 solid)
{
    static const u8 sColors[3] = {TEXT_COLOR_TRANSPARENT, C_TEXT, C_SHADOW};
    u16 color = solid ? sBarSolid : sTextPal[C_BAR];

    LoadPalette(&color, BG_PLTT_ID(0) + C_BAR, sizeof(color));
    sG.barBlend = solid ? BLDALPHA_BLEND(16, 0) : BLDALPHA_BLEND(16, 3);
    FillWindowPixelBuffer(WIN_BAR, PIXEL_FILL(C_NONE));
    FillWindowPixelRect(WIN_BAR, PIXEL_FILL(C_BAR), 0, BAR_Y - 128, DISPLAY_WIDTH, DISPLAY_HEIGHT - BAR_Y);
    AddTextPrinterParameterized3(WIN_BAR, FONT_NORMAL, 8, BAR_Y - 128 + 7, sColors, TEXT_SKIP_DRAW, text);
    CopyWindowToVram(WIN_BAR, COPYWIN_GFX);
}

static void DrawButtons(bool32 shown)
{
    static const u8 sColors[3] = {TEXT_COLOR_TRANSPARENT, C_TEXT, C_SHADOW};
    static const u8 *const sLabels[] = {gKGenderText_Yes, gKGenderText_No};
    u32 i;

    FillWindowPixelBuffer(WIN_BUTTONS, PIXEL_FILL(C_NONE));
    for (i = 0; shown && i < ARRAY_COUNT(sLabels); i++)
    {
        u32 y = 8 + i * 24;

        FillWindowPixelRect(WIN_BUTTONS, PIXEL_FILL(i == sG.no ? C_TEXT : C_EDGE), 8, y, 56, 22);
        FillWindowPixelRect(WIN_BUTTONS, PIXEL_FILL(C_BUTTON), 9, y + 1, 54, 20);
        AddTextPrinterParameterized3(WIN_BUTTONS, FONT_NORMAL, 8 + (56 - GetStringWidth(FONT_NORMAL, sLabels[i], 0)) / 2, y + 3, sColors, TEXT_SKIP_DRAW, sLabels[i]);
    }
    CopyWindowToVram(WIN_BUTTONS, COPYWIN_GFX);
}

static void PlaceFigure(struct OamData *oam, u32 who, const struct GenderFrame *frame)
{
    static const u8 sMiddles[] = {32, 96, 160, 208};
    bool32 hidden = (frame->opacity == 0);
    u32 i;

    for (i = 0; i < PIECES; i++, oam++)
    {
        bool32 low = (i >= 6);
        s32 x = frame->x + ((i % 2) ? 32 : -32) * 256 / frame->bodyStep - 32;
        s32 y = frame->top + sMiddles[i / 2] * 256 / frame->bodyStep - (low ? 16 : 32);

        if (hidden || x <= -64 || x >= DISPLAY_WIDTH || y <= -64 || y >= DISPLAY_HEIGHT)
        {
            oam->y = DISPLAY_HEIGHT;
            oam->x = DISPLAY_WIDTH + 64;
            oam->affineMode = ST_OAM_AFFINE_ERASE;
            continue;
        }
        oam->affineMode = ST_OAM_AFFINE_NORMAL;
        oam->objMode = frame->opacity < 16 ? ST_OAM_OBJ_BLEND : ST_OAM_OBJ_NORMAL;
        oam->bpp = ST_OAM_4BPP;
        oam->mosaic = FALSE;
        oam->shape = low ? SPRITE_SHAPE(64x32) : SPRITE_SHAPE(64x64);
        oam->size = low ? SPRITE_SIZE(64x32) : SPRITE_SIZE(64x64);
        oam->x = x;
        oam->y = y;
        oam->matrixNum = who;
        oam->tileNum = who * FIGURE_TILES + i * 64 - (i == 7 ? 32 : 0);
        oam->priority = 1;
        oam->paletteNum = who * PIECES + i;
    }
    gMain.oamBuffer[who * 4 + 0].affineParam = frame->bodyStep;
    gMain.oamBuffer[who * 4 + 1].affineParam = 0;
    gMain.oamBuffer[who * 4 + 2].affineParam = 0;
    gMain.oamBuffer[who * 4 + 3].affineParam = frame->bodyStep;
}

// The scene as each of the two's time has it.
static void Place(void)
{
    const struct GenderFrame *frames[BOTH];
    struct LineOffsets *lines = sG.lines[sG.shown ^ 1];
    u32 who, line, over, opacity = 16;
    u16 x[BOTH];

    for (who = BOY; who < BOTH; who++)
    {
        const struct GenderFrame *frame = sG.state == STATE_OPENING ? &sTimeline_Open[who][sG.openTime] : &sTimeline_Choose[who][sG.time[who]];

        frames[who] = frame;
        if (sG.bandLit[who] != frame->bandLit)
        {
            sG.bandLit[who] = frame->bandLit;
            LoadPalette(&sBandPals[(who * 2 + !frame->bandLit) * 4 * 16], BG_PLTT_ID(PAL_BANDS + who * 4), 4 * PLTT_SIZE_4BPP);
        }
        if (sG.bodyLit[who] != frame->bodyLit)
        {
            sG.bodyLit[who] = frame->bodyLit;
            LoadPalette(&sFigurePals[who][!frame->bodyLit * PIECES * 16], OBJ_PLTT_ID(who * PIECES), PIECES * PLTT_SIZE_4BPP);
        }
        if (frame->opacity != 0 && frame->opacity < opacity)
            opacity = frame->opacity;
    }
    // past the screen's edge a band stays where none of it shows: the map would come round again
    x[BOY] = BAND_WIDTH - 1 - max(frames[BOY]->tip, 0);
    x[GIRL] = frames[GIRL]->tip >= DISPLAY_WIDTH ? BAND_WIDTH : -frames[GIRL]->tip;
    for (line = 0; line < DISPLAY_HEIGHT; line++)
    {
        s32 source = BAND_MIDDLE + ((s32)line - BAND_MIDDLE) * frames[BOY]->bandStep / 256;

        if (source < BAND_TOP || source >= BAND_BOTTOM)
            source = 0;
        lines[line].boyX = x[BOY];
        lines[line].boyY = source - line;
        source = BAND_MIDDLE + ((s32)line - BAND_MIDDLE) * frames[GIRL]->bandStep / 256;
        if (source < BAND_TOP || source >= BAND_BOTTOM)
            source = 0;
        lines[line].girlX = x[GIRL];
        lines[line].girlY = source - line;
    }
    lines[DISPLAY_HEIGHT] = lines[0];
    over = frames[GIRL]->bodyLit ? GIRL : BOY;      // the lit one before the dim one
    PlaceFigure(&gMain.oamBuffer[0], over, frames[over]);
    PlaceFigure(&gMain.oamBuffer[PIECES], over ^ 1, frames[over ^ 1]);
    sG.blend = BLDALPHA_BLEND(opacity, 16 - opacity);
    sG.ready = TRUE;
}

static void HBlankCB_KGender(void)
{
    if (REG_VCOUNT == BAR_Y - 1)
        REG_BLDALPHA = sG.barBlend;
}

static void VBlankCB_KGender(void)
{
    const struct LineOffsets *lines;

    if (sG.ready)
    {
        sG.shown ^= 1;
        sG.ready = FALSE;
        LoadOam();
    }
    TransferPlttBuffer();
    REG_BLDALPHA = sG.blend;
    lines = sG.lines[sG.shown];
    DmaStop(0);
    REG_BG1HOFS = lines[0].boyX;
    REG_BG1VOFS = lines[0].boyY;
    REG_BG2HOFS = lines[0].girlX;
    REG_BG2VOFS = lines[0].girlY;
    DmaSet(0, &lines[1], &REG_BG1HOFS, ((DMA_ENABLE | DMA_START_HBLANK | DMA_REPEAT | DMA_DEST_RELOAD | DMA_SRC_INC | DMA_32BIT) << 16) | (sizeof(struct LineOffsets) / 4));
}

static void Leave(void)
{
    MainCallback callback = sG.callback;

    SetVBlankCallback(NULL);
    SetHBlankCallback(NULL);
    DisableInterrupts(INTR_FLAG_HBLANK);
    DmaStop(0);
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDALPHA, 0);
    FreeAllWindowBuffers();
    ResetSpriteData();
    FreeAllSpritePalettes();
    SetMainCallback2(callback);
}

static void Answer(bool32 yes)
{
    PlaySE(SE_SELECT);
    if (yes)
    {
        gSaveBlock2Ptr->playerGender = sG.front == BOY ? MALE : FEMALE;
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        sG.state = STATE_LEAVING;
        return;
    }
    // Back to the choice with the same one in front, straight to its pose. Tessera goes by the idle pose and puts the
    // first one in front: the timeline then runs past the pose and comes back, so the other one lights up for a moment,
    // and whoever had chosen the girl finds the boy in front.
    DrawButtons(FALSE);
    DrawBar(gKGenderText_Prompt, FALSE);
    PoseFront();
    sG.state = STATE_PRESENTING;
}

static void HandleState(void)
{
    if (sG.state == STATE_LEAVING)
        return;
    if (sG.state == STATE_OPENING)
    {
        if (sG.openTime < ARRAY_COUNT(sTimeline_Open[0]) - 1)
        {
            sG.openTime++;
            return;
        }
        PoseFront();
        sG.state = STATE_PRESENTING;
        return;
    }
    if (!Settled())
        return;
    switch (sG.state)
    {
    case STATE_PRESENTING:
        sG.state = STATE_CHOOSING;
        break;
    case STATE_CHOOSING:
        if (JOY_NEW(A_BUTTON | START_BUTTON))
        {
            PlaySE(SE_SELECT);
            SetPose(sG.front, POSE_CHOSEN);
            SetPose(sG.front ^ 1, POSE_DISMISSED);
            sG.state = STATE_DECIDING;
        }
        else if ((JOY_NEW(DPAD_LEFT) && sG.front == GIRL) || (JOY_NEW(DPAD_RIGHT) && sG.front == BOY))
        {
            PlaySE(SE_SELECT);
            sG.front ^= 1;
            PoseFront();
            sG.state = STATE_PRESENTING;
        }
        break;
    case STATE_DECIDING:
        sG.no = FALSE;
        DrawBar(sG.front == BOY ? gKGenderText_ConfirmBoy : gKGenderText_ConfirmGirl, TRUE);
        DrawButtons(TRUE);
        sG.state = STATE_CONFIRMING;
        break;
    case STATE_CONFIRMING:
        if (JOY_NEW(A_BUTTON))
            Answer(!sG.no);
        else if (JOY_NEW(B_BUTTON))
            Answer(FALSE);
        else if (JOY_NEW(DPAD_ANY))
        {
            PlaySE(SE_SELECT);
            sG.no ^= 1;
            DrawButtons(TRUE);
        }
        break;
    }
}

static void CB2_KGender(void)
{
    u32 who;

    if (sG.state == STATE_LEAVING && !gPaletteFade.active)
    {
        Leave();
        return;
    }
    for (who = BOY; who < BOTH; who++)
    {
        if (sG.time[who] < sG.target[who])
            sG.time[who]++;
        else if (sG.time[who] > sG.target[who])
            sG.time[who]--;
    }
    HandleState();
    if (!sG.ready)
        Place();
    RunTextPrinters();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void CB2_KGenderInit(void)
{
    u32 who;

    SetVBlankHBlankCallbacksToNull();
    ResetVramOamAndBgCntRegs();
    ClearScheduledBgCopiesToVram();
    ScanlineEffect_Stop();
    ResetPaletteFade();
    gPaletteFade.bufferTransferDisabled = TRUE;
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetTasks();
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    ResetAllBgsCoordinates();
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    SetGpuReg(REG_OFFSET_WININ, 0);
    SetGpuReg(REG_OFFSET_WINOUT, 0);
    LoadPalette(sTextPal, BG_PLTT_ID(0), sizeof(sTextPal));
    LoadPalette(sBackdropPal, BG_PLTT_ID(PAL_BACKDROP), sizeof(sBackdropPal));
    CpuCopy32(sSceneGfx, (void *)BG_CHAR_ADDR(1), sizeof(sSceneGfx));
    for (who = BOY; who < BOTH; who++)
    {
        CpuCopy32(sFigureGfx[who], (void *)OBJ_VRAM0 + who * FIGURE_TILES * TILE_SIZE_4BPP, sizeof(sFigureGfx[0]));
        CpuCopy32(sBandMaps[who], (void *)BG_SCREEN_ADDR(26 + who * 2), sizeof(sBandMaps[0]));
        sG.time[who] = sG.target[who] = sPoseTimes[who][POSE_IDLE];
        sG.bandLit[who] = sG.bodyLit[who] = 0xFF;   // so that Place loads them
    }
    for (who = 0; who < BG_SCREEN_SIZE / 2; who++)
        ((u16 *)BG_SCREEN_ADDR(30))[who] = sBackdropMap[who] | (PAL_BACKDROP << 12);
    PutWindowTilemap(WIN_BAR);
    PutWindowTilemap(WIN_BUTTONS);
    DrawBar(gKGenderText_Prompt, FALSE);
    DrawButtons(FALSE);
    ScheduleBgCopyTilemapToVram(0);
    Place();
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG0 | BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_BG1 | BLDCNT_TGT2_BG2 | BLDCNT_TGT2_BG3 | BLDCNT_TGT2_OBJ | BLDCNT_TGT2_BD);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    ShowBg(1);
    ShowBg(2);
    ShowBg(3);
    gPaletteFade.bufferTransferDisabled = FALSE;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetHBlankCallback(HBlankCB_KGender);
    SetVBlankCallback(VBlankCB_KGender);
    EnableInterrupts(INTR_FLAG_HBLANK);
    SetMainCallback2(CB2_KGender);
}

void KGender_Open(MainCallback callback)
{
    memset(&sG, 0, sizeof(sG));
    sG.callback = callback;
    sG.front = gSaveBlock2Ptr->playerGender == FEMALE ? GIRL : BOY;     // coming back to it, the one chosen before is in front
    SetMainCallback2(CB2_KGenderInit);
}
