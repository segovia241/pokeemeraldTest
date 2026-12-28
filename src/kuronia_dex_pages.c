#include "global.h"
#include "bg.h"
#include "gpu_regs.h"
#include "international_string_util.h"
#include "kuronia_dex_pages.h"
#include "kuronia_gfx.h"
#include "kuronia_lang.h"
#include "kuronia_pokedex.h"
#include "main.h"
#include "menu.h"
#include "palette.h"
#include "pokedex.h"
#include "pokedex_common.h"
#include "pokemon.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "text_window.h"
#include "window.h"
#include "constants/rgb.h"

// See include/kuronia_dex_pages.h. How a page is put together, on the layers the Pokédex's own pages already use:
//
//   layer 3     the ground, a picture (tools/kuronia/dex_pages_screen.py): the red and its grid, the strip's near-black, and the left side in
//               the color of the species' first type behind the list's arc. Palettes 1 (the page's) and 3 (the side's)
//   layer 2     one window as large as the screen (the Pokédex's WIN_INFO), drawn whole by code: plates, frames, letters, the bar. Palette 0
//   layer 1     the strip's six tabs; the open page's take palette 2 and the others' 4, the two the Pokédex leaves lit while it changes pages
//   sprites     the species' picture with the list's edge and shadow, and the types' chips (src/kuronia_pokedex.c's KuroniaDexSide_*)

#include "data/kuronia_dex_pages.h"

static const u8 sBg_Gfx[] = INCGFX_U8("graphics/kuronia/dex_pages/bg.png", ".4bpp");
static const u16 sBg_Pal[] = INCGFX_U16("graphics/kuronia/dex_pages/bg.pal", ".gbapal");
static const u16 sMap_Full[] = INCBIN_U16("graphics/kuronia/dex_pages/full.bin");
static const u16 sMap_Info[] = INCBIN_U16("graphics/kuronia/dex_pages/info.bin");
static const u16 sMap_Moves[] = INCBIN_U16("graphics/kuronia/dex_pages/moves.bin");
static const u16 sMap_Plain[] = INCBIN_U16("graphics/kuronia/dex_pages/plain.bin");
static const u8 sTabs_Es[] = INCGFX_U8("graphics/kuronia/dex_pages/tabs_es.png", ".4bpp");
static const u8 sTabs_En[] = INCGFX_U8("graphics/kuronia/dex_pages/tabs_en.png", ".4bpp");
static const u8 sBall_Gfx[] = INCGFX_U8("graphics/kuronia/dex_list/ball.png", ".4bpp");
static const u8 sBlankTile[TILE_SIZE_4BPP] = {0};

const u8 gKPageText_Height[] = _("Height");
const u8 gKPageText_Weight[] = _("Weight");
const u8 gKPageText_Next[] = _("Next");
const u8 gKPageText_NewEntry[] = _("Added to the Pokédex!");
static const u8 sText_Unknown[] = _("???");

#define W0          0       // the Pokédex's WIN_INFO: the whole screen, on layer 2, palette 0
#define TAB_TILE    512     // layer 1's own tiles, past the ground's; the one before them is clear
#define PAL_TEXT    0
#define PAL_PAGE    1
#define PAL_TAB_ON  2
#define PAL_SIDE    3
#define PAL_TAB_OFF 4

// the window's palette (tools/kuronia/dex_pages_screen.py)
enum { P_NONE, P_WHITE, P_SOFT, P_ACCENT, P_UNSEEN, P_SHADOW, P_PLATE, P_EDGE, P_LIT, P_RED, P_DARK, P_CELL, P_BAR, P_TYPE, P_GOLD, P_KEY };

static const struct KuroniaKeyColors sKeyColors = {P_SOFT, P_WHITE, P_NONE};

// --- what every page shares -------------------------------------------------------------------------------------------

void KuroniaDexPage_Ground(u32 kind, enum Species species)
{
    static const u16 *const sMaps[] = {[KPAGE_FULL] = sMap_Full, [KPAGE_INFO] = sMap_Info, [KPAGE_MOVES] = sMap_Moves, [KPAGE_PLAIN] = sMap_Plain};
    u16 soft;

    LoadBgTiles(3, sBg_Gfx, sizeof(sBg_Gfx), 0);
    CopyToBgTilemapBuffer(3, sMaps[kind], sizeof(sMap_Full), 0);
    CopyBgTilemapBufferToVram(3);
    LoadPalette(sKPageTextPal, BG_PLTT_ID(PAL_TEXT), PLTT_SIZE_4BPP);
    LoadPalette(sBg_Pal, BG_PLTT_ID(PAL_PAGE), PLTT_SIZE_4BPP);
    soft = KuroniaDexSide_Colors(species, PAL_SIDE);
    LoadPalette(&soft, BG_PLTT_ID(PAL_TEXT) + P_TYPE, PLTT_SIZEOF(1));
    LoadPalette(GetOverworldTextboxPalettePtr(), BG_PLTT_ID(15), PLTT_SIZE_4BPP);
}

// The strip's tabs on layer 1; `open` is the page shown, or -1 for a strip without them.
void KuroniaDexPage_Tabs(s32 open)
{
    u16 *map = GetBgTilemapBuffer(1);
    u32 i, tab, row, col;

    if (map == NULL)
        return;
    LoadBgTiles(1, sBlankTile, sizeof(sBlankTile), TAB_TILE - 1);
    LoadBgTiles(1, gKuroniaLanguage == KLANG_SPANISH ? sTabs_Es : sTabs_En, sizeof(sTabs_Es), TAB_TILE);
    for (i = 0; i < 32 * 32; i++)
        map[i] = TAB_TILE - 1;
    for (tab = 0; tab < 6 && open >= 0; tab++)
    {
        for (row = 0; row < 2; row++)
        {
            for (col = 0; col < 5; col++)
                map[row * 32 + tab * 5 + col] = (TAB_TILE + tab * 10 + row * 5 + col) | ((tab == open ? PAL_TAB_ON : PAL_TAB_OFF) << 12);
        }
    }
    LoadPalette(sKPageTabPal[0], BG_PLTT_ID(PAL_TAB_ON), PLTT_SIZE_4BPP);
    LoadPalette(sKPageTabPal[1], BG_PLTT_ID(PAL_TAB_OFF), PLTT_SIZE_4BPP);
    CopyBgTilemapBufferToVram(1);
}

static s32 Print(u32 font, s32 x, s32 y, u32 color, u32 shadow, const u8 *text)
{
    u8 colors[3] = {P_NONE, color, shadow};

    AddTextPrinterParameterized3(W0, font, x, y, colors, TEXT_SKIP_DRAW, text);
    return x + GetStringWidth(font, text, 0);
}

static void PrintRight(u32 font, s32 right, s32 y, u32 color, u32 shadow, const u8 *text)
{
    Print(font, right - GetStringWidth(font, text, 0), y, color, shadow, text);
}

// A leaning plate, as a row of the list: rows y to y + h, its left end `lean` further right above than below. Open to the screen's
// right edge when x1 is 240; chosen, near-black with a gold edge.
static void Plate(s32 x0, s32 y, s32 h, bool32 on, s32 x1, s32 lean)
{
    u32 fill = on ? P_LIT : P_PLATE, edge = on ? P_GOLD : P_EDGE;
    bool32 open = x1 >= DISPLAY_WIDTH;
    s32 r;

    if (open)
        x1 = DISPLAY_WIDTH - 1;
    for (r = 0; r <= h; r++)
    {
        s32 xl = x0 + lean - (lean * r + h / 2) / h;

        if (r == 0 || r == h)
        {
            KuroniaFillRect(W0, edge, xl, y + r, x1 - xl + 1, 1);
        }
        else
        {
            KuroniaFillRect(W0, fill, xl + 1, y + r, x1 - xl, 1);
            KuroniaFillRect(W0, edge, xl, y + r, 1, 1);
            if (!open)
                KuroniaFillRect(W0, edge, x1, y + r, 1, 1);
        }
    }
}

// Where the arc between the side and the rest runs at a row: 86 + .00555 (y - 79)^2, the list's.
static s32 ArcAt(s32 y)
{
    return 86 + (111 * (y - 79) * (y - 79) + 10000) / 20000;
}

// Where a plate from y to y + h begins so as to follow the arc.
static s32 RowX(s32 y, s32 h)
{
    return max(ArcAt(y), ArcAt(y + h)) + 8;
}

// The bar: its ground and line; then the keys from the right, B the last.
static s32 Bar(void)
{
    KuroniaFillRect(W0, P_DARK, 0, 145, DISPLAY_WIDTH, 15);
    KuroniaFillRect(W0, P_GOLD, 0, 144, DISPLAY_WIDTH, 1);
    return KBAR_RIGHT;
}

static s32 Key(s32 right, const u8 *key, const u8 *what)
{
    return KuroniaKeyRight(W0, right, 144 + KBAR_KEY_Y, &sKeyColors, key, what);
}

static void Ball(s32 x, s32 y, bool32 caught)
{
    BlitBitmapRectToWindow(W0, sBall_Gfx, caught ? 0 : 16, 0, 64, 16, x, y, 9, 9);
}

// "0258", or the region's number in its Pokédex
static void NumberOf(u8 *dest, enum NationalDexOrder dexNum, bool32 national)
{
    ConvertIntToDecimalStringN(dest, national ? dexNum : NationalToRegionalOrder(dexNum), STR_CONV_MODE_LEADING_ZEROS, 4);
}

// tenths of a unit as "7,6 kg"
static void Measure(u8 *dest, u32 tenths, const u8 *unit)
{
    dest = ConvertIntToDecimalStringN(dest, tenths / 10, STR_CONV_MODE_LEFT_ALIGN, 4);
    *dest++ = gKuroniaLanguage == KLANG_SPANISH ? CHAR_COMMA : CHAR_PERIOD;
    dest = ConvertIntToDecimalStringN(dest, tenths % 10, STR_CONV_MODE_LEFT_ALIGN, 1);
    *dest++ = CHAR_SPACE;
    StringCopy(dest, unit);
}

// The list's left side whole: the picture is the caller's (see KuroniaDexPage_Pic); here its number and name on one line and its types.
static void UNUSED SideData(enum NationalDexOrder dexNum, bool32 national, bool32 seen)
{
    enum Species species = NationalPokedexNumToSpeciesForm(dexNum);
    u8 number[8];
    s32 x;

    NumberOf(number, dexNum, national);
    x = Print(FONT_SMALL, 7, 113, P_TYPE, P_SHADOW, number) + 6;
    KuroniaDexSide_NoChips();
    if (seen)
    {
        const u8 *name = GetSpeciesName(species);

        Print(GetFontIdToFit(name, FONT_NARROW, 0, 92 - x), x, 111, P_WHITE, P_SHADOW, name);
        KuroniaDexSide_Chip(0, GetSpeciesType(species, 0), 7, 127);
        if (GetSpeciesType(species, 1) != GetSpeciesType(species, 0))
            KuroniaDexSide_Chip(1, GetSpeciesType(species, 1), 7 + 34, 127);
    }
}

// The species' picture where a page has it, with the list's edge and shadow.
void KuroniaDexPage_Pic(u32 spriteId, enum Species species, bool32 info)
{
    KuroniaDexSide_Load(0);
    if (spriteId < MAX_SPRITES)
    {
        gSprites[spriteId].oam.priority = 0;
        KuroniaDexSide_Pic(spriteId, species, KPAGE_PIC_X, info ? KPAGE_INFO_PIC_Y : KPAGE_PIC_Y, !info);
    }
}

// Before a page's sprites are destroyed or the Pokédex goes back to its list.
void KuroniaDexPage_Leave(void)
{
    KuroniaDexSide_Free();
}

// --- INFO, and the new entry after a catch ----------------------------------------------------------------------------

static void Footprint(enum Species species, s32 x0, s32 y0, u32 color)
{
    const u8 *gfx = gSpeciesInfo[SanitizeSpeciesId(species)].footprint;
    s32 x, y;

    if (gfx == NULL)
        return;
    for (y = 0; y < 16; y++)
    {
        for (x = 0; x < 16; x++)
        {
            if (gfx[((y / 8) * 2 + x / 8) * 8 + y % 8] & (1 << (x % 8)))
                KuroniaFillRect(W0, color, x0 + x, y0 + y, 1, 1);
        }
    }
}

// The side stops where the description begins; number, name, kind, types, height and weight on rows that follow the arc.
void KuroniaDexPage_Info(enum NationalDexOrder dexNum, bool32 national, bool32 owned, bool32 newEntry)
{
    static const u8 sRowY[] = {17, 36, 55, 74};
    static const u8 sText_M[] = _("m"), sText_Kg[] = _("kg");
    enum Species species = NationalPokedexNumToSpeciesForm(dexNum);
    u8 text[40];
    s32 X[4], x, i, right;

    FillWindowPixelBuffer(W0, PIXEL_FILL(0));
    for (i = 0; i < 4; i++)
    {
        X[i] = RowX(sRowY[i], 17);
        Plate(X[i], sRowY[i], 17, i == 0, DISPLAY_WIDTH, 5);
    }
    Ball(X[0] + 11, sRowY[0] + 5, owned);
    NumberOf(text, dexNum, national);
    x = Print(FONT_SMALL, X[0] + 24, sRowY[0] + 2, P_ACCENT, P_SHADOW, text);
    Print(FONT_SMALL, x + 6, sRowY[0] + 2, P_WHITE, P_SHADOW, GetSpeciesName(species));

    if (owned)
        CopyMonCategoryText(species, text);
    else
        StringCopy(text, gText_5MarksPokemon);
    Print(GetFontIdToFit(text, FONT_SMALL, 0, 218 - X[1] - 10), X[1] + 10, sRowY[1] + 2, P_WHITE, P_SHADOW, text);
    if (owned)
        Footprint(species, 220, sRowY[1] + 1, P_SOFT);

    KuroniaDexSide_Load(0);
    KuroniaDexSide_NoChips();
    if (owned)
    {
        KuroniaDexSide_Chip(0, GetSpeciesType(species, 0), X[2] + 10, sRowY[2] + 3);
        if (GetSpeciesType(species, 1) != GetSpeciesType(species, 0))
            KuroniaDexSide_Chip(1, GetSpeciesType(species, 1), X[2] + 10 + 34, sRowY[2] + 3);
    }

    x = Print(FONT_SMALL, X[3] + 10, sRowY[3] + 2, P_SOFT, P_SHADOW, gKPageText_Height) + 5;
    if (owned)
        Measure(text, GetSpeciesHeight(species), sText_M);
    else
        StringCopy(text, sText_Unknown);
    Print(FONT_SMALL, x, sRowY[3] + 2, P_WHITE, P_SHADOW, text);
    if (owned)
        Measure(text, GetSpeciesWeight(species), sText_Kg);
    PrintRight(FONT_SMALL, 234, sRowY[3] + 2, P_WHITE, P_SHADOW, text);
    PrintRight(FONT_SMALL, 234 - GetStringWidth(FONT_SMALL, text, 0) - 4, sRowY[3] + 2, P_SOFT, P_SHADOW, gKPageText_Weight);

    if (owned)
    {
        u8 colors[3] = {P_NONE, P_WHITE, P_SHADOW};

        AddTextPrinterParameterized4(W0, FONT_SMALL, 8, 95, 0, 0, colors, TEXT_SKIP_DRAW, GetSpeciesPokedexDescription(species));
    }
    if (newEntry)
        Print(FONT_SMALL, (DISPLAY_WIDTH - GetStringWidth(FONT_SMALL, gKPageText_NewEntry, 0)) / 2, 1, P_ACCENT, P_NONE, gKPageText_NewEntry);
    right = Bar();
    if (newEntry)
        Key(right, gKKeyText_A, gKPageText_Next);
    else
        Key(right, gKKeyText_B, gKKeyText_Back);
}
