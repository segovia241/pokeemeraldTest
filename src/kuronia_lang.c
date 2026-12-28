#include "global.h"
#include "kuronia_lang.h"
#include "kuronia_save.h"
#include "bg.h"
#include "gpu_regs.h"
#include "intro.h"
#include "kuronia_gfx.h"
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

// The screen (previews/menu/idioma_boceto.png, its third panel; tools/title_mock/language_mock.py's cards()): one window as large as the
// screen, drawn whole by code. The ground and its grid, the strip with the heading, a card for each language and the bar with what A does.
// The game has no language yet, so nothing here goes through Tr(): each card speaks its own, and the heading and the bar's word are the
// chosen card's.
enum { C_NONE, C_BACK, C_GRID, C_STRIP, C_PLATE, C_LIT, C_GOLD, C_EDGE, C_HEAD, C_WHITE, C_ACCENT, C_OFF, C_SOFT, C_INK, C_KEY };

static const u16 sPalette[16] =
{
    [C_NONE] = RGB(10, 16, 20), [C_BACK] = RGB(10, 16, 20), [C_GRID] = RGB(8, 14, 18), [C_STRIP] = RGB(3, 3, 3), [C_PLATE] = RGB(3, 3, 3),
    [C_LIT] = RGB(1, 0, 0), [C_GOLD] = RGB(27, 21, 8), [C_EDGE] = RGB(12, 11, 11), [C_HEAD] = RGB(5, 5, 4), [C_WHITE] = RGB(31, 31, 31),
    [C_ACCENT] = RGB(29, 23, 10), [C_OFF] = RGB(16, 16, 16), [C_SOFT] = RGB(24, 24, 25), [C_INK] = RGB(0, 2, 4), [C_KEY] = KBAR_GREY,
};

#define CARD_LINES  3       // of its greeting
#define MENU_LINES  2       // of the menus' names under it

struct Card
{
    const u8 *name, *code, *heading, *choose;
    const u8 *greeting[CARD_LINES];
    const u8 *menus[MENU_LINES];
};

static const struct Card sCards[] =
{
    {
        COMPOUND_STRING("English"), COMPOUND_STRING("EN"), COMPOUND_STRING("Language"), COMPOUND_STRING("Choose"),
        { COMPOUND_STRING("Hello! Welcome"), COMPOUND_STRING("to the world of"), COMPOUND_STRING("Pokémon!") },
        { COMPOUND_STRING("Pokémon · Bag"), COMPOUND_STRING("Save · Options") },
    },
    {
        COMPOUND_STRING("Español"), COMPOUND_STRING("ES"), COMPOUND_STRING("Idioma"), COMPOUND_STRING("Elegir"),
        { COMPOUND_STRING("¡Hola! ¡Te doy la"), COMPOUND_STRING("bienvenida al mundo"), COMPOUND_STRING("de los Pokémon!") },
        { COMPOUND_STRING("Pokémon · Mochila"), COMPOUND_STRING("Guardar · Opciones") },
    },
};
#define NUM_CHOICES ARRAY_COUNT(sCards)

// Where the cards stand: two fill the screen's width. A third language needs them narrower and its greeting in four lines.
#define CARD_X(i)   (5 + (i) * 117)
#define CARD_Y      20
#define CARD_W      113
#define CARD_H      117

// The globe beside the heading, a row of bits for each of its eleven lines (bit n is the pixel at x = n).
static const u16 sGlobe[] = { 0x7c0, 0xba0, 0x1550, 0x2d68, 0x27c8, 0x3ff8, 0x27c8, 0x2d68, 0x1550, 0xba0, 0x7c0 };

static const struct KuroniaKeyColors sKeyColors = { C_KEY, C_WHITE, C_INK };
static const u8 sText_KeyA[] = _("A");

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .screenSize = 0, .paletteMode = 0, .priority = 0, .baseTile = 0 },
};

static const struct WindowTemplate sWindows[] =
{
    { .bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = 15, .baseBlock = 1 },
    DUMMY_WIN_TEMPLATE
};

static EWRAM_DATA u8 sChoice = 0;

static void Print(u32 font, s32 x, s32 y, u32 color, const u8 *text)
{
    u8 colors[3] = { TEXT_COLOR_TRANSPARENT, color, C_INK };

    AddTextPrinterParameterized4(0, font, x, y, 0, 0, colors, TEXT_SKIP_DRAW, text);
}

static void Frame(s32 x, s32 y, s32 width, s32 height, u32 color)
{
    KuroniaFillRect(0, color, x, y, width, 1);
    KuroniaFillRect(0, color, x, y + height - 1, width, 1);
    KuroniaFillRect(0, color, x, y, 1, height);
    KuroniaFillRect(0, color, x + width - 1, y, 1, height);
}

static void DrawCard(u32 i)
{
    const struct Card *card = &sCards[i];
    bool32 chosen = i == sChoice;
    s32 x = CARD_X(i), line;

    KuroniaFillRect(0, chosen ? C_LIT : C_PLATE, x, CARD_Y, CARD_W, CARD_H);
    Frame(x, CARD_Y, CARD_W, CARD_H, chosen ? C_GOLD : C_EDGE);
    if (chosen)
        Frame(x - 1, CARD_Y - 1, CARD_W + 2, CARD_H + 2, C_GOLD);
    KuroniaFillRect(0, C_HEAD, x + 1, CARD_Y + 1, CARD_W - 2, 18);
    KuroniaFillRect(0, chosen ? C_GOLD : C_EDGE, x + 1, CARD_Y + 19, CARD_W - 2, 1);
    Print(FONT_NARROW, x + 7, CARD_Y + 3, chosen ? C_ACCENT : C_WHITE, card->name);
    Print(FONT_SMALL, x + 107 - GetStringWidth(FONT_SMALL, card->code, 0), CARD_Y + 4, chosen ? C_ACCENT : C_OFF, card->code);
    for (line = 0; line < CARD_LINES; line++)
        Print(FONT_SMALL, x + 7, CARD_Y + 26 + line * 13, chosen ? C_WHITE : C_OFF, card->greeting[line]);
    KuroniaFillRect(0, C_EDGE, x + 6, CARD_Y + 72, 101, 1);
    for (line = 0; line < MENU_LINES; line++)
        Print(FONT_SMALL, x + 7, CARD_Y + 77 + line * 13, chosen ? C_SOFT : C_OFF, card->menus[line]);
}

static void Draw(void)
{
    const struct Card *card = &sCards[sChoice];
    s32 i, x;

    FillWindowPixelBuffer(0, PIXEL_FILL(C_BACK));
    for (i = 0; i < DISPLAY_WIDTH; i += 6)
        KuroniaFillRect(0, C_GRID, i, 14, 1, 130);
    for (i = 18; i < 144; i += 6)
        KuroniaFillRect(0, C_GRID, 0, i, DISPLAY_WIDTH, 1);
    KuroniaFillRect(0, C_STRIP, 0, 0, DISPLAY_WIDTH, 14);
    for (i = 0; i < (s32)ARRAY_COUNT(sGlobe); i++)
        for (x = 0; x < 16; x++)
            if (sGlobe[i] & (1 << x))
                FillWindowPixelRect(0, C_ACCENT, x, 2 + i, 1, 1);
    Print(FONT_SMALL, (DISPLAY_WIDTH - GetStringWidth(FONT_SMALL, card->heading, 0)) / 2, 1, C_ACCENT, card->heading);
    for (i = 0; i < (s32)NUM_CHOICES; i++)
        DrawCard(i);
    KuroniaFillRect(0, C_STRIP, 0, 145, DISPLAY_WIDTH, 15);
    KuroniaFillRect(0, C_GOLD, 0, 144, DISPLAY_WIDTH, 1);
    KuroniaKeyRight(0, KBAR_RIGHT, 144 + KBAR_KEY_Y, &sKeyColors, sText_KeyA, card->choose);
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
    if (JOY_NEW(DPAD_ANY))      // the cards stand side by side; up and down move too, as the list this screen was did
    {
        PlaySE(SE_SELECT);
        sChoice = (sChoice + (JOY_NEW(DPAD_UP | DPAD_LEFT) ? NUM_CHOICES - 1 : 1)) % NUM_CHOICES;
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
