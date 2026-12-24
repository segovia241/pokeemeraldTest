#include "global.h"
#include "kuronia_clock.h"
#include "kuronia_bag.h"
#include "kuronia_gfx.h"
#include "bg.h"
#include "gpu_regs.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "palette.h"
#include "rtc.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "trig.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// See kuronia_clock.h. The sketch is tools/title_mock/ui_mocks.py's "reloj"; the pictures, tools/kuronia/clock_screen.py's.

#include "data/kuronia_clock_backdrop.h"

static const u16 sUiPal[] = INCBIN_U16("graphics/kuronia/bag/ui.gbapal");
static const u8 sDigitsGfx[] = INCBIN_U8("graphics/kuronia/clock/digits.4bpp");

// The bag's palette (src/kuronia_bag.c)
enum { C_NONE, C_WHITE, C_INK, C_SOFT, C_GOLD, C_LIT, C_BAND, C_EDGE_ON, C_EDGE, C_ROW, C_DARK, C_SLANT, C_SHADOW, C_RED, C_TINT2, C_BOX };
#define PAL_UI      1

enum { WIN_TITLE, WIN_HANDS, WIN_TIME, WIN_PART, WIN_BAR };

#define TIME_X          136
#define PART_X          136

const u8 gKClockText_Title[] = _("Clock");
const u8 gKClockText_Hour[] = _("Time");
const u8 gKClockText_Am[] = _("a.m.");
const u8 gKClockText_Pm[] = _("p.m.");
const u8 gKClockText_Morning[] = _("Morning");
const u8 gKClockText_Day[] = _("Day");
const u8 gKClockText_Evening[] = _("Evening");
const u8 gKClockText_Night[] = _("Night");
const u8 gKClockText_Now[] = _("The time now");
const u8 gKClockText_SetIt[] = _("Set the clock");
const u8 gKClockText_Done[] = _("Done");
const u8 gKClockText_IsIt[] = _("Is it {STR_VAR_1}?");

struct KClock
{
    u16 backdropMap[BG_SCREEN_SIZE / 2], menuMap[BG_SCREEN_SIZE / 2];
    u8 hours, minutes;
    u8 held;            // for how long the direction has been
    bool8 setting;
};

static EWRAM_DATA struct KClock *sClock = NULL;

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 1 },
    { .bg = 1, .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 0 },
    { .bg = 2, .charBaseIndex = 2, .mapBaseIndex = 29, .priority = 2 },
};

static const struct WindowTemplate sWindows[] =
{
    [WIN_TITLE] = { .bg = 0, .tilemapLeft = 4, .tilemapTop = 0, .width = 12, .height = 3, .paletteNum = PAL_UI, .baseBlock = 0x27 },
    [WIN_HANDS] = { .bg = 0, .tilemapLeft = 4, .tilemapTop = 6, .width = 10, .height = 10, .paletteNum = PAL_UI, .baseBlock = 0x4B },
    [WIN_TIME] = { .bg = 0, .tilemapLeft = TIME_X / 8, .tilemapTop = 5, .width = 12, .height = 7, .paletteNum = PAL_UI, .baseBlock = 0xAF },
    [WIN_PART] = { .bg = 0, .tilemapLeft = PART_X / 8, .tilemapTop = 12, .width = 12, .height = 5, .paletteNum = PAL_UI, .baseBlock = 0x103 },
    [WIN_BAR] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = PAL_UI, .baseBlock = 0x13F },
    DUMMY_WIN_TEMPLATE,
};

static const struct WindowTemplate sYesNoWindow = { .bg = 1, .tilemapLeft = 24, .tilemapTop = 13, .width = 5, .height = 4, .paletteNum = 15, .baseBlock = 0x200 };

static void Task_Set(u8 taskId);

static void Print(u8 windowId, u32 font, s32 x, s32 y, u32 color, const u8 *text)
{
    u8 colors[3] = {C_NONE, color, C_NONE};

    AddTextPrinterParameterized4(windowId, font, x, y, 0, 0, colors, TEXT_SKIP_DRAW, text);
}

// A hand from the dial's middle, `width` pixels thick; `angle` of 256 from the top, clockwise.
static void DrawHand(u32 angle, s32 length, s32 width, u32 color)
{
    s32 middleX = 70 - 4 * 8, middleY = 87 - 6 * 8, i;

    for (i = 0; i <= length * 2; i++)       // half a pixel at a time, so that no step is left open
    {
        s32 x = (gSineTable[angle & 0xFF] * i) / 2, y = -(gSineTable[(angle + 64) & 0xFF] * i) / 2;

        KuroniaFillRect(WIN_HANDS, color, middleX + ((x + 128) >> 8) - width / 2, middleY + ((y + 128) >> 8) - width / 2, width, width);
    }
}

static u32 PartOfDay(void)
{
    if (sClock->hours >= MORNING_HOUR_BEGIN && sClock->hours < MORNING_HOUR_END)
        return 0;
    if (sClock->hours >= DAY_HOUR_BEGIN && sClock->hours < DAY_HOUR_END)
        return 1;
    if (sClock->hours >= EVENING_HOUR_BEGIN && sClock->hours < EVENING_HOUR_END)
        return 2;
    return 3;
}

static u32 Hour12(void)
{
    return (sClock->hours % 12 == 0) ? 12 : sClock->hours % 12;
}

static void DrawTime(void)
{
    static const u8 *const sParts[] = {gKClockText_Morning, gKClockText_Day, gKClockText_Evening, gKClockText_Night};
    const u8 *half = sClock->hours < 12 ? gKClockText_Am : gKClockText_Pm;
    u32 minutes = sClock->minutes, i;
    u8 digits[5] = {Hour12() / 10, Hour12() % 10, 10, minutes / 10, minutes % 10};
    s32 x = 182 - TIME_X - 30;

    FillWindowPixelBuffer(WIN_HANDS, PIXEL_FILL(C_NONE));
    DrawHand((sClock->hours % 12 * 60 + minutes) * 256 / 720, 24, 4, C_WHITE);
    DrawHand(minutes * 256 / 60, 36, 2, C_EDGE_ON);
    KuroniaFillRect(WIN_HANDS, C_RED, 38 - 2, 39 - 3, 5, 7);
    KuroniaFillRect(WIN_HANDS, C_RED, 38 - 3, 39 - 2, 7, 5);
    CopyWindowToVram(WIN_HANDS, COPYWIN_GFX);

    FillWindowPixelBuffer(WIN_TIME, PIXEL_FILL(C_NONE));
    Print(WIN_TIME, FONT_SMALL, 182 - TIME_X - GetStringWidth(FONT_SMALL, gKClockText_Hour, 0) / 2, 6, C_SOFT, gKClockText_Hour);
    for (i = 0; i < ARRAY_COUNT(digits); i++)
    {
        if (i != 0 || digits[0] != 0)
            BlitBitmapRectToWindow(WIN_TIME, sDigitsGfx, digits[i] * 16, 0, 176, 32, x, 22, 16, 32);
        x += (i == 2) ? 8 : 13;
    }
    if (sClock->setting)
    {
        for (i = 0; i < 7; i++)
        {
            KuroniaFillRect(WIN_TIME, C_EDGE_ON, 141 - TIME_X + i, 76 - 40 - i, 1, 1 + 2 * i);
            KuroniaFillRect(WIN_TIME, C_EDGE_ON, 223 - TIME_X - i, 76 - 40 - i, 1, 1 + 2 * i);
        }
    }
    CopyWindowToVram(WIN_TIME, COPYWIN_GFX);

    FillWindowPixelBuffer(WIN_PART, PIXEL_FILL(C_NONE));
    Print(WIN_PART, FONT_SMALL, 140 - PART_X, 4, C_GOLD, sParts[PartOfDay()]);
    Print(WIN_PART, FONT_SMALL, 224 - PART_X - GetStringWidth(FONT_SMALL, half, 0), 4, C_INK, half);
    Print(WIN_PART, FONT_SMALL, 140 - PART_X, 18, C_SOFT, sClock->setting ? gKClockText_SetIt : gKClockText_Now);
    CopyWindowToVram(WIN_PART, COPYWIN_GFX);
}

static void DrawBar(bool32 asking)
{
    static const struct KuroniaKeyColors sColors = {C_SOFT, C_WHITE, C_NONE};

    FillWindowPixelBuffer(WIN_BAR, PIXEL_FILL(C_NONE));
    if (asking)
    {
        u8 *text = ConvertIntToDecimalStringN(gStringVar1, Hour12(), STR_CONV_MODE_LEFT_ALIGN, 2);

        *text++ = CHAR_COLON;
        text = ConvertIntToDecimalStringN(text, sClock->minutes, STR_CONV_MODE_LEADING_ZEROS, 2);
        *text++ = CHAR_SPACE;
        StringCopy(text, sClock->hours < 12 ? gKClockText_Am : gKClockText_Pm);
        StringExpandPlaceholders(gStringVar4, gKClockText_IsIt);
        Print(WIN_BAR, FONT_NORMAL, 8, 1, C_WHITE, gStringVar4);
    }
    else if (sClock->setting)
    {
        KuroniaKeyRight(WIN_BAR, KBAR_RIGHT, KBAR_KEY_Y, &sColors, gKKeyText_A, gKClockText_Done);
    }
    else
    {
        KuroniaKeyRight(WIN_BAR, KBAR_RIGHT, KBAR_KEY_Y, &sColors, gKKeyText_B, gKKeyText_Back);
    }
    CopyWindowToVram(WIN_BAR, COPYWIN_GFX);
}

static void Task_Leave(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    FreeAllWindowBuffers();
    Free(sClock);
    sClock = NULL;
    DestroyTask(taskId);
    SetMainCallback2(gMain.savedCallback);
}

static void Leave(u8 taskId)
{
    PlaySE(SE_SELECT);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    gTasks[taskId].func = Task_Leave;
}

static void Task_Confirm(u8 taskId)
{
    switch (Menu_ProcessInputNoWrapClearOnChoose())
    {
    case 0:
        KuroniaDim_Off();
        RtcInitLocalTimeOffset(sClock->hours, sClock->minutes);
        Leave(taskId);
        break;
    case 1:
    case MENU_B_PRESSED:
        PlaySE(SE_SELECT);
        KuroniaDim_Off();
        DrawBar(FALSE);
        gTasks[taskId].func = Task_Set;
        break;
    }
}

// A minute at a time at first; the longer the direction is held, the faster.
static void Task_Set(u8 taskId)
{
    s32 step = 0, time;

    if (gPaletteFade.active)
        return;
    if (JOY_NEW(A_BUTTON))
    {
        PlaySE(SE_SELECT);
        DrawBar(TRUE);
        KuroniaDim(BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2, 0, 144);
        CreateYesNoMenu(&sYesNoWindow, 1, 13, 1);
        gTasks[taskId].func = Task_Confirm;
        return;
    }
    if (!JOY_HELD(DPAD_LEFT | DPAD_RIGHT))
    {
        sClock->held = 0;
        return;
    }
    if (sClock->held < 0xFF)
        sClock->held++;
    if (sClock->held < 60)
        step = (sClock->held == 1 || (sClock->held > 20 && sClock->held % 4 == 0)) ? 1 : 0;
    else if (sClock->held < 130)
        step = sClock->held % 2;
    else
        step = (sClock->held < 0xFF) ? 2 : 5;
    if (step == 0)
        return;
    if (JOY_HELD(DPAD_LEFT))
        step = -step;
    time = (sClock->hours * 60 + sClock->minutes + step + 24 * 60) % (24 * 60);
    sClock->hours = time / 60;
    sClock->minutes = time % 60;
    DrawTime();
}

static void Task_View(u8 taskId)
{
    RtcCalcLocalTime();
    if (sClock->minutes != gLocalTime.minutes || sClock->hours != gLocalTime.hours)
    {
        sClock->hours = gLocalTime.hours;
        sClock->minutes = gLocalTime.minutes;
        DrawTime();
    }
    if (!gPaletteFade.active && JOY_NEW(A_BUTTON | B_BUTTON))
        Leave(taskId);
}

static void CB2_KClock(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB_KClock(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void Open(bool32 setting)
{
    static const u16 sRed[] = {RGB(31, 12, 12)};
    u32 i;

    SetVBlankHBlankCallbacksToNull();
    ResetVramOamAndBgCntRegs();
    ClearScheduledBgCopiesToVram();
    ScanlineEffect_Stop();
    ResetPaletteFade();
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetTasks();

    sClock = AllocZeroed(sizeof(*sClock));
    sClock->setting = setting;
    if (!setting)
        RtcCalcLocalTime();
    sClock->hours = gLocalTime.hours;
    sClock->minutes = gLocalTime.minutes;

    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    SetBgTilemapBuffer(1, sClock->menuMap);
    SetBgTilemapBuffer(2, sClock->backdropMap);
    ResetAllBgsCoordinates();
    LoadBgTiles(2, sBackdropTiles, sizeof(sBackdropTiles), 0);
    CpuCopy16(sBackdropMap, sClock->backdropMap, sizeof(sBackdropMap));
    for (i = 0; i < ARRAY_COUNT(sBackdropPalSlots); i++)
        LoadPalette(sBackdropPals[i], BG_PLTT_ID(sBackdropPalSlots[i]), PLTT_SIZE_4BPP);
    LoadPalette(sUiPal, BG_PLTT_ID(PAL_UI), PLTT_SIZE_4BPP);
    LoadPalette(sRed, BG_PLTT_ID(PAL_UI) + C_RED, sizeof(sRed));
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    KBag_LoadFrames();
    for (i = WIN_TITLE; i <= WIN_BAR; i++)
    {
        FillWindowPixelBuffer(i, PIXEL_FILL(C_NONE));
        PutWindowTilemap(i);
    }
    Print(WIN_TITLE, FONT_NORMAL, 4, 5, C_INK, gKClockText_Title);
    CopyWindowToVram(WIN_TITLE, COPYWIN_GFX);
    DrawTime();
    DrawBar(FALSE);
    ScheduleBgCopyTilemapToVram(0);
    ScheduleBgCopyTilemapToVram(1);
    ScheduleBgCopyTilemapToVram(2);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    ShowBg(1);
    ShowBg(2);
    CreateTask(setting ? Task_Set : Task_View, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_KClock);
    SetMainCallback2(CB2_KClock);
}

void CB2_KClock_Set(void)
{
    Open(TRUE);
}

void CB2_KClock_View(void)
{
    Open(FALSE);
}
