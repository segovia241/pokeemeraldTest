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
#include "pokedex_cry_screen.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "trainer_pokemon_sprites.h"
#include "constants/items.h"
#include "constants/rtc.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "text_window.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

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
const u8 gKPageText_HowLevel[] = _("Lv.");
const u8 gKPageText_HowTM[] = _("TM");
const u8 gKPageText_HowHM[] = _("HM");
const u8 gKPageText_HowTutor[] = _("Tutor");
const u8 gKPageText_AtLevel[] = _("At level");
const u8 gKPageText_LevelUp[] = _("Level");
const u8 gKPageText_OnLevelUp[] = _("On leveling up");
const u8 gKPageText_WithFriendship[] = _("With friendship");
const u8 gKPageText_Stone[] = _("Stone");
const u8 gKPageText_Item[] = _("Item");
const u8 gKPageText_With[] = _("With");
const u8 gKPageText_Trade[] = _("Trade");
const u8 gKPageText_ByTrade[] = _("By trade");
const u8 gKPageText_SpecialWay[] = _("In a special way");
const u8 gKPageText_ByDay[] = _(", by day");
const u8 gKPageText_AtNight[] = _(", at night");
const u8 gKPageText_Cry[] = _("Cry");
const u8 gKPageText_Volume[] = _("Volume");
const u8 gKPageText_Listen[] = _("Listen");
const u8 gKPageText_Forms[] = _("Forms");
const u8 gKPageText_Evol[] = _("Evol.");
const u8 gKPageText_FormBase[] = _("Base");
const u8 gKPageText_FormOther[] = _("Form");
const u8 gKSearchText_Sort[] = _("Sort");
const u8 gKSearchText_Accept[] = _("OK");
const u8 gKSearchText_Name[] = _("Name");
const u8 gKSearchText_Color[] = _("Color");
const u8 gKSearchText_Type1[] = _("Type 1");
const u8 gKSearchText_Type2[] = _("Type 2");
const u8 gKSearchText_Order[] = _("Order");
const u8 gKSearchText_Mode[] = _("Mode");
const u8 gKSearchText_Any[] = _("Any");
const u8 gKSearchText_Red[] = _("Red");
const u8 gKSearchText_Blue[] = _("Blue");
const u8 gKSearchText_Yellow[] = _("Yellow");
const u8 gKSearchText_Green[] = _("Green");
const u8 gKSearchText_Black[] = _("Black");
const u8 gKSearchText_Brown[] = _("Brown");
const u8 gKSearchText_Purple[] = _("Purple");
const u8 gKSearchText_Gray[] = _("Gray");
const u8 gKSearchText_White[] = _("White");
const u8 gKSearchText_Pink[] = _("Pink");
const u8 gKSearchText_Numerical[] = _("Numerical");
const u8 gKSearchText_AToZ[] = _("A to Z");
const u8 gKSearchText_Heaviest[] = _("Heaviest");
const u8 gKSearchText_Lightest[] = _("Lightest");
const u8 gKSearchText_Tallest[] = _("Tallest");
const u8 gKSearchText_Smallest[] = _("Smallest");
const u8 gKSearchText_Hoenn[] = _("Hoenn");
const u8 gKSearchText_National[] = _("National");
const u8 gKSearchText_Searching[] = _("Searching…");
const u8 gKSearchText_Done[] = _("Search completed.");
const u8 gKSearchText_NoneFound[] = _("None found.");
const u8 gKTypeName_Normal[] = _("Normal");
const u8 gKTypeName_Fighting[] = _("Fighting");
const u8 gKTypeName_Flying[] = _("Flying");
const u8 gKTypeName_Poison[] = _("Poison");
const u8 gKTypeName_Ground[] = _("Ground");
const u8 gKTypeName_Rock[] = _("Rock");
const u8 gKTypeName_Bug[] = _("Bug");
const u8 gKTypeName_Ghost[] = _("Ghost");
const u8 gKTypeName_Steel[] = _("Steel");
const u8 gKTypeName_Fire[] = _("Fire");
const u8 gKTypeName_Water[] = _("Water");
const u8 gKTypeName_Grass[] = _("Grass");
const u8 gKTypeName_Electric[] = _("Electric");
const u8 gKTypeName_Psychic[] = _("Psychic");
const u8 gKTypeName_Ice[] = _("Ice");
const u8 gKTypeName_Dragon[] = _("Dragon");
const u8 gKTypeName_Dark[] = _("Dark");
const u8 gKTypeName_Fairy[] = _("Fairy");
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
    u32 font;
    s32 lines = 1, i;

    // a text with lines of its own (the English ones) has them for a wider box: here they are spaces
    for (i = 0; text[i] != EOS && i < 255; i++)
        gStringVar3[i] = (text[i] == CHAR_NEWLINE) ? CHAR_SPACE : text[i];
    gStringVar3[i] = EOS;
    font = KuroniaFitText(gStringVar4, gStringVar3, gKuroniaFontsSmall, width, height, lineHeight);

    // too long even in the narrowest letter: its lines come closer, down to nine rows apart
    for (i = 0; gStringVar4[i] != EOS; i++)
    {
        if (gStringVar4[i] == CHAR_NEWLINE)
            lines++;
    }
    if (lines > 1 && (lines - 1) * lineHeight + 10 > height)
        lineHeight = max((height - 10) / (lines - 1), 8);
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
static void SideData(enum Species species, enum NationalDexOrder dexNum, bool32 national, bool32 seen)
{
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
    const u8 *kind = NULL, *description = NULL;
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

    // Spanish has its own kind and text for the species itself, not for its other forms
    if (species == NationalPokedexNumToSpecies(dexNum))
    {
        kind = KuroniaSpeciesText(dexNum, KDEX_NAME);
        description = KuroniaSpeciesText(dexNum, KDEX_TEXT);
    }
    if (!owned)
        StringCopy(text, gText_5MarksPokemon);
    else if (kind != NULL)
        StringCopy(text, kind);
    else
        CopyMonCategoryText(species, text);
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

    if (owned && description != NULL)
    {
        PrintFitted(8, 95, 224, 48, 12, description);       // no lines of its own: broken to the page's width
    }
    else if (owned)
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
        dest = StringCopy(dest, gKPageText_HowLevel);
        *dest++ = CHAR_SPACE;
        ConvertIntToDecimalStringN(dest, GetSpeciesLevelUpLearnset(species)[index - numEgg].level, STR_CONV_MODE_LEFT_ALIGN, 3);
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
    KuroniaDexSide_Chip(0, GetMoveType(move), 7, 32);
    if (GetMoveCategory(move) < ARRAY_COUNT(sCategory) && sCategory[GetMoveCategory(move)] != NULL)
        Print(FONT_SMALL, 43, 31, P_TYPE, P_SHADOW, sCategory[GetMoveCategory(move)]);
    for (i = 0; i < 3; i++)
    {
        static const u8 *const sLabels[] = {gKPageText_Power, gKPageText_Accuracy, sText_PP};

        y = 45 + i * 10;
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

        Print(FONT_SMALL, 7, 75, P_TYPE, P_SHADOW, sContest[GetMoveContestCategory(move)]);
        end = ConvertIntToDecimalStringN(StringCopy(text, sText_Plus), appeal == 0xFF ? 0 : appeal / 10, STR_CONV_MODE_LEFT_ALIGN, 1);
        ConvertIntToDecimalStringN(StringCopy(end, sText_Minus), jam == 0xFF ? 0 : jam / 10, STR_CONV_MODE_LEFT_ALIGN, 1);
        PrintRight(FONT_SMALL, 82, 75, P_WHITE, P_SHADOW, text);
    }
    PrintFitted(7, 90, 76, 54, 10, GetMoveDescription(move));       // five lines at most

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
        SideData(species, dexNum, national, TRUE);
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

// --- EVOL. and its forms: the species' family, or its forms, on rows as the list's ------------------------------------
//
// Five places around the chosen one, which stands in the middle; the first and last half faded, as the list's (their part of the
// window takes a palette that is the window's own mixed into the red, and their icons are blended). The side shows the chosen one.

#define FAMILY_MAX      16
#define PAL_FADED       5
#define WHEEL_ROWS      5
#define WHEEL_X         96
#define WHEEL_Y         16
#define WHEEL_PITCH     26
#define WHEEL_MATRIX    31

struct KFamilyEntry
{
    u16 species;
    bool8 seen;
    const struct Evolution *evo;        // how it comes from the one before it; NULL for the first of the family and for forms
};

static EWRAM_DATA struct
{
    struct KFamilyEntry list[FAMILY_MAX];
    u8 count, cursor, forms, national;
    u16 current;                        // the species the page was opened for
    u16 picSpecies;
    u16 picId;
    u8 iconIds[WHEEL_ROWS];
    bool8 open;
} sWheel = {0};

static const u8 sWheelOff[WHEEL_ROWS] = {16, 5, 0, 5, 16};

static bool32 Seen(enum Species species)
{
    return GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_SEEN) != 0;
}

static void AddToFamily(enum Species species, const struct Evolution *evo, u32 depth)
{
    const struct Evolution *evolutions;
    u32 i;

    if (sWheel.count >= FAMILY_MAX || !IsSpeciesEnabled(species))
        return;
    for (i = 0; i < sWheel.count; i++)
    {
        if (sWheel.list[i].species == species)
            return;
    }
    sWheel.list[sWheel.count].species = species;
    sWheel.list[sWheel.count].evo = evo;
    sWheel.list[sWheel.count].seen = (species == sWheel.current) || Seen(species);
    sWheel.count++;
    evolutions = GetSpeciesEvolutions(species);
    for (i = 0; evolutions != NULL && depth < 3 && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method != EVO_NONE)
            AddToFamily(evolutions[i].targetSpecies, &evolutions[i], depth + 1);
    }
}

// How an evolution happens: a word for its row, and the whole of it for the bar.
static void HowEvolves(const struct Evolution *evo, u8 *tag, u8 *full)
{
    const struct EvolutionParam *params = evo->params;
    bool32 friendship = FALSE;
    u32 time = TIMES_OF_DAY_COUNT, held = ITEM_NONE, i;

    for (i = 0; params != NULL && params[i].condition != CONDITIONS_END; i++)
    {
        if (params[i].condition == IF_MIN_FRIENDSHIP)
            friendship = TRUE;
        else if (params[i].condition == IF_TIME)
            time = params[i].arg1;
        else if (params[i].condition == IF_NOT_TIME)
            time = params[i].arg1 == TIME_NIGHT ? TIME_DAY : TIME_NIGHT;
        else if (params[i].condition == IF_HOLD_ITEM)
            held = params[i].arg1;
    }
    switch (evo->method)
    {
    case EVO_LEVEL:
        if (evo->param > 1)
        {
            tag = StringCopy(tag, gKPageText_HowLevel);
            *tag++ = CHAR_SPACE;
            ConvertIntToDecimalStringN(tag, evo->param, STR_CONV_MODE_LEFT_ALIGN, 3);
            full = StringCopy(full, gKPageText_AtLevel);
            *full++ = CHAR_SPACE;
            full = ConvertIntToDecimalStringN(full, evo->param, STR_CONV_MODE_LEFT_ALIGN, 3);
        }
        else if (friendship)
        {
            StringCopy(tag, gKPageText_Friendship);
            full = StringCopy(full, gKPageText_WithFriendship);
        }
        else
        {
            StringCopy(tag, gKPageText_LevelUp);
            full = StringCopy(full, gKPageText_OnLevelUp);
        }
        break;
    case EVO_ITEM:
        StringCopy(tag, (evo->param >= ITEM_FIRE_STONE && evo->param <= ITEM_DAWN_STONE) ? gKPageText_Stone : gKPageText_Item);
        full = StringCopy(full, gKPageText_With);
        *full++ = CHAR_SPACE;
        full = StringCopy(full, GetItemName(evo->param));
        break;
    case EVO_TRADE:
        StringCopy(tag, gKPageText_Trade);
        full = StringCopy(full, gKPageText_ByTrade);
        break;
    default:
        StringCopy(tag, gKPageText_Special);
        full = StringCopy(full, gKPageText_SpecialWay);
        break;
    }
    if (held != ITEM_NONE && evo->method != EVO_ITEM)
    {
        static const u8 sText_Comma[] = _(", ");

        full = StringCopy(full, sText_Comma);
        full = StringCopy(full, GetItemName(held));
    }
    if (time == TIME_NIGHT)
        StringCopy(full, gKPageText_AtNight);
    else if (time != TIMES_OF_DAY_COUNT)
        StringCopy(full, gKPageText_ByDay);
}

static const u8 *FormTag(enum Species species)
{
    static const u8 sText_Alola[] = _("Alola"), sText_Galar[] = _("Galar"), sText_Hisui[] = _("Hisui"), sText_Paldea[] = _("Paldea"), sText_Mega[] = _("Mega"), sText_Gmax[] = _("Gigamax");
    const struct SpeciesInfo *info = &gSpeciesInfo[species];

    if (info->isAlolanForm)
        return sText_Alola;
    if (info->isGalarianForm)
        return sText_Galar;
    if (info->isHisuianForm)
        return sText_Hisui;
    if (info->isPaldeanForm)
        return sText_Paldea;
    if (info->isMegaEvolution)
        return sText_Mega;
    if (info->isGigantamax)
        return sText_Gmax;
    return species == GetFormSpeciesId(species, 0) ? gKPageText_FormBase : gKPageText_FormOther;
}

// The list's six-sided frame, 33 by 24, around (x + 16, y + 11).
static void Frame(s32 x, s32 y)
{
    s32 r;

    for (r = 0; r < 24; r++)
    {
        s32 in = r <= 11 ? (7 * (11 - r) + 5) / 11 : (7 * (r - 11) + 6) / 12;     // how far in from the widest row, the middle one
        s32 x0 = x + in, x1 = x + 32 - in;

        if (r == 0 || r == 23)
        {
            KuroniaFillRect(W0, P_GOLD, x0, y + r, x1 - x0 + 1, 1);
        }
        else
        {
            KuroniaFillRect(W0, P_CELL, x0 + 1, y + r, x1 - x0 - 1, 1);
            KuroniaFillRect(W0, P_GOLD, x0, y + r, 1, 1);
            KuroniaFillRect(W0, P_GOLD, x1, y + r, 1, 1);
        }
    }
}

static void WheelDraw(void)
{
    static const u8 sText_Unknown5[] = _("?????"), sText_Mark[] = _("?");
    struct KFamilyEntry *chosen = &sWheel.list[sWheel.cursor];
    enum NationalDexOrder dexNum = SpeciesToNationalPokedexNum(chosen->species);
    u16 *map = GetBgTilemapBuffer(2);
    u16 faded[16];
    u16 soft;
    u8 tag[32], full[64];
    s32 j, right;
    u32 i;

    FillWindowPixelBuffer(W0, PIXEL_FILL(0));
    PutWindowTilemap(W0);
    // the first and last places' part of the window, in the faded palette
    for (i = 0; i < 16; i++)
    {
        u32 c = gPlttBufferUnfaded[BG_PLTT_ID(PAL_TEXT) + i], back = gPlttBufferUnfaded[BG_PLTT_ID(PAL_TEXT)];
        u32 r = GET_R(back) + ((s32)(GET_R(c) - GET_R(back)) * 45) / 100, g = GET_G(back) + ((s32)(GET_G(c) - GET_G(back)) * 45) / 100, b = GET_B(back) + ((s32)(GET_B(c) - GET_B(back)) * 45) / 100;

        faded[i] = RGB(r, g, b);
    }
    LoadPalette(faded, BG_PLTT_ID(PAL_FADED), PLTT_SIZE_4BPP);
    for (j = 0; j < 3 && map != NULL; j++)
    {
        for (i = 12; i < 30; i++)
        {
            map[(2 + j) * 32 + i] = (map[(2 + j) * 32 + i] & 0xFFF) | (PAL_FADED << 12);
            map[(15 + j) * 32 + i] = (map[(15 + j) * 32 + i] & 0xFFF) | (PAL_FADED << 12);
        }
    }

    // the side: the chosen one's
    soft = KuroniaDexSide_Colors(chosen->seen ? chosen->species : SPECIES_NONE, PAL_SIDE);
    LoadPalette(&soft, BG_PLTT_ID(PAL_TEXT) + P_TYPE, PLTT_SIZEOF(1));
    if (sWheel.picSpecies != chosen->species)
    {
        KuroniaDexSide_NoPic();
        if (sWheel.picId != 0xFFFF)
            FreeAndDestroyMonPicSprite(sWheel.picId);
        sWheel.picId = CreateMonPicSprite(chosen->species, FALSE, 0xFE, TRUE, KPAGE_PIC_X, KPAGE_PIC_Y, 0, TAG_NONE);
        sWheel.picSpecies = chosen->species;
        KuroniaDexPage_Pic(sWheel.picId, chosen->species, FALSE);
    }
    SideData(chosen->species, dexNum, sWheel.national, TRUE);

    // the rows
    for (j = 0; j < WHEEL_ROWS; j++)
    {
        s32 index = sWheel.cursor + j - WHEEL_ROWS / 2, y = WHEEL_Y + j * WHEEL_PITCH, x = WHEEL_X + sWheelOff[j], e;
        bool32 on = (j == WHEEL_ROWS / 2);
        struct KFamilyEntry *entry;
        const u8 *name;

        if (sWheel.iconIds[j] < MAX_SPRITES)
            FreeAndDestroyMonIconSprite(&gSprites[sWheel.iconIds[j]]);
        sWheel.iconIds[j] = MAX_SPRITES;
        if (index < 0 || index >= sWheel.count)
            continue;
        entry = &sWheel.list[index];
        Plate(x + 14, y + 2, 19, on, DISPLAY_WIDTH, 6);
        Frame(x, y);
        if (!sWheel.forms && j > 0 && index > 0)        // a gold tick from the frame above: one family
            KuroniaFillRect(W0, P_GOLD, (x + WHEEL_X + sWheelOff[j - 1]) / 2 + 15, y - 2, 2, 2);
        tag[0] = EOS;
        if (sWheel.forms)
            StringCopy(tag, FormTag(entry->species));
        else if (entry->evo != NULL)
            HowEvolves(entry->evo, tag, full);
        name = entry->seen ? GetSpeciesName(entry->species) : sText_Unknown5;
        e = 235 - GetStringWidth(FONT_SMALL, tag, 0) - 6;
        Print(GetFontIdToFit(name, FONT_SMALL, 0, e - (x + 38)), x + 38, y + 4, !entry->seen ? P_UNSEEN : on ? P_WHITE : P_SOFT, P_SHADOW, name);
        PrintRight(FONT_SMALL, 235, y + 4, on ? P_ACCENT : P_SOFT, P_SHADOW, tag);
        if (entry->seen)
        {
            sWheel.iconIds[j] = CreateMonIcon(entry->species, SpriteCallbackDummy, x + 16, y + 11, 2, 0xFE);
            if (sWheel.iconIds[j] < MAX_SPRITES)
            {
                struct Sprite *icon = &gSprites[sWheel.iconIds[j]];

                icon->oam.priority = 0;
                icon->oam.affineMode = ST_OAM_AFFINE_NORMAL;
                icon->oam.matrixNum = WHEEL_MATRIX;
                icon->affineAnimPaused = TRUE;
                if (j == 0 || j == WHEEL_ROWS - 1)
                    icon->oam.objMode = ST_OAM_OBJ_BLEND;
            }
        }
        else
        {
            Print(FONT_SMALL, x + 16 - GetStringWidth(FONT_SMALL, sText_Mark, 0) / 2, y + 4, P_UNSEEN, P_NONE, sText_Mark);
        }
    }

    // the bar: at the left how the chosen one comes about, or that these are forms
    right = Bar();
    right = Key(right, gKKeyText_B, gKKeyText_Back);
    if (chosen->species != sWheel.current)
        right = Key(right, gKKeyText_A, gKKeyText_View);
    if (sWheel.forms)
        right = Key(right, gKKeyText_Start, gKPageText_Evol);
    else if (GetSpeciesFormTable(sWheel.current) != NULL)
        right = Key(right, gKKeyText_Start, gKPageText_Forms);
    full[0] = EOS;
    if (sWheel.forms)
        StringCopy(full, gKPageText_Forms);
    else if (chosen->evo != NULL)
        HowEvolves(chosen->evo, tag, full);
    Print(GetFontIdToFit(full, FONT_NORMAL, 0, right - 8), 8, 145, P_WHITE, P_SHADOW, full);
    CopyWindowToVram(W0, COPYWIN_FULL);
}

// The blend the faded icons need; after the Pokédex has set its registers.
void KuroniaDexPage_WheelRegisters(void)
{
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT2_BG2 | BLDCNT_TGT2_BG3 | BLDCNT_TGT2_BD);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(7, 9));
}

void KuroniaDexPage_WheelOpen(enum Species species, bool32 forms, bool32 national)
{
    u32 i;

    sWheel.count = 0;
    sWheel.cursor = 0;
    sWheel.forms = forms;
    sWheel.national = national;
    sWheel.current = species;
    sWheel.picSpecies = SPECIES_NONE;
    sWheel.picId = 0xFFFF;
    for (i = 0; i < WHEEL_ROWS; i++)
        sWheel.iconIds[i] = MAX_SPRITES;
    if (forms)
    {
        const u16 *table = GetSpeciesFormTable(species);

        for (i = 0; table != NULL && table[i] != FORM_SPECIES_END && sWheel.count < FAMILY_MAX; i++)
        {
            if (IsSpeciesEnabled(table[i]))
            {
                sWheel.list[sWheel.count].species = table[i];
                sWheel.list[sWheel.count].evo = NULL;
                sWheel.list[sWheel.count].seen = TRUE;
                sWheel.count++;
            }
        }
    }
    else
    {
        enum Species root = species;

        for (i = 0; i < 4 && GetSpeciesPreEvolution(root) != SPECIES_NONE; i++)
            root = GetSpeciesPreEvolution(root);
        AddToFamily(root, NULL, 0);
    }
    if (sWheel.count == 0)
    {
        sWheel.list[0].species = species;
        sWheel.list[0].evo = NULL;
        sWheel.list[0].seen = TRUE;
        sWheel.count = 1;
    }
    for (i = 0; i < sWheel.count; i++)
    {
        if (sWheel.list[i].species == species)
            sWheel.cursor = i;
    }
    KuroniaDexSide_Load(0);
    LoadMonIconPalettes();
    SetOamMatrix(WHEEL_MATRIX, 0x155, 0, 0, 0x155);     // three quarters of the size
    sWheel.open = TRUE;
    WheelDraw();
}

// Up and down among the ones seen. Gives the species chosen with A if it is not the page's own; else SPECIES_NONE.
enum Species KuroniaDexPage_WheelInput(void)
{
    s32 step = JOY_REPEAT(DPAD_DOWN) ? 1 : JOY_REPEAT(DPAD_UP) ? -1 : 0, at;

    if (!sWheel.open)
        return SPECIES_NONE;
    for (at = sWheel.cursor + step; step != 0 && at >= 0 && at < sWheel.count; at += step)
    {
        if (sWheel.list[at].seen)
        {
            sWheel.cursor = at;
            PlaySE(SE_DEX_SCROLL);
            WheelDraw();
            break;
        }
    }
    if (JOY_NEW(A_BUTTON) && sWheel.list[sWheel.cursor].species != sWheel.current)
        return sWheel.list[sWheel.cursor].species;
    return SPECIES_NONE;
}

void KuroniaDexPage_WheelClose(void)
{
    u32 i;

    if (!sWheel.open)
        return;
    for (i = 0; i < WHEEL_ROWS; i++)
    {
        if (sWheel.iconIds[i] < MAX_SPRITES)
            FreeAndDestroyMonIconSprite(&gSprites[sWheel.iconIds[i]]);
        sWheel.iconIds[i] = MAX_SPRITES;
    }
    FreeMonIconPalettes();
    KuroniaDexSide_Free();
    if (sWheel.picId != 0xFFFF)
        FreeAndDestroyMonPicSprite(sWheel.picId);
    sWheel.picId = 0xFFFF;
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    sWheel.open = FALSE;
}

// --- GRITO: the game's own moving waveform inside a plate, and the volume as bars --------------------------------------
//
// The waveform is the Pokédex's (src/pokedex_cry_screen.c): a window on layer 0 that it draws and slides. Here that layer comes in
// front of the ground, moved up into the plate and cut to the plate's inside by window 0; its palette is retinted to the page's.

#define CRY_WAVE_Y      35      // the waveform's 56 rows
#define CRY_PLATE_Y     33
#define CRY_PLATE_H     60
#define CRY_PAL         8       // the waveform window's, as the Pokédex has it
#define VOL_PLATE_Y     113
#define VOL_PLATE_H     28
#define VOL_COLUMNS     13
#define VOL_STEPS       6

static EWRAM_DATA u8 sVolume[VOL_COLUMNS] = {0};
static EWRAM_DATA u8 sVolumeTimer = 0;

static void VolumeBars(void)
{
    s32 x0 = RowX(VOL_PLATE_Y, VOL_PLATE_H) + 10, i, j;

    for (i = 0; i < VOL_COLUMNS; i++)
    {
        for (j = 0; j < VOL_STEPS; j++)
            KuroniaFillRect(W0, j >= sVolume[i] ? P_CELL : j < 4 ? P_GOLD : j < 5 ? P_WHITE : P_RED, x0 + i * 8, VOL_PLATE_Y + 23 - j * 4, 6, 2);
    }
}

void KuroniaDexPage_Cry(enum NationalDexOrder dexNum, bool32 national)
{
    enum Species species = NationalPokedexNumToSpeciesForm(dexNum);
    s32 right, i;

    FillWindowPixelBuffer(W0, PIXEL_FILL(0));
    KuroniaDexSide_Load(0);
    SideData(species, dexNum, national, TRUE);
    Head(gKPageText_Cry, NULL, 17);
    Plate(RowX(CRY_PLATE_Y, CRY_PLATE_H), CRY_PLATE_Y, CRY_PLATE_H, FALSE, DISPLAY_WIDTH, 5);
    Head(gKPageText_Volume, NULL, 97);
    Plate(RowX(VOL_PLATE_Y, VOL_PLATE_H), VOL_PLATE_Y, VOL_PLATE_H, FALSE, DISPLAY_WIDTH, 5);
    for (i = 0; i < VOL_COLUMNS; i++)
        sVolume[i] = 0;
    sVolumeTimer = 0;
    VolumeBars();
    right = Bar();
    right = Key(right, gKKeyText_B, gKKeyText_Back);
    Key(right, gKKeyText_A, gKPageText_Listen);
}

// The waveform's colors: its ground is the plate's, with the plate's faint lines; the wave itself, gold.
void KuroniaDexPage_CryColors(void)
{
    u16 colors[16];
    u32 i;

    for (i = 0; i < 16; i++)
        colors[i] = sKPageTextPal[P_GOLD];
    colors[0] = sKPageTextPal[P_PLATE];
    colors[1] = sKPageTextPal[P_PLATE];
    colors[2] = sKPageTextPal[P_CELL];
    LoadPalette(colors, BG_PLTT_ID(CRY_PAL), PLTT_SIZE_4BPP);
}

// After the Pokédex has set its registers for the page.
void KuroniaDexPage_CryRegisters(void)
{
    s32 left = RowX(CRY_PLATE_Y, CRY_PLATE_H) + 7;

    SetBgAttribute(0, BG_ATTR_PRIORITY, 1);
    ChangeBgY(0, (96 - CRY_WAVE_Y) << 8, BG_COORD_SET);        // the waveform's window stands at row 96 of its layer
    SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(left, DISPLAY_WIDTH));
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(CRY_WAVE_Y, CRY_WAVE_Y + 56));
    SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_ALL);
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_ALL & ~WINOUT_WIN01_BG0);
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
    ShowBg(0);
}

// Every frame the page is up: the volume, a column every four frames, the newest at the right.
void KuroniaDexPage_CryFrame(void)
{
    u32 i;

    if (++sVolumeTimer < 4)
        return;
    sVolumeTimer = 0;
    for (i = 0; i + 1 < VOL_COLUMNS; i++)
        sVolume[i] = sVolume[i + 1];
    sVolume[VOL_COLUMNS - 1] = min((KuroniaCry_Level() * VOL_STEPS + 63) / 64, VOL_STEPS);
    VolumeBars();
    CopyWindowToVram(W0, COPYWIN_GFX);
}

void KuroniaDexPage_CryLeave(void)
{
    ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
    SetBgAttribute(0, BG_ATTR_PRIORITY, 3);
    ChangeBgY(0, 0, BG_COORD_SET);
}

// --- TALLA: the two side by side need the whole width; no side ---------------------------------------------------------

#define SIZE_GROUND     129     // the row both stand on
#define SIZE_TRAINER_X  84
#define SIZE_MON_X      168

// `trainerScale` and `monScale`: the Pokédex's own, 256 for whole size and more for smaller. They place the names over the heads.
void KuroniaDexPage_Size(enum NationalDexOrder dexNum, u32 trainerScale, u32 monScale)
{
    static const u8 sText_M[] = _("m");
    enum Species species = NationalPokedexNumToSpeciesForm(dexNum);
    u8 text[40], *end;
    const u8 *name = GetSpeciesName(species);
    s32 i, y, right;

    FillWindowPixelBuffer(W0, PIXEL_FILL(0));
    Plate(6, 18, 122, FALSE, DISPLAY_WIDTH, 5);
    for (i = 1; i <= 6; i++)
        KuroniaFillRect(W0, P_CELL, 12, SIZE_GROUND - 1 - i * 16, 228, 1);
    KuroniaFillRect(W0, P_GOLD, 8, SIZE_GROUND, 232, 1);
    y = max(SIZE_GROUND - 64 * 256 / max(trainerScale, 256) - 13, 20);
    Print(FONT_SMALL, SIZE_TRAINER_X - GetStringWidth(FONT_SMALL, gSaveBlock2Ptr->playerName, 0) / 2, y, P_SOFT, P_SHADOW, gSaveBlock2Ptr->playerName);
    y = max(SIZE_GROUND - 64 * 256 / max(monScale, 256) - 13, 20);
    Print(FONT_SMALL, SIZE_MON_X - GetStringWidth(FONT_SMALL, name, 0) / 2, y, P_WHITE, P_SHADOW, name);
    right = Bar();
    Key(right, gKKeyText_B, gKKeyText_Back);
    end = StringCopy(text, name);
    *end++ = CHAR_SPACE;
    Measure(end, GetSpeciesHeight(species), sText_M);
    Print(FONT_NORMAL, 8, 145, P_WHITE, P_SHADOW, text);
}

// The Pokédex's two silhouettes, where this page has them and in its colors: the trainer gold, the species its type's light tone.
void KuroniaDexPage_SizeSprite(u32 spriteId, bool32 trainer, enum Species species)
{
    u16 color = trainer ? sKPageTextPal[P_GOLD] : KuroniaDexSide_Colors(species, PAL_SIDE);

    if (spriteId >= MAX_SPRITES)
        return;
    gSprites[spriteId].x = trainer ? SIZE_TRAINER_X : SIZE_MON_X;
    gSprites[spriteId].y = SIZE_GROUND - 32;
    FillPalette(color, OBJ_PLTT_ID(gSprites[spriteId].oam.paletteNum) + 1, PLTT_SIZEOF(15));
}

// --- The search (SELECT on the list): what to look for at the left, the choices of the row in hand at the right --------
//
// The Pokédex's own tasks keep every choice; this draws all of it from them each time something changes.

#define PAL_SWATCH      6
#define SEARCH_ROWS     6       // choices shown at once, as the Pokédex scrolls them

extern const u8 gKDexText_Search[];

// the swatches' ten colors, in the places of the window's palette that a swatch's tiles do not otherwise use
static const u8 sSwatchPlace[] = {P_WHITE, P_SOFT, P_ACCENT, P_UNSEEN, P_SHADOW, P_RED, P_DARK, P_CELL, P_BAR, P_TYPE};
static const u16 sSwatchColor[] = {RGB(27, 7, 7), RGB(8, 15, 28), RGB(30, 26, 8), RGB(10, 22, 11), RGB(5, 5, 6), RGB(18, 12, 7), RGB(20, 11, 25), RGB(17, 17, 18), RGB(30, 30, 30), RGB(31, 20, 25)};

static const u8 *SearchOption(u32 row, u32 index)
{
    static const u8 sABC[][4] = {_("ABC"), _("DEF"), _("GHI"), _("JKL"), _("MNO"), _("PQR"), _("STU"), _("VWX"), _("YZ")};
    static const u8 *const sColors[] = {gKSearchText_Red, gKSearchText_Blue, gKSearchText_Yellow, gKSearchText_Green, gKSearchText_Black, gKSearchText_Brown, gKSearchText_Purple, gKSearchText_Gray, gKSearchText_White, gKSearchText_Pink};
    // in the order the Pokédex lists the types to search by
    static const u8 *const sTypes[] = {gKTypeName_Normal, gKTypeName_Fighting, gKTypeName_Flying, gKTypeName_Poison, gKTypeName_Ground, gKTypeName_Rock, gKTypeName_Bug, gKTypeName_Ghost, gKTypeName_Steel,
                                       gKTypeName_Fire, gKTypeName_Water, gKTypeName_Grass, gKTypeName_Electric, gKTypeName_Psychic, gKTypeName_Ice, gKTypeName_Dragon, gKTypeName_Dark, gKTypeName_Fairy};
    static const u8 *const sOrders[] = {gKSearchText_Numerical, gKSearchText_AToZ, gKSearchText_Heaviest, gKSearchText_Lightest, gKSearchText_Tallest, gKSearchText_Smallest};
    static const u8 *const sModes[] = {gKSearchText_Hoenn, gKSearchText_National};

    switch (row)
    {
    case KSEARCH_NAME:
        return index == 0 ? gKSearchText_Any : index <= ARRAY_COUNT(sABC) ? sABC[index - 1] : NULL;
    case KSEARCH_COLOR:
        return index == 0 ? gKSearchText_Any : index <= ARRAY_COUNT(sColors) ? sColors[index - 1] : NULL;
    case KSEARCH_TYPE1:
    case KSEARCH_TYPE2:
        return index == 0 ? gKPageText_None : index <= ARRAY_COUNT(sTypes) ? sTypes[index - 1] : NULL;
    case KSEARCH_ORDER:
        return index < ARRAY_COUNT(sOrders) ? sOrders[index] : NULL;
    case KSEARCH_MODE:
        return index < ARRAY_COUNT(sModes) ? sModes[index] : NULL;
    }
    return NULL;
}

// One of the strip's two tabs, leaning as an entry's.
static void SearchTab(s32 x, bool32 on, const u8 *word)
{
    s32 r;

    for (r = 0; r <= 11 && on; r++)
    {
        s32 x0 = x + 5 - (5 * r + 5) / 11;

        if (r == 0 || r == 11)
        {
            KuroniaFillRect(W0, P_GOLD, x0, 1 + r, 51, 1);
        }
        else
        {
            KuroniaFillRect(W0, P_LIT, x0 + 1, 1 + r, 49, 1);
            KuroniaFillRect(W0, P_GOLD, x0, 1 + r, 1, 1);
            KuroniaFillRect(W0, P_GOLD, x0 + 50, 1 + r, 1, 1);
        }
    }
    Print(FONT_SMALL, x + 28 - GetStringWidth(FONT_SMALL, word, 0) / 2, 0, on ? P_WHITE : P_SOFT, P_NONE, word);
}

void KuroniaDexPage_Search(const struct KSearchView *view)
{
    static const u8 *const sLabels[] = {gKSearchText_Name, gKSearchText_Color, gKSearchText_Type1, gKSearchText_Type2, gKSearchText_Order, gKSearchText_Mode};
    u8 rows[4];
    u16 swatches[16];
    u16 *map = GetBgTilemapBuffer(2);
    const u8 *word;
    u32 count = 0, i;
    s32 right;
    bool32 onButton = (view->mode != KSEARCH_TOP && view->item == KSEARCH_OK);

    FillWindowPixelBuffer(W0, PIXEL_FILL(0));
    PutWindowTilemap(W0);
    SearchTab(0, view->topBar == 0, gKDexText_Search);
    SearchTab(56, view->topBar != 0, gKSearchText_Sort);

    // at the left: the rows of the tab that is open, and its button
    if (view->topBar == 0)
    {
        rows[count++] = KSEARCH_NAME;
        rows[count++] = KSEARCH_COLOR;
        rows[count++] = KSEARCH_TYPE1;
        rows[count++] = KSEARCH_TYPE2;
    }
    else
    {
        rows[count++] = KSEARCH_ORDER;
        if (view->national)
            rows[count++] = KSEARCH_MODE;
    }
    for (i = 0; i < count; i++)
    {
        s32 y = 18 + i * 17;
        bool32 on = (view->mode != KSEARCH_TOP && view->item == rows[i]);
        const u8 *value = SearchOption(rows[i], view->values[rows[i]]);

        Plate(4, y, 14, on, 114, 5);
        Print(FONT_SMALL, 15, y, on ? P_ACCENT : P_SOFT, P_SHADOW, sLabels[rows[i]]);
        if (value != NULL)
            PrintRight(FONT_SMALL, 109, y, P_WHITE, P_SHADOW, value);
    }
    word = view->topBar == 0 ? gKDexText_Search : gKSearchText_Accept;
    KuroniaButton(W0, 28, 122, 60, 18, P_DARK, onButton ? P_GOLD : P_EDGE, onButton ? P_LIT : P_PLATE);
    Print(FONT_NORMAL, 58 - GetStringWidth(FONT_NORMAL, word, 0) / 2, 123, P_WHITE, P_SHADOW, word);

    // at the right: the choices of the row in hand
    if (view->mode != KSEARCH_TOP && view->item < KSEARCH_OK)
    {
        u32 total = 0;

        while (SearchOption(view->item, total) != NULL)
            total++;
        if (view->item == KSEARCH_COLOR)
        {
            CpuCopy16(&gPlttBufferUnfaded[BG_PLTT_ID(PAL_TEXT)], swatches, sizeof(swatches));
            for (i = 0; i < ARRAY_COUNT(sSwatchPlace); i++)
                swatches[sSwatchPlace[i]] = sSwatchColor[i];
            LoadPalette(swatches, BG_PLTT_ID(PAL_SWATCH), PLTT_SIZE_4BPP);
        }
        for (i = 0; i < SEARCH_ROWS && view->listTop + i < total; i++)
        {
            s32 y = 18 + i * 15;
            u32 index = view->listTop + i;
            bool32 here = (i == view->listCursor), on = (here && view->mode == KSEARCH_PARAM);

            Plate(122, y, 13, on, 234, 5);
            Print(FONT_SMALL, 134, y, here ? P_WHITE : P_SOFT, P_SHADOW, SearchOption(view->item, index));
            if (view->item == KSEARCH_COLOR && index != 0 && map != NULL)
            {
                // a swatch: a square of one of the ten colors, its tiles in the palette that has them
                KuroniaFillRect(W0, sSwatchPlace[index - 1], 216, y + 3, 8, 8);
                map[((y + 3) / 8) * 32 + 27] = (map[((y + 3) / 8) * 32 + 27] & 0xFFF) | (PAL_SWATCH << 12);
                map[((y + 10) / 8) * 32 + 27] = (map[((y + 10) / 8) * 32 + 27] & 0xFFF) | (PAL_SWATCH << 12);
            }
        }
        if (total > SEARCH_ROWS)
        {
            s32 length = 88 * SEARCH_ROWS / total;

            KuroniaFillRect(W0, P_CELL, 237, 18, 2, 88);
            KuroniaFillRect(W0, P_GOLD, 237, 18 + (88 - length) * view->listTop / (total - SEARCH_ROWS), 2, length);
        }
    }

    right = Bar();
    right = Key(right, gKKeyText_B, gKKeyText_Back);
    if (view->message != NULL)
        Print(GetFontIdToFit(view->message, FONT_NORMAL, 0, right - 8), 8, 145, P_WHITE, P_SHADOW, view->message);
    CopyWindowToVram(W0, COPYWIN_FULL);
}
