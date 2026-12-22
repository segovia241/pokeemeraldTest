#include "global.h"
#include "kuronia_lang.h"
#include "kuronia_save.h"
#include "bg.h"
#include "gpu_regs.h"
#include "intro.h"
#include "main.h"
#include "menu.h"
#include "palette.h"
#include "save.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// See kuronia_lang.h and docs/traduccion.md.

EWRAM_DATA u8 gKuroniaLanguage = KLANG_UNSET;

// ---------------------------------------------------------------------------------------------------------------
// Looking a text up
// ---------------------------------------------------------------------------------------------------------------

// One translation: the English text's address and its translation's. Each language's table (written by
// tools/kuronia/translations.py into data/translations/tables.inc) is sorted by the first once the ROM is linked
// (tools/kuronia/sort_translations.py), so that a text is found by halving.
struct KuroniaTranslation
{
    const u8 *from;
    const u8 *to;
};

// For each translated language (KLANG_SPANISH on): where its table starts and ends.
extern const struct KuroniaTranslation *const gKuroniaTranslationTables[][2];

const u8 *Tr(const u8 *str)
{
    const struct KuroniaTranslation *lo, *hi;

    if (gKuroniaLanguage < KLANG_SPANISH || gKuroniaLanguage >= KLANG_COUNT)
        return str;
    if ((uintptr_t)str < ROM_START || (uintptr_t)str >= ROM_END)     // texts built in memory have no translation of their own
        return str;
    lo = gKuroniaTranslationTables[gKuroniaLanguage - KLANG_SPANISH][0];
    hi = gKuroniaTranslationTables[gKuroniaLanguage - KLANG_SPANISH][1];
    while (lo < hi)
    {
        const struct KuroniaTranslation *mid = lo + (hi - lo) / 2;

        if (mid->from == str)
            return mid->to;
        if ((uintptr_t)mid->from < (uintptr_t)str)
            lo = mid + 1;
        else
            hi = mid;
    }
    return str;
}

// ---------------------------------------------------------------------------------------------------------------
// Asking for the language
// ---------------------------------------------------------------------------------------------------------------

enum { C_NONE, C_BACK, C_WHITE, C_SOFT, C_ACCENT, C_LIT, C_SHADOW, C_BOX };

static const u16 sPalette[16] =
{
    [C_NONE] = RGB(1, 2, 4), [C_BACK] = RGB(1, 2, 4), [C_WHITE] = RGB(31, 31, 31), [C_SOFT] = RGB(17, 19, 23),
    [C_ACCENT] = RGB(17, 25, 31), [C_LIT] = RGB(3, 9, 15), [C_SHADOW] = RGB(0, 0, 1), [C_BOX] = RGB(3, 4, 7),
};

// Each language's name in its own tongue, and the heading in every one of them.
static const u8 sText_Heading[] = _("Language · Idioma");
static const u8 sText_English[] = _("English");
static const u8 sText_Spanish[] = _("Español");
static const u8 *const sNames[] = { sText_English, sText_Spanish };
#define NUM_CHOICES ARRAY_COUNT(sNames)

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .screenSize = 0, .paletteMode = 0, .priority = 0, .baseTile = 0 },
};

static const struct WindowTemplate sWindows[] =
{
    { .bg = 0, .tilemapLeft = 5, .tilemapTop = 3, .width = 20, .height = 14, .paletteNum = 15, .baseBlock = 1 },
    DUMMY_WIN_TEMPLATE
};

static EWRAM_DATA u8 sChoice = 0;

static void Draw(void)
{
    u32 i;
    u8 colors[3] = { 0, C_WHITE, C_SHADOW };

    FillWindowPixelBuffer(0, PIXEL_FILL(C_BACK));
    AddTextPrinterParameterized3(0, FONT_NORMAL, (160 - GetStringWidth(FONT_NORMAL, sText_Heading, 0)) / 2, 4, colors, TEXT_SKIP_DRAW, sText_Heading);
    for (i = 0; i < NUM_CHOICES; i++)
    {
        s32 y = 34 + i * 34;
        bool32 chosen = i == sChoice;

        FillWindowPixelRect(0, chosen ? C_ACCENT : C_SOFT, 16, y, 128, 26);
        FillWindowPixelRect(0, chosen ? C_LIT : C_BOX, 17, y + 1, 126, 24);
        colors[1] = chosen ? C_WHITE : C_SOFT;
        colors[2] = chosen ? C_SHADOW : 0;
        AddTextPrinterParameterized3(0, FONT_NORMAL, (160 - GetStringWidth(FONT_NORMAL, sNames[i], 0)) / 2, y + 5, colors, TEXT_SKIP_DRAW, sNames[i]);
    }
    CopyWindowToVram(0, COPYWIN_FULL);
}

static void VBlankCB(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void CB2_Leave(void)
{
    UpdatePaletteFade();
    if (gPaletteFade.active)
        return;
    FreeAllWindowBuffers();
    gKuroniaLanguage = KLANG_ENGLISH + sChoice;
    gSaveBlock2Ptr->kuroniaLanguage = gKuroniaLanguage;     // kept with the next save
    KuroniaStartIntro();
}

static void CB2_Choose(void)
{
    RunTasks();
    UpdatePaletteFade();
    if (gPaletteFade.active)
        return;
    if (JOY_NEW(DPAD_UP | DPAD_DOWN))
    {
        PlaySE(SE_SELECT);
        sChoice = (sChoice + (JOY_NEW(DPAD_UP) ? NUM_CHOICES - 1 : 1)) % NUM_CHOICES;
        Draw();
    }
    else if (JOY_NEW(A_BUTTON | START_BUTTON))
    {
        PlaySE(SE_SELECT);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        SetMainCallback2(CB2_Leave);
    }
}

static void SetUpScreen(void)
{
    SetVBlankCallback(NULL);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDALPHA, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    SetGpuReg(REG_OFFSET_WININ, 0);
    SetGpuReg(REG_OFFSET_WINOUT, 0);
    DmaFill16(3, 0, (void *)VRAM, VRAM_SIZE);
    DmaFill32(3, 0, (void *)OAM, OAM_SIZE);
    ResetPaletteFade();
    ScanlineEffect_Stop();
    ResetTasks();
    ResetSpriteData();
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    ChangeBgX(0, 0, BG_COORD_SET);
    ChangeBgY(0, 0, BG_COORD_SET);
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    LoadPalette(sPalette, BG_PLTT_ID(15), PLTT_SIZE_4BPP);
    LoadPalette(sPalette, BG_PLTT_ID(0), PLTT_SIZEOF(1));
    sChoice = gKuroniaLanguage == KLANG_SPANISH ? 1 : 0;
    PutWindowTilemap(0);
    Draw();
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    EnableInterrupts(INTR_FLAG_VBLANK);
    SetVBlankCallback(VBlankCB);
    SetMainCallback2(CB2_Choose);
}

void CB2_KuroniaLanguageGate(void)
{
    // The saved game was read while the copyright screen showed: its language is the game's, if it has one.
    if (gKuroniaLanguage == KLANG_UNSET && gSaveFileStatus != SAVE_STATUS_EMPTY && gSaveFileStatus != SAVE_STATUS_CORRUPT
     && gSaveBlock2Ptr->kuroniaLanguage < KLANG_COUNT)
        gKuroniaLanguage = gSaveBlock2Ptr->kuroniaLanguage;
    if (gSaveFileStatus != SAVE_STATUS_EMPTY && gSaveFileStatus != SAVE_STATUS_CORRUPT)
        KuroniaSave_NoteSaved();        // the loaded game's play time is when it was last saved
    if (gKuroniaLanguage != KLANG_UNSET && !JOY_HELD(SELECT_BUTTON))
        KuroniaStartIntro();
    else
        SetUpScreen();
}
