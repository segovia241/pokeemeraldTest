#include "global.h"
#include "bg.h"
#include "gpu_regs.h"
#include "international_string_util.h"
#include "contest_effect.h"
#include "item.h"
#include "kuronia_dex.h"
#include "kuronia_dex_pages.h"
#include "kuronia_gfx.h"
#include "kuronia_lang.h"
#include "kuronia_pokedex.h"
#include "main.h"
#include "menu.h"
#include "move.h"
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

const u8 gKPageText_Height[] = _("Height");
const u8 gKPageText_Weight[] = _("Weight");
const u8 gKPageText_Next[] = _("Next");
const u8 gKPageText_NewEntry[] = _("Added to the Pokédex!");
const u8 gKPageText_BaseStats[] = _("Base stats");
const u8 gKPageText_Total[] = _("Total");
const u8 gKPageText_Abilities[] = _("Abilities");
const u8 gKPageText_Hidden[] = _("Hidden");
const u8 gKPageText_Breeding[] = _("Breeding and more");
const u8 gKPageText_BreedingKey[] = _("Breeding");
const u8 gKPageText_Moves[] = _("Moves");
const u8 gKPageText_Gender[] = _("Gender");
const u8 gKPageText_Genderless[] = _("Unknown");
const u8 gKPageText_EggGroup[] = _("Egg");
const u8 gKPageText_Steps[] = _("Steps");
const u8 gKPageText_Catch[] = _("Catch");
const u8 gKPageText_Growth[] = _("Growth");
const u8 gKPageText_BaseExp[] = _("Base Exp.");
const u8 gKPageText_Friendship[] = _("Friendship");
const u8 gKPageText_Effort[] = _("Effort");
const u8 gKPageText_Items[] = _("Items");
const u8 gKPageText_None[] = _("None");
const u8 gKPageText_Catch0[] = _("Legendary");
const u8 gKPageText_Catch1[] = _("Very hard");
const u8 gKPageText_Catch2[] = _("Hard");
const u8 gKPageText_Catch3[] = _("Medium");
const u8 gKPageText_Catch4[] = _("Easy");
const u8 gKPageText_Catch5[] = _("Very easy");
const u8 gKPageText_Growth0[] = _("Medium fast");
const u8 gKPageText_Growth1[] = _("Erratic");
const u8 gKPageText_Growth2[] = _("Fluctuating");
const u8 gKPageText_Growth3[] = _("Medium slow");
const u8 gKPageText_Growth4[] = _("Fast");
const u8 gKPageText_Growth5[] = _("Slow");
const u8 gKPageText_Egg1[] = _("Monster");
const u8 gKPageText_Egg2[] = _("Water 1");
const u8 gKPageText_Egg3[] = _("Bug");
const u8 gKPageText_Egg4[] = _("Flying");
const u8 gKPageText_Egg5[] = _("Field");
const u8 gKPageText_Egg6[] = _("Fairy");
const u8 gKPageText_Egg7[] = _("Grass");
const u8 gKPageText_Egg8[] = _("Human-like");
const u8 gKPageText_Egg9[] = _("Water 3");
const u8 gKPageText_Egg10[] = _("Mineral");
const u8 gKPageText_Egg11[] = _("Amorphous");
const u8 gKPageText_Egg12[] = _("Water 2");
const u8 gKPageText_Egg13[] = _("Ditto");
const u8 gKPageText_Egg14[] = _("Dragon");
const u8 gKPageText_Power[] = _("Power");
const u8 gKPageText_Accuracy[] = _("Accuracy");
const u8 gKPageText_Physical[] = _("Physical");
const u8 gKPageText_Special[] = _("Special");
const u8 gKPageText_Status[] = _("Status");
const u8 gKPageText_Cool[] = _("Cool");
const u8 gKPageText_Beauty[] = _("Beauty");
const u8 gKPageText_Cute[] = _("Cute");
const u8 gKPageText_Smart[] = _("Smart");
const u8 gKPageText_Tough[] = _("Tough");
const u8 gKPageText_HowEgg[] = _("Egg");
const u8 gKPageText_HowLevel[] = _("Lv. ");
const u8 gKPageText_HowTM[] = _("TM");
const u8 gKPageText_HowHM[] = _("HM");
const u8 gKPageText_HowTutor[] = _("Tutor");
static const u8 sText_PP[] = _("PP");
static const u8 sText_Dashes[] = _("---");
extern const u8 gKSummaryText_HP[], gKSummaryText_Attack[], gKSummaryText_Defense[], gKSummaryText_SpAtk[], gKSummaryText_SpDef[], gKSummaryText_Speed[];

static EWRAM_DATA u8 sGround = 0;           // which of the grounds is up
static EWRAM_DATA u8 sPicId = 0;            // the species' picture on this page (MAX_SPRITES: none)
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

    sGround = kind;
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
    // straight into layer 1's tiles (the entry's pages keep them in block 0): the area page drops what waits to be copied
    CpuFill32(0, (void *)(BG_CHAR_ADDR(0) + (TAB_TILE - 1) * TILE_SIZE_4BPP), TILE_SIZE_4BPP);
    CpuCopy32(gKuroniaLanguage == KLANG_SPANISH ? sTabs_Es : sTabs_En, (void *)(BG_CHAR_ADDR(0) + TAB_TILE * TILE_SIZE_4BPP), sizeof(sTabs_Es));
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

// A text of any length in a box: broken into lines `lineHeight` apart, in the first of the small fonts with which it fits.
static void PrintFitted(s32 x, s32 y, s32 width, s32 height, s32 lineHeight, const u8 *text)
{
    u8 colors[3] = {P_NONE, P_WHITE, P_SHADOW};
    u32 font = KuroniaFitText(gStringVar4, text, gKuroniaFontsSmall, width, height, lineHeight);

    AddTextPrinterParameterized4(W0, font, x, y, 0, lineHeight - GetFontAttribute(font, FONTATTR_MAX_LETTER_HEIGHT), colors, TEXT_SKIP_DRAW, gStringVar4);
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
static void SideData(enum NationalDexOrder dexNum, bool32 national, bool32 seen)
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
    sPicId = spriteId < MAX_SPRITES ? spriteId : MAX_SPRITES;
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

// --- STATS: four states that A walks: base stats, abilities, breeding and the rest, moves ------------------------------

// A page's title on a plate of its own, with what goes at its right in the accent.
static void Head(const u8 *word, const u8 *right, s32 y)
{
    s32 x = ArcAt(y + 7) + 8;

    Plate(x, y, 14, FALSE, DISPLAY_WIDTH, 5);
    Print(FONT_SMALL, x + 9, y + 1, P_WHITE, P_SHADOW, word);
    if (right != NULL)
        PrintRight(FONT_SMALL, 234, y + 1, P_ACCENT, P_SHADOW, right);
}

static void StatsBase(enum Species species)
{
    static const u8 *const sNames[] = {gKSummaryText_HP, gKSummaryText_Attack, gKSummaryText_Defense, gKSummaryText_SpAtk, gKSummaryText_SpDef, gKSummaryText_Speed};
    u32 stats[6] = {GetSpeciesBaseHP(species), GetSpeciesBaseAttack(species), GetSpeciesBaseDefense(species), GetSpeciesBaseSpAttack(species), GetSpeciesBaseSpDefense(species), GetSpeciesBaseSpeed(species)};
    u8 text[24], *end;
    u32 i, total = 0;

    for (i = 0; i < 6; i++)
    {
        s32 y = 34 + i * 18, x = RowX(y, 15);

        total += stats[i];
        Plate(x, y, 15, FALSE, DISPLAY_WIDTH, 5);
        Print(FONT_SMALL, x + 9, y + 1, P_SOFT, P_SHADOW, sNames[i]);
        ConvertIntToDecimalStringN(text, stats[i], STR_CONV_MODE_LEFT_ALIGN, 3);
        PrintRight(FONT_SMALL, 185, y + 1, P_WHITE, P_SHADOW, text);
        KuroniaFillRect(W0, P_CELL, 189, y + 5, 45, 6);
        KuroniaFillRect(W0, P_GOLD, 189, y + 5, min(stats[i], 160) * 44 / 160 + 1, 6);
    }
    end = StringCopy(text, gKPageText_Total);
    *end++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(end, total, STR_CONV_MODE_LEFT_ALIGN, 3);
    Head(gKPageText_BaseStats, text, 17);
}

static void Abilities(enum Species species)
{
    enum Ability list[3];
    bool8 hidden[3];
    u32 n = 0, i;
    s32 pitch, h;

    for (i = 0; i < 3; i++)
    {
        enum Ability ability = GetAbilityBySpecies(species, i);

        if (ability != ABILITY_NONE && (n == 0 || (ability != list[0] && (n == 1 || ability != list[1]))))
        {
            hidden[n] = (i == 2);
            list[n++] = ability;
        }
    }
    Head(gKPageText_Abilities, NULL, 17);
    pitch = n > 2 ? 37 : 54;
    h = pitch - 4;
    for (i = 0; i < n; i++)
    {
        static const u8 sNumbers[][2] = {_("1"), _("2")};
        s32 y = 34 + i * pitch, x = RowX(y, h);

        Plate(x, y, h, i == 0, DISPLAY_WIDTH, 5);
        Print(FONT_SMALL, x + 9, y + 1, P_SOFT, P_SHADOW, hidden[i] ? gKPageText_Hidden : sNumbers[i]);
        PrintRight(FONT_SMALL, 234, y + 1, P_ACCENT, P_SHADOW, GetAbilityName(list[i]));
        PrintFitted(x + 8, y + 13, 226 - x, h - 13, 11, GetAbilityDescription(list[i]));
    }
}

static void BreedRow(u32 row, const u8 *label, const u8 *value)
{
    s32 y = 34 + row * 12, x = RowX(y, 10), e;

    Plate(x, y, 10, FALSE, DISPLAY_WIDTH, 3);
    e = Print(FONT_SMALL, x + 8, y - 2, P_SOFT, P_SHADOW, label);
    PrintRight(GetFontIdToFit(value, FONT_SMALL, 0, 228 - e), 234, y - 2, P_WHITE, P_SHADOW, value);
}

// a share in tenths of a percent as "87,5%"
static u8 *Percent(u8 *dest, u32 tenths)
{
    static const u8 sText_Percent[] = _("%");

    dest = ConvertIntToDecimalStringN(dest, tenths / 10, STR_CONV_MODE_LEFT_ALIGN, 3);
    if (tenths % 10 != 0)
    {
        *dest++ = gKuroniaLanguage == KLANG_SPANISH ? CHAR_COMMA : CHAR_PERIOD;
        dest = ConvertIntToDecimalStringN(dest, tenths % 10, STR_CONV_MODE_LEFT_ALIGN, 1);
    }
    return StringCopy(dest, sText_Percent);
}

static void Breeding(enum Species species)
{
    static const u8 *const sEgg[] = {NULL, gKPageText_Egg1, gKPageText_Egg2, gKPageText_Egg3, gKPageText_Egg4, gKPageText_Egg5, gKPageText_Egg6, gKPageText_Egg7, gKPageText_Egg8,
                                     gKPageText_Egg9, gKPageText_Egg10, gKPageText_Egg11, gKPageText_Egg12, gKPageText_Egg13, gKPageText_Egg14};
    static const u8 *const sGrowth[] = {gKPageText_Growth0, gKPageText_Growth1, gKPageText_Growth2, gKPageText_Growth3, gKPageText_Growth4, gKPageText_Growth5};
    static const u8 *const sCatch[] = {gKPageText_Catch0, gKPageText_Catch1, gKPageText_Catch2, gKPageText_Catch3, gKPageText_Catch4, gKPageText_Catch5};
    static const u8 *const sShort[] = {gKSummaryText_HP, gKSummaryText_Attack, gKSummaryText_Defense, gKSummaryText_SpAtk, gKSummaryText_SpDef, gKSummaryText_Speed};
    static const u8 sText_Male[] = _("♂ "), sText_Female[] = _("  ♀ "), sText_Comma[] = _(", "), sText_Open[] = _(" ("), sText_Close[] = _(")"), sText_Plus[] = _(" +"), sText_Slash[] = _(" / ");
    const struct SpeciesInfo *info = &gSpeciesInfo[species];
    u32 evs[6] = {info->evYield_HP, info->evYield_Attack, info->evYield_Defense, info->evYield_SpAttack, info->evYield_SpDefense, info->evYield_Speed};
    u8 *text = gStringVar4, *end;
    u32 i, n, rate = info->catchRate, g1 = info->eggGroups[0], g2 = info->eggGroups[1];
    bool32 noEggs = g1 == EGG_GROUP_NO_EGGS_DISCOVERED || g1 == EGG_GROUP_NONE || g1 >= ARRAY_COUNT(sEgg);

    Head(gKPageText_Breeding, NULL, 17);

    if (info->genderRatio == MON_GENDERLESS)
    {
        StringCopy(text, gKPageText_Genderless);
    }
    else
    {
        // the share of females, in tenths of a percent, by the steps the game's ratios take
        u32 female = info->genderRatio == MON_FEMALE ? 1000 : ((info->genderRatio * 1000 + 127) / 254 + 12) / 25 * 25;

        end = Percent(StringCopy(text, sText_Male), 1000 - female);
        Percent(StringCopy(end, sText_Female), female);
    }
    BreedRow(0, gKPageText_Gender, text);

    if (noEggs)
    {
        StringCopy(text, gKPageText_None);
    }
    else
    {
        end = StringCopy(text, sEgg[g1]);
        if (g2 != g1 && g2 != EGG_GROUP_NONE && g2 < ARRAY_COUNT(sEgg))
            StringCopy(StringCopy(end, sText_Comma), sEgg[g2]);
    }
    BreedRow(1, gKPageText_EggGroup, text);

    if (noEggs)
        StringCopy(text, sText_Dashes);
    else
        ConvertIntToDecimalStringN(text, info->eggCycles * 256, STR_CONV_MODE_LEFT_ALIGN, 5);
    BreedRow(2, gKPageText_Steps, text);

    end = StringCopy(text, sCatch[rate <= 10 ? 0 : rate <= 70 ? 1 : rate <= 100 ? 2 : rate <= 150 ? 3 : rate <= 200 ? 4 : 5]);
    end = ConvertIntToDecimalStringN(StringCopy(end, sText_Open), rate, STR_CONV_MODE_LEFT_ALIGN, 3);
    StringCopy(end, sText_Close);
    BreedRow(3, gKPageText_Catch, text);

    BreedRow(4, gKPageText_Growth, info->growthRate < ARRAY_COUNT(sGrowth) ? sGrowth[info->growthRate] : sText_Dashes);
    ConvertIntToDecimalStringN(text, info->expYield, STR_CONV_MODE_LEFT_ALIGN, 4);
    BreedRow(5, gKPageText_BaseExp, text);
    ConvertIntToDecimalStringN(text, info->friendship, STR_CONV_MODE_LEFT_ALIGN, 3);
    BreedRow(6, gKPageText_Friendship, text);

    for (i = 0, n = 0, end = text; i < 6; i++)
    {
        if (evs[i] != 0)
        {
            if (n++ != 0)
                end = StringCopy(end, sText_Comma);
            end = ConvertIntToDecimalStringN(StringCopy(StringCopy(end, sShort[i]), sText_Plus), evs[i], STR_CONV_MODE_LEFT_ALIGN, 1);
        }
    }
    if (n == 0)
        StringCopy(text, gKPageText_None);
    BreedRow(7, gKPageText_Effort, text);

    if (info->itemCommon == ITEM_NONE && info->itemRare == ITEM_NONE)
    {
        StringCopy(text, gKPageText_None);
    }
    else
    {
        end = text;
        if (info->itemCommon != ITEM_NONE)
            end = StringCopy(end, GetItemName(info->itemCommon));
        if (info->itemRare != ITEM_NONE && info->itemRare != info->itemCommon)
        {
            if (end != text)
                end = StringCopy(end, sText_Slash);
            StringCopy(end, GetItemName(info->itemRare));
        }
    }
    BreedRow(8, gKPageText_Items, text);
}

// How a move of the list is learned, in a few letters.
static void HowLearned(u8 *dest, enum Species species, u32 index, enum Move move, u32 numEgg, u32 numLevel)
{
    u32 i;

    if (index < numEgg)
    {
        StringCopy(dest, gKPageText_HowEgg);
    }
    else if (index < numEgg + numLevel)
    {
        ConvertIntToDecimalStringN(StringCopy(dest, gKPageText_HowLevel), GetSpeciesLevelUpLearnset(species)[index - numEgg].level, STR_CONV_MODE_LEFT_ALIGN, 3);
    }
    else
    {
        StringCopy(dest, gKPageText_HowTutor);
        for (i = 0; i < NUM_ALL_MACHINES; i++)
        {
            if (GetTMHMMoveId(i + 1) == move)
            {
                StringCopy(dest, i < NUM_TECHNICAL_MACHINES ? gKPageText_HowTM : gKPageText_HowHM);
                break;
            }
        }
    }
}

#define MOVE_ROWS   7

// The moves: the side takes the chosen move's type and holds its data, where the picture was; the species' name goes to the bar.
static void Moves(enum Species species, const struct KPageMoves *moves)
{
    static const u8 *const sCategory[] = {[DAMAGE_CATEGORY_PHYSICAL] = gKPageText_Physical, [DAMAGE_CATEGORY_SPECIAL] = gKPageText_Special, [DAMAGE_CATEGORY_STATUS] = gKPageText_Status};
    static const u8 *const sContest[] = {gKPageText_Cool, gKPageText_Beauty, gKPageText_Cute, gKPageText_Smart, gKPageText_Tough};
    static const u8 sText_Of[] = _(" / "), sText_Plus[] = _("+"), sText_Minus[] = _("  -");
    enum Move move = moves->get(moves->selected);
    u8 text[24], *end;
    s32 first, i, y;
    u32 value;
    const u8 *name = GetMoveName(move);

    // its data, on the side
    Print(GetFontIdToFit(name, FONT_NARROW, 0, 96), 7, 16, P_WHITE, P_SHADOW, name);
    KuroniaDexSide_NoChips();
    KuroniaDexSide_Chip(0, GetMoveType(move), 7, 34);
    if (GetMoveCategory(move) < ARRAY_COUNT(sCategory) && sCategory[GetMoveCategory(move)] != NULL)
        Print(FONT_SMALL, 43, 33, P_TYPE, P_SHADOW, sCategory[GetMoveCategory(move)]);
    for (i = 0; i < 3; i++)
    {
        static const u8 *const sLabels[] = {gKPageText_Power, gKPageText_Accuracy, sText_PP};

        y = 47 + i * 11;
        Print(FONT_SMALL, 7, y, P_TYPE, P_SHADOW, sLabels[i]);
        value = i == 0 ? GetMovePower(move) : i == 1 ? GetMoveAccuracy(move) : GetMovePP(move);
        if ((i == 0 && value < 2) || (i == 1 && value == 0))
            StringCopy(text, sText_Dashes);
        else
            ConvertIntToDecimalStringN(text, value, STR_CONV_MODE_LEFT_ALIGN, 3);
        PrintRight(FONT_SMALL, 80, y, P_WHITE, P_SHADOW, text);
    }
    if (GetMoveContestCategory(move) < ARRAY_COUNT(sContest))
    {
        u32 appeal = gContestEffects[GetMoveContestEffect(move)].appeal, jam = gContestEffects[GetMoveContestEffect(move)].jam;

        Print(FONT_SMALL, 7, 80, P_TYPE, P_SHADOW, sContest[GetMoveContestCategory(move)]);
        end = ConvertIntToDecimalStringN(StringCopy(text, sText_Plus), appeal == 0xFF ? 0 : appeal / 10, STR_CONV_MODE_LEFT_ALIGN, 1);
        ConvertIntToDecimalStringN(StringCopy(end, sText_Minus), jam == 0xFF ? 0 : jam / 10, STR_CONV_MODE_LEFT_ALIGN, 1);
        PrintRight(FONT_SMALL, 82, 80, P_WHITE, P_SHADOW, text);
    }
    PrintFitted(7, 97, 76, 47, 10, GetMoveDescription(move));

    // the list
    end = ConvertIntToDecimalStringN(text, moves->selected + 1, STR_CONV_MODE_LEFT_ALIGN, 3);
    ConvertIntToDecimalStringN(StringCopy(end, sText_Of), moves->total, STR_CONV_MODE_LEFT_ALIGN, 3);
    Head(gKPageText_Moves, text, 17);
    first = moves->selected - MOVE_ROWS / 2;
    if (first > (s32)moves->total - MOVE_ROWS)
        first = moves->total - MOVE_ROWS;
    if (first < 0)
        first = 0;
    for (i = 0; i < MOVE_ROWS && first + i < moves->total; i++)
    {
        bool32 on = (first + i == moves->selected);
        s32 x;

        y = 34 + i * 15;
        x = RowX(y, 13);
        move = moves->get(first + i);
        name = GetMoveName(move);
        Plate(x, y, 13, on, DISPLAY_WIDTH - 4, 5);
        HowLearned(text, species, first + i, move, moves->numEgg, moves->numLevel);
        Print(FONT_SMALL, x + 9, y, on ? P_ACCENT : P_SOFT, P_SHADOW, text);
        Print(GetFontIdToFit(name, FONT_SMALL, 0, 232 - (x + 44)), x + 44, y, on ? P_WHITE : P_SOFT, P_SHADOW, name);
    }
    if (moves->total > MOVE_ROWS)
    {
        s32 length = max(104 * MOVE_ROWS / moves->total, 4);

        KuroniaFillRect(W0, P_CELL, 237, 34, 2, 104);
        KuroniaFillRect(W0, P_GOLD, 237, 34 + (104 - length) * first / (moves->total - MOVE_ROWS), 2, length);
    }
}

void KuroniaDexPage_Stats(u32 state, enum NationalDexOrder dexNum, bool32 national, const struct KPageMoves *moves)
{
    static const u8 *const sNext[] = {gKPageText_Abilities, gKPageText_BreedingKey, gKPageText_Moves, gKPageText_BaseStats};
    enum Species species = NationalPokedexNumToSpeciesForm(dexNum);
    bool32 onMoves = (state == KSTATS_MOVES && moves->total != 0);
    s32 right;

    FillWindowPixelBuffer(W0, PIXEL_FILL(0));
    // the ground and the side's colors: the species', or the chosen move's
    if (sGround != (onMoves ? KPAGE_MOVES : KPAGE_FULL))
        KuroniaDexPage_Ground(onMoves ? KPAGE_MOVES : KPAGE_FULL, species);
    if (onMoves)
    {
        u16 soft = KuroniaDexSide_ColorsOfType(GetMoveType(moves->get(moves->selected)), PAL_SIDE);

        LoadPalette(&soft, BG_PLTT_ID(PAL_TEXT) + P_TYPE, PLTT_SIZEOF(1));
    }
    if (sPicId < MAX_SPRITES)
    {
        gSprites[sPicId].invisible = onMoves;
        if (onMoves)
            KuroniaDexSide_NoPic();
        else
            KuroniaDexSide_Pic(sPicId, species, KPAGE_PIC_X, KPAGE_PIC_Y, TRUE);
    }
    if (!onMoves)
        SideData(dexNum, national, TRUE);
    switch (state)
    {
    case KSTATS_BASE:
        StatsBase(species);
        break;
    case KSTATS_ABILITIES:
        Abilities(species);
        break;
    case KSTATS_BREEDING:
        Breeding(species);
        break;
    case KSTATS_MOVES:
        if (onMoves)
            Moves(species, moves);
        else
            Head(gKPageText_Moves, sText_Dashes, 17);
        break;
    }
    right = Bar();
    right = Key(right, gKKeyText_B, gKKeyText_Back);
    Key(right, gKKeyText_A, sNext[state]);
    if (onMoves)
        Print(FONT_NORMAL, 8, 145, P_WHITE, P_SHADOW, GetSpeciesName(species));
}
