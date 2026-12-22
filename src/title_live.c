#include "global.h"
#include "main.h"
#include "palette.h"
#include "gpu_regs.h"
#include "task.h"
#include "sprite.h"
#include "trig.h"
#include "random.h"
#include "scanline_effect.h"
#include "sound.h"
#include "m4a.h"
#include "main_menu.h"
#include "title_live.h"
#include "constants/songs.h"
#include "constants/rgb.h"
#include "data/title_live.h"

// The title screen, drawn by the console itself (73 KB of graphics, written by tools/title_mock/title_live.py):
//
//   BG3  the still picture: sky, the dark world and its ring, horizon, water (8bpp)
//   BG2  a texture of light lines that scrolls one way   } added to what is under them (alpha blend)
//   BG1  a second one that scrolls the other way         } and shown only inside the disc (window 0)
//   sprites: the logo (three 64x64, 256 colors), the version, PRESS START,
//            a glint that turns on the ring, motes of light that drift up
//
// Three things change on every line of the screen, in the HBlank interrupt:
//   - the left and right edge of window 0, which makes it a disc
//   - the strength of the blend: a band of stronger light sweeps down the disc
//   - BG3's sideways offset below the horizon: the water moves

#define TAG_LOGO    0x1000
#define TAG_VERSION 0x1001
#define TAG_PRESS   0x1002
#define TAG_MOTE    0x1003
#define TAG_GLINT   0x1004

#define PAL_VERSION 14      // OBJ palettes of the 16-color sprites (the logo uses colors 1..223 directly)
#define PAL_LIGHT   15
#define PAL_TEX1    14      // BG palettes of the two textures
#define PAL_TEX2    15

#define TEX_CHAR_BASE   3   // the textures' tiles: 256 + 256, 4bpp
#define BACK_MAP_BASE   19  // after the picture's 600 tiles
#define TEX1_MAP_BASE   20
#define TEX2_MAP_BASE   21

#define NUM_MOTES 10
#define SWEEP_FRAMES 270    // how often the band of light goes down the disc

static const u32 sBackTiles[] = INCBIN_U32("graphics/title_live/back_tiles.bin");
static const u16 sBackMap[] = INCBIN_U16("graphics/title_live/back_map.bin");
static const u32 sTexTiles[] = INCBIN_U32("graphics/title_live/tex_tiles.bin");
static const u16 sBgPalette[] = INCBIN_U16("graphics/title_live/bg.pal.bin");
static const u16 sObjPalette[] = INCBIN_U16("graphics/title_live/obj.pal.bin");
static const u32 sLogoGfx[] = INCBIN_U32("graphics/title_live/logo.bin");
static const u32 sVersionGfx[] = INCBIN_U32("graphics/title_live/version.bin");
static const u32 sPressGfx[] = INCBIN_U32("graphics/title_live/press.bin");
static const u32 sMoteGfx[] = INCBIN_U32("graphics/title_live/mote.bin");
static const u32 sGlintGfx[] = INCBIN_U32("graphics/title_live/glint.bin");

static EWRAM_DATA u16 sBlendLines[DISPLAY_HEIGHT] = {0};
static EWRAM_DATA u16 sWaterLines[DISPLAY_HEIGHT] = {0};
static EWRAM_DATA u16 sTimer = 0;
static EWRAM_DATA bool8 sLeaving = FALSE;

static void CB2_TitleLive(void);
static void SpriteCB_Logo(struct Sprite *sprite);
static void SpriteCB_Version(struct Sprite *sprite);
static void SpriteCB_Press(struct Sprite *sprite);
static void SpriteCB_Mote(struct Sprite *sprite);

static const struct SpriteSheet sSpriteSheets[] =
{
    {(const u8 *)sLogoGfx, sizeof(sLogoGfx), TAG_LOGO},     // first: 8bpp tiles must start on an even tile
    {(const u8 *)sVersionGfx, sizeof(sVersionGfx), TAG_VERSION},
    {(const u8 *)sPressGfx, sizeof(sPressGfx), TAG_PRESS},
    {(const u8 *)sMoteGfx, sizeof(sMoteGfx), TAG_MOTE},
    {(const u8 *)sGlintGfx, sizeof(sGlintGfx), TAG_GLINT},
    {}
};

// Each part of a wide picture is one "animation" of a single frame
#define PART(name, tile) static const union AnimCmd name[] = { ANIMCMD_FRAME(tile, 1), ANIMCMD_END }
PART(sAnim_Logo0, 0);
PART(sAnim_Logo1, 128);
PART(sAnim_Logo2, 256);
PART(sAnim_Wide0, 0);
PART(sAnim_Wide1, 32);
PART(sAnim_Small0, 0);
PART(sAnim_Small1, 4);
PART(sAnim_Small2, 8);

static const union AnimCmd *const sAnims_Logo[] = {sAnim_Logo0, sAnim_Logo1, sAnim_Logo2};
static const union AnimCmd *const sAnims_Version[] = {sAnim_Wide0, sAnim_Wide1};
static const union AnimCmd *const sAnims_Press[] = {sAnim_Small0, sAnim_Small1, sAnim_Small2};

// The glint turns slowly and breathes
static const union AffineAnimCmd sAffineAnim_Glint[] =
{
    AFFINEANIMCMD_FRAME(0x100, 0x100, 0, 0),
    AFFINEANIMCMD_FRAME(-2, -2, 1, 48),
    AFFINEANIMCMD_FRAME(2, 2, 1, 48),
    AFFINEANIMCMD_JUMP(1),
};
static const union AffineAnimCmd *const sAffineAnims_Glint[] = {sAffineAnim_Glint};

static const struct OamData sOam_Logo =
{
    .bpp = ST_OAM_8BPP, .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 0,
};
static const struct OamData sOam_Version =
{
    .shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 0, .paletteNum = PAL_VERSION,
};
static const struct OamData sOam_Press =
{
    .shape = SPRITE_SHAPE(32x8), .size = SPRITE_SIZE(32x8), .priority = 0, .paletteNum = PAL_LIGHT,
};
static const struct OamData sOam_Mote =
{
    .objMode = ST_OAM_OBJ_BLEND, .shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1, .paletteNum = PAL_LIGHT,
};
static const struct OamData sOam_Glint =
{
    .objMode = ST_OAM_OBJ_BLEND, .affineMode = ST_OAM_AFFINE_NORMAL,
    .shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1, .paletteNum = PAL_LIGHT,
};

static const struct SpriteTemplate sSpriteTemplate_Logo =
{
    .tileTag = TAG_LOGO, .paletteTag = TAG_NONE, .oam = &sOam_Logo, .anims = sAnims_Logo,
    .images = NULL, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCB_Logo,
};
static const struct SpriteTemplate sSpriteTemplate_Version =
{
    .tileTag = TAG_VERSION, .paletteTag = TAG_NONE, .oam = &sOam_Version, .anims = sAnims_Version,
    .images = NULL, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCB_Version,
};
static const struct SpriteTemplate sSpriteTemplate_Press =
{
    .tileTag = TAG_PRESS, .paletteTag = TAG_NONE, .oam = &sOam_Press, .anims = sAnims_Press,
    .images = NULL, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCB_Press,
};
static const struct SpriteTemplate sSpriteTemplate_Mote =
{
    .tileTag = TAG_MOTE, .paletteTag = TAG_NONE, .oam = &sOam_Mote, .anims = gDummySpriteAnimTable,
    .images = NULL, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCB_Mote,
};
static const struct SpriteTemplate sSpriteTemplate_Glint =
{
    .tileTag = TAG_GLINT, .paletteTag = TAG_NONE, .oam = &sOam_Glint, .anims = gDummySpriteAnimTable,
    .images = NULL, .affineAnims = sAffineAnims_Glint, .callback = SpriteCallbackDummy,
};

// When the parts of the title arrive (in frames) and from how far
#define LOGO_START      70
#define LOGO_FRAMES     48
#define LOGO_DROP       80
#define VERSION_START   108
#define VERSION_FRAMES  36
#define VERSION_SLIDE   150
#define PRESS_START     170

// 0 at the start, 256 at the end, slowing down as it gets there
static s32 EaseOut(s32 now, s32 start, s32 frames)
{
    s32 k;

    if (now <= start)
        return 0;
    if (now >= start + frames)
        return 256;
    k = 256 - (now - start) * 256 / frames;
    return 256 - k * k / 256;
}

static void SpriteCB_Logo(struct Sprite *sprite)
{
    sprite->y2 = -LOGO_DROP + EaseOut(sTimer, LOGO_START, LOGO_FRAMES) * LOGO_DROP / 256;
}

static void SpriteCB_Version(struct Sprite *sprite)
{
    sprite->x2 = VERSION_SLIDE - EaseOut(sTimer, VERSION_START, VERSION_FRAMES) * VERSION_SLIDE / 256;
}

static void SpriteCB_Press(struct Sprite *sprite)
{
    sprite->invisible = sTimer < PRESS_START || ((sTimer - PRESS_START) % 54) >= 36;
}

// data[0]: height in 1/16 of a pixel, data[1]: speed, data[2]: where it is in its sway, data[3]: its column
static void SpriteCB_Mote(struct Sprite *sprite)
{
    sprite->data[0] -= sprite->data[1];
    if (sprite->data[0] < -8 * 16)
    {
        sprite->data[0] = (DISPLAY_HEIGHT + 4) * 16;
        sprite->data[3] = Random() % DISPLAY_WIDTH;
        sprite->data[1] = 3 + Random() % 6;
    }
    sprite->data[2] += 2;
    sprite->y = sprite->data[0] >> 4;
    sprite->x = sprite->data[3] + Sin(sprite->data[2] & 0xFF, 5);
}

static void CreateTitleSprites(void)
{
    u32 i;
    u8 id;

    LoadSpriteSheets(sSpriteSheets);
    for (i = 0; i < 3; i++)
    {
        id = CreateSprite(&sSpriteTemplate_Logo, DISPLAY_WIDTH / 2 - 96 + 32 + i * 64, 32, 0);
        StartSpriteAnim(&gSprites[id], i);
        gSprites[id].y2 = -LOGO_DROP;
    }
    for (i = 0; i < 2; i++)
    {
        id = CreateSprite(&sSpriteTemplate_Version, DISPLAY_WIDTH / 2 - 64 + 32 + i * 64, 57 + 16, 1);
        StartSpriteAnim(&gSprites[id], i);
        gSprites[id].x2 = VERSION_SLIDE;
    }
    for (i = 0; i < 3; i++)
    {
        id = CreateSprite(&sSpriteTemplate_Press, 88 + 16 + i * 32, 146 + 4, 2);
        StartSpriteAnim(&gSprites[id], i);
        gSprites[id].invisible = TRUE;
    }
    CreateSprite(&sSpriteTemplate_Glint, TITLE_LIVE_BEAD_X, TITLE_LIVE_BEAD_Y, 3);
    for (i = 0; i < NUM_MOTES; i++)
    {
        id = CreateSprite(&sSpriteTemplate_Mote, 0, 0, 4);
        gSprites[id].data[0] = (Random() % DISPLAY_HEIGHT) * 16;
        gSprites[id].data[1] = 3 + Random() % 6;
        gSprites[id].data[2] = Random() & 0xFF;
        gSprites[id].data[3] = Random() % DISPLAY_WIDTH;
    }
}

// What the next frame's lines will use
static void SetLines(void)
{
    s32 y, band, d, eva;

    band = (sTimer % SWEEP_FRAMES) * (2 * TITLE_LIVE_DISC_R + 60) / SWEEP_FRAMES + TITLE_LIVE_DISC_Y - TITLE_LIVE_DISC_R - 30;
    for (y = 0; y < DISPLAY_HEIGHT; y++)
    {
        d = y - band;
        if (d < 0)
            d = -d;
        eva = 10;
        if (d < 24)
            eva += (24 - d) * (24 - d) * 6 / (24 * 24);     // up to 16 in the middle of the band
        sBlendLines[y] = BLDALPHA_BLEND(eva, 16);

        if (y > TITLE_LIVE_HORIZON)
        {
            d = y - TITLE_LIVE_HORIZON;
            sWaterLines[y] = Sin((y * 37 + sTimer * 6) & 0xFF, d < 14 ? 1 : 2) & 0x1FF;
        }
        else
        {
            sWaterLines[y] = 0;
        }
    }
}

static void HBlankCB_TitleLive(void)
{
    u32 line = REG_VCOUNT + 1;      // this is the end of a line: set the next one

    if (line < DISPLAY_HEIGHT)
    {
        REG_WIN0H = sDiscEdges[line];
        REG_BLDALPHA = sBlendLines[line];
        REG_BG3HOFS = sWaterLines[line];
    }
}

static void VBlankCB_TitleLive(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    CopyBufferedValuesToGpuRegs();
    REG_WIN0H = sDiscEdges[0];
    REG_BLDALPHA = sBlendLines[0];
    REG_BG3HOFS = sWaterLines[0];
    // the textures cross each other
    REG_BG1HOFS = -(sTimer * 26 / 60);
    REG_BG1VOFS = sTimer * 17 / 60;
    REG_BG2HOFS = sTimer * 9 / 60;
    REG_BG2VOFS = -(sTimer * 10 / 60);
}

void CB2_InitTitleLive(void)
{
    u32 i;
    u16 *map;

    SetVBlankCallback(NULL);
    SetHBlankCallback(NULL);
    ScanlineEffect_Stop();
    ResetTasks();
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetPaletteFade();
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDALPHA, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    DmaFill16(3, 0, (void *)VRAM, VRAM_SIZE);
    DmaFill32(3, 0, (void *)OAM, OAM_SIZE);

    // the picture
    CpuCopy16(sBackTiles, (void *)BG_CHAR_ADDR(0), sizeof(sBackTiles));
    CpuCopy16(sBackMap, (void *)BG_SCREEN_ADDR(BACK_MAP_BASE), sizeof(sBackMap));
    // the two textures, 16x16 tiles each, repeated over their maps
    CpuCopy16(sTexTiles, (void *)BG_CHAR_ADDR(TEX_CHAR_BASE), sizeof(sTexTiles));
    map = (u16 *)BG_SCREEN_ADDR(TEX1_MAP_BASE);
    for (i = 0; i < 32 * 32; i++)
        map[i] = ((i & 15) + ((i >> 5) & 15) * 16) | (PAL_TEX1 << 12);
    map = (u16 *)BG_SCREEN_ADDR(TEX2_MAP_BASE);
    for (i = 0; i < 32 * 32; i++)
        map[i] = (256 + (i & 15) + ((i >> 5) & 15) * 16) | (PAL_TEX2 << 12);

    // everything starts black and comes up
    CpuCopy16(sBgPalette, gPlttBufferUnfaded, sizeof(sBgPalette));
    CpuCopy16(sObjPalette, &gPlttBufferUnfaded[OBJ_PLTT_OFFSET], sizeof(sObjPalette));
    CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);

    sTimer = 0;
    sLeaving = FALSE;
    SetLines();
    CreateTitleSprites();

    SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(BACK_MAP_BASE) | BGCNT_256COLOR | BGCNT_TXT256x256);
    SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(TEX_CHAR_BASE) | BGCNT_SCREENBASE(TEX2_MAP_BASE) | BGCNT_16COLOR | BGCNT_TXT256x256);
    SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(TEX_CHAR_BASE) | BGCNT_SCREENBASE(TEX1_MAP_BASE) | BGCNT_16COLOR | BGCNT_TXT256x256);
    SetGpuReg(REG_OFFSET_BG3VOFS, 0);
    // the textures only inside the disc; they (and the see-through sprites) are added to what is under them
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(0, DISPLAY_HEIGHT));
    SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG1 | WININ_WIN0_BG2 | WININ_WIN0_BG3 | WININ_WIN0_OBJ | WININ_WIN0_CLR);
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG3 | WINOUT_WIN01_OBJ | WINOUT_WIN01_CLR);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG1 | BLDCNT_TGT1_BG2 | BLDCNT_EFFECT_BLEND
                               | BLDCNT_TGT2_BG2 | BLDCNT_TGT2_BG3 | BLDCNT_TGT2_BD);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG1_ON | DISPCNT_BG2_ON | DISPCNT_BG3_ON
                                | DISPCNT_OBJ_ON | DISPCNT_WIN0_ON);

    BeginNormalPaletteFade(PALETTES_ALL, 3, 16, 0, RGB_BLACK);
    m4aSongNumStart(MUS_TITLE);
    SetHBlankCallback(HBlankCB_TitleLive);
    SetVBlankCallback(VBlankCB_TitleLive);
    EnableInterrupts(INTR_FLAG_VBLANK | INTR_FLAG_HBLANK);
    SetMainCallback2(CB2_TitleLive);
}

static void CB2_TitleLive(void)
{
    if (sLeaving)
    {
        if (!UpdatePaletteFade())
        {
            DisableInterrupts(INTR_FLAG_HBLANK);
            SetHBlankCallback(NULL);
            SetGpuReg(REG_OFFSET_DISPCNT, 0);
            SetGpuReg(REG_OFFSET_BLDCNT, 0);
            SetGpuReg(REG_OFFSET_BLDALPHA, 0);
            SetGpuReg(REG_OFFSET_WININ, 0);
            SetGpuReg(REG_OFFSET_WINOUT, 0);
            REG_BG1HOFS = 0;        // these were written straight to the registers: leave them as found
            REG_BG1VOFS = 0;
            REG_BG2HOFS = 0;
            REG_BG2VOFS = 0;
            REG_BG3HOFS = 0;
            SetMainCallback2(CB2_InitMainMenu);
            return;
        }
    }
    else
    {
        UpdatePaletteFade();
        if (JOY_NEW(A_BUTTON | START_BUTTON))
        {
            sLeaving = TRUE;
            FadeOutBGM(4);
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        }
    }

    sTimer++;
    if (sTimer >= 60 * SWEEP_FRAMES)        // keep it small; the scrolls and the band repeat without a jump here
        sTimer -= 60 * SWEEP_FRAMES - 256 * 60;
    SetLines();
    AnimateSprites();
    BuildOamBuffer();
}
