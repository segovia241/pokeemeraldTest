#include "global.h"
#include "kuronia_summary.h"
#include "kuronia_gfx.h"
#include "kuronia_lang.h"
#include "bg.h"
#include "data.h"
#include "decompress.h"
#include "event_data.h"
#include "gpu_regs.h"
#include "item.h"
#include "item_icon.h"
#include "line_break.h"
#include "link.h"
#include "m4a.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "mon_markings.h"
#include "move.h"
#include "overworld.h"
#include "palette.h"
#include "party_menu.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_animation.h"
#include "pokemon_storage_system.h"
#include "pokemon_summary_screen.h"
#include "region_map.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/party_menu.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// See kuronia_summary.h.

#include "data/kuronia_party_geometry.h"    // the types' colors, the state tags' colors
#include "data/kuronia_summary_field.h"

// The places of the cards' palette: the party menu's plate's (tools/kuronia/party_screen.py); the third is the
// labels' color here.
enum { C_NONE, C_HEAD, C_ACCENT, C_LABEL, C_STATE1, C_STATE2, C_WHITE, C_DARK, C_GREY, C_GREEN, C_GREEN2, C_YELLOW, C_YELLOW2, C_RED, C_RED2, C_BLUE };
// The field's (tools/kuronia/summary_screen.py)
enum { FD_DARK = 1, FD_LEFT, FD_LEFT2, FD_LIGHT, FD_BASE, FD_DEEP, FD_DEEPER, FD_SHEEN, FD_GAP, FD_BRIGHT, FD_ACCENT,
       FD_PRINT };      // then the four of the Pokemon's region a step lighter, for the type's icon printed on it
// The head's: then a fill and an edge for each tab (3 + 2i, 4 + 2i)
enum { HD_WHITE = 11, HD_SOFT, HD_INK };
// The foot's (the party menu's)
enum { FT_WHITE = 5, FT_SHADE, FT_KEY, FT_KEY_BAND, FT_KEY_EDGE };

enum { PAL_FIELD, PAL_CARD, PAL_MOVES, PAL_HEAD = PAL_MOVES + MAX_MON_MOVES + 1, PAL_FOOT };
enum { WIN_LEFT, WIN_SIDE, WIN_BOTTOM, WIN_MOVES, WIN_HEAD = WIN_MOVES + MAX_MON_MOVES + 1, WIN_FOOT };
enum { PAGE_INFO, PAGE_STATS, PAGE_MOVES, PAGE_COUNT };
enum { VIEW_STATS, VIEW_IVS, VIEW_EVS, VIEW_COUNT };

#define TOP             16
#define PIC_X           195
#define PIC_Y           96
#define PIC_TILES       64
#define TYPE_SPRITES    (MAX_MON_MOVES + 4)    // the Pokemon's two, or a move's each and the one to learn; the last is the Tera type
#define TAG_PIC         0x7B00
#define TAG_OUTLINE     0x7B01
#define TAG_MARKS       0x7B02
#define TAG_TYPES       0x7B03
#define TAG_CATEGORY    0x7B04
#define TAG_ITEM        0x7B05
#define NUM_TYPE_CHIPS  21                     // a language's, in type_chips.png
#define PRINT_LEFT      15                     // the ground's columns that have the type's icon printed on them
#define PRINT_TILES     256                    // their tiles, one for each cell

static const u16 sCardPal[] = INCBIN_U16("graphics/kuronia/party/plate.gbapal");
static const u8 sBitsGfx[] = INCBIN_U8("graphics/kuronia/party/bits.4bpp");
static const u8 sMarksGfx[] = INCBIN_U8("graphics/kuronia/summary/marks.4bpp");
static const u16 sHeadPal[] = INCBIN_U16("graphics/kuronia/summary/head.gbapal");
static const u8 sHeadGfx[] = INCBIN_U8("graphics/kuronia/summary/head.4bpp");
static const u16 sFootPal[] = INCBIN_U16("graphics/kuronia/party/foot.gbapal");
static const u8 sFootGfx[] = INCBIN_U8("graphics/kuronia/party/foot.4bpp");
static const u16 sTypeChipsPal[] = INCBIN_U16("graphics/kuronia/summary/type_chips.gbapal");
static const u32 sTypeChipsGfx[] = INCBIN_U32("graphics/kuronia/summary/type_chips.4bpp");
static const u32 sTypeIconsGfx[] = INCBIN_U32("graphics/kuronia/party/type_icons.4bpp");
static const u32 sShadowGfx[] = INCBIN_U32("graphics/kuronia/party/marks.4bpp");
static const u16 sCategoryPal[] = INCBIN_U16("graphics/kuronia/summary/categories.gbapal");
static const u32 sCategoryGfx[] = INCBIN_U32("graphics/kuronia/summary/categories.4bpp");
static const u16 sBlankPal[16] = {0};

const u8 gKSummaryText_Info[] = _("INFO");
const u8 gKSummaryText_Stats[] = _("STATS");
const u8 gKSummaryText_Moves[] = _("MOVES");
const u8 gKSummaryText_Train[] = _("TRAIN");
const u8 gKSummaryText_Profile[] = _("PROFILE");
const u8 gKSummaryText_Number[] = _("No.");
const u8 gKSummaryText_Species[] = _("Species");
const u8 gKSummaryText_OT[] = _("OT");
const u8 gKSummaryText_Item[] = _("ITEM");
const u8 gKSummaryText_None[] = _("None");
const u8 gKSummaryText_Exp[] = _("Exp. Points");
const u8 gKSummaryText_ToNext[] = _("To Next Lv.");
const u8 gKSummaryText_Nature[] = _("Nature");
const u8 gKSummaryText_Met[] = _("Met");
const u8 gKSummaryText_MetAt[] = _("Lv.{STR_VAR_1}, {STR_VAR_2}");
const u8 gKSummaryText_Egg[] = _("A Pokémon Egg.");
const u8 gKSummaryText_EggWait[] = _("What will hatch from it?");
const u8 gKSummaryText_HP[] = _("HP");
const u8 gKSummaryText_Attack[] = _("Attack");
const u8 gKSummaryText_Defense[] = _("Defense");
const u8 gKSummaryText_SpAtk[] = _("Sp. Atk");
const u8 gKSummaryText_SpDef[] = _("Sp. Def");
const u8 gKSummaryText_Speed[] = _("Speed");
const u8 gKSummaryText_Ability[] = _("ABILITY");
const u8 gKSummaryText_PP[] = _("PP");
const u8 gKSummaryText_Power[] = _("Power");
const u8 gKSummaryText_Accuracy[] = _("Acc.");
const u8 gKSummaryText_ViewStats[] = _("Stats");
const u8 gKSummaryText_ViewIVs[] = _("IVs");
const u8 gKSummaryText_ViewEVs[] = _("EVs");
const u8 gKSummaryText_Tera[] = _("Tera");
const u8 gKSummaryText_Atk[] = _("Atk");
const u8 gKSummaryText_Def[] = _("Def");
const u8 gKSummaryText_Spe[] = _("Spe");
const u8 gKSummaryText_SpD[] = _("SpD");
const u8 gKSummaryText_SpA[] = _("SpA");
const u8 gKSummaryText_KeyPage[] = _("L/R");
const u8 gKSummaryText_KeyMon[] = _("U/D");
const u8 gKSummaryText_KeyA[] = _("A");
const u8 gKSummaryText_KeyB[] = _("B");
const u8 gKSummaryText_KeyStart[] = _("START");
const u8 gKSummaryText_KeySelect[] = _("SELECT");
const u8 gKSummaryText_HintDex[] = _("Dex");
const u8 gKSummaryText_HintPage[] = _("Page");
const u8 gKSummaryText_HintMon[] = _("Pokémon");
const u8 gKSummaryText_HintMoves[] = _("Moves");
const u8 gKSummaryText_HintView[] = _("View");
const u8 gKSummaryText_HintBack[] = _("Back");
const u8 gKSummaryText_HintSwap[] = _("Swap");
const u8 gKSummaryText_HintDone[] = _("Done");
const u8 gKSummaryText_HintForget[] = _("Forget");
const u8 gKSummaryText_HintCancel[] = _("Cancel");
const u8 gKSummaryText_HintCantForget[] = _("It can't be forgotten!");

// The natures' names in Spanish, in the order of the NATURE_ constants (the game's own have no label to translate by)
static const u8 *const sNaturesSpanish[NUM_NATURES] =
{
    COMPOUND_STRING("Fuerte"),
    COMPOUND_STRING("Huraña"),
    COMPOUND_STRING("Audaz"),
    COMPOUND_STRING("Firme"),
    COMPOUND_STRING("Pícara"),
    COMPOUND_STRING("Osada"),
    COMPOUND_STRING("Dócil"),
    COMPOUND_STRING("Plácida"),
    COMPOUND_STRING("Agitada"),
    COMPOUND_STRING("Floja"),
    COMPOUND_STRING("Miedosa"),
    COMPOUND_STRING("Activa"),
    COMPOUND_STRING("Seria"),
    COMPOUND_STRING("Alegre"),
    COMPOUND_STRING("Ingenua"),
    COMPOUND_STRING("Modesta"),
    COMPOUND_STRING("Afable"),
    COMPOUND_STRING("Mansa"),
    COMPOUND_STRING("Tímida"),
    COMPOUND_STRING("Alocada"),
    COMPOUND_STRING("Serena"),
    COMPOUND_STRING("Amable"),
    COMPOUND_STRING("Grosera"),
    COMPOUND_STRING("Cauta"),
    COMPOUND_STRING("Rara"),
};

static const u8 sDark[3] = {8, 10, 18};
static const u8 sWhite[3] = {255, 255, 255};
static const u8 sGround[3] = {10, 14, 24};

struct KSummary
{
    MainCallback callback;
    void *mons;
    struct Pokemon mon;
    u16 *fieldMap;
    u8 mode;
    u8 index, max;
    u8 page, minPage, maxPage;
    bool8 isBox;
    bool8 lockMoves;
    bool8 lockMon;
    bool8 isEgg;
    bool8 inside;           // the pad is among the moves
    u8 cursor;
    s8 swapFrom;
    u8 view;
    u8 moveCount;
    u16 moves[MAX_MON_MOVES + 1];
    u16 newMove;
    bool8 monStale, pageStale, footStale;
    bool8 cantForget;
    bool8 closing;
    bool8 toDex;
    enum Species species;
    u8 types[2];
    s8 drop;
    u8 picId, shadowId, categoryId, itemId;
    u8 outlineIds[4];
    u8 typeIds[TYPE_SPRITES];
    u16 picTile, frameTile, outlineTile, typesTile, categoryTile, itemTile;
    u8 uiPalette, itemPalette;
    u8 animState, animCmd, animTimer;
};

static EWRAM_DATA struct KSummary *sS = NULL;

// What is needed to open it again on the way back from the Pokedex
static EWRAM_DATA struct
{
    MainCallback callback;
    void *mons;
    u8 mode, index, max;
    bool8 isBox;
} sBack = {0};

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 1 },     // the cards
    { .bg = 1, .charBaseIndex = 2, .mapBaseIndex = 30, .priority = 3 },     // the ground
    { .bg = 3, .charBaseIndex = 0, .mapBaseIndex = 29, .priority = 1 },     // head and foot
};

#define MOVE_WINDOW(i) [WIN_MOVES + i] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 2 + 2 * i, .width = 19, .height = 2, .paletteNum = PAL_MOVES + i, .baseBlock = 0x1A0 + 38 * i }
static const struct WindowTemplate sWindows[] =
{
    [WIN_LEFT] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 2, .width = 19, .height = 16, .paletteNum = PAL_CARD, .baseBlock = 1 },
    [WIN_SIDE] = { .bg = 0, .tilemapLeft = 19, .tilemapTop = 2, .width = 11, .height = 6, .paletteNum = PAL_CARD, .baseBlock = 0x131 },
    [WIN_BOTTOM] = { .bg = 0, .tilemapLeft = 19, .tilemapTop = 15, .width = 11, .height = 3, .paletteNum = PAL_CARD, .baseBlock = 0x173 },
    MOVE_WINDOW(0), MOVE_WINDOW(1), MOVE_WINDOW(2), MOVE_WINDOW(3), MOVE_WINDOW(4),
    [WIN_HEAD] = { .bg = 3, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 2, .paletteNum = PAL_HEAD, .baseBlock = 0x260 },
    [WIN_FOOT] = { .bg = 3, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = PAL_FOOT, .baseBlock = 0x29C },
    DUMMY_WIN_TEMPLATE
};

static const struct OamData sOamPic = { .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2 };
static const struct OamData sOamShadow = { .shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 2, .objMode = ST_OAM_OBJ_BLEND };
static const struct OamData sOamType = { .shape = SPRITE_SHAPE(32x16), .size = SPRITE_SIZE(32x16), .priority = 0 };
static const struct OamData sOamItem = { .shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 0 };
static const struct OamData sOamCategory = { .shape = SPRITE_SHAPE(32x16), .size = SPRITE_SIZE(32x16), .priority = 0 };
#define TEMPLATE(tiles, colors, oamData) { .tileTag = tiles, .paletteTag = colors, .oam = &oamData, .anims = gDummySpriteAnimTable, \
                                           .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy }
static const struct SpriteTemplate sPicTemplate = TEMPLATE(TAG_PIC, TAG_PIC, sOamPic);
static const struct SpriteTemplate sOutlineTemplate = TEMPLATE(TAG_OUTLINE, TAG_MARKS, sOamPic);
static const struct SpriteTemplate sShadowTemplate = TEMPLATE(TAG_MARKS, TAG_MARKS, sOamShadow);
static const struct SpriteTemplate sTypeTemplate = TEMPLATE(TAG_TYPES, TAG_TYPES, sOamType);
static const struct SpriteTemplate sItemTemplate = TEMPLATE(TAG_ITEM, TAG_ITEM, sOamItem);
static const struct SpriteTemplate sCategoryTemplate = TEMPLATE(TAG_CATEGORY, TAG_CATEGORY, sOamCategory);

static void Task_KSummary(u8 taskId);
static void CB2_BackFromDex(void);

// --- colors and small drawing -------------------------------------------------------------------------------------

static void Mix(u8 *out, const u8 *a, const u8 *b, u32 t)       // t of 256 parts of b
{
    u32 i;

    for (i = 0; i < 3; i++)
        out[i] = (a[i] * (256 - t) + b[i] * t) >> 8;
}

static u16 Pack(const u8 *c)
{
    return RGB(c[0] >> 3, c[1] >> 3, c[2] >> 3);
}

static u16 Mixed(const u8 *a, const u8 *b, u32 t)
{
    u8 c[3];

    Mix(c, a, b, t);
    return Pack(c);
}

static void SetColor(u32 index, u16 color)
{
    gPlttBufferUnfaded[index] = color;
    if (!gPaletteFade.active)
        gPlttBufferFaded[index] = color;
}

static const u8 *TypeColor(u32 type)
{
    if (type >= ARRAY_COUNT(sTypeColors))
        type = TYPE_NORMAL;
    return sTypeColors[type];
}

static void Rect(u8 windowId, u32 color, s32 x, s32 y, s32 width, s32 height)
{
    KuroniaFillRect(windowId, color, x, y, width, height);
}

// A plate with cut corners: a head of `headHeight` rows in the head's color, the rest dark, an edge all around.
static void Card(u8 windowId, s32 x, s32 y, s32 width, s32 height, s32 headHeight)
{
    s32 row, cut = 4;

    for (row = 0; row < height; row++)
    {
        s32 inset = 0;

        if (row < cut)
            inset = cut - row;
        else if (row >= height - cut)
            inset = cut - (height - 1 - row);
        Rect(windowId, row < headHeight ? C_HEAD : C_DARK, x + inset, y + row, width - 2 * inset, 1);
        if (row == 0 || row == height - 1)
        {
            Rect(windowId, C_ACCENT, x + inset, y + row, width - 2 * inset, 1);
        }
        else
        {
            Rect(windowId, C_ACCENT, x + inset, y + row, 1, 1);
            Rect(windowId, C_ACCENT, x + width - 1 - inset, y + row, 1, 1);
        }
    }
    if (headHeight > 0 && headHeight < height)
        Rect(windowId, C_ACCENT, x + 1, y + headHeight, width - 2, 1);
}

static void Print(u8 windowId, s32 x, s32 y, u32 color, const u8 *text)
{
    u8 colors[3] = {TEXT_COLOR_TRANSPARENT, color, C_DARK};

    AddTextPrinterParameterized3(windowId, FONT_SMALL, x, y, colors, TEXT_SKIP_DRAW, text);
}

static void PrintFit(u8 windowId, s32 x, s32 y, u32 color, const u8 *text, u32 width)
{
    u8 colors[3] = {TEXT_COLOR_TRANSPARENT, color, C_DARK};

    AddTextPrinterParameterized3(windowId, GetFontIdToFit(text, FONT_SMALL, 0, width), x, y, colors, TEXT_SKIP_DRAW, text);
}

static void PrintRight(u8 windowId, s32 right, s32 y, u32 color, const u8 *text)
{
    Print(windowId, right - GetStringWidth(FONT_SMALL, text, 0), y, color, text);
}

static const u8 *Number(u32 value)
{
    ConvertIntToDecimalStringN(gStringVar4, value, STR_CONV_MODE_LEFT_ALIGN, 7);
    return gStringVar4;
}

static void Bit(u8 windowId, u16 srcX, u16 srcY, u16 x, u16 y, u16 width, u16 height)
{
    BlitBitmapRectToWindow(windowId, sBitsGfx, srcX, srcY, 224, 40, x, y, width, height);
}

static void Line(u8 windowId, u32 color, s32 x0, s32 y0, s32 x1, s32 y1)
{
    s32 dx = (x1 > x0) ? x1 - x0 : x0 - x1, dy = (y1 > y0) ? y0 - y1 : y1 - y0, sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1, err = dx + dy;

    while (TRUE)
    {
        Rect(windowId, color, x0, y0, 1, 1);
        if (x0 == x1 && y0 == y1)
            break;
        if (2 * err >= dy)
            err += dy, x0 += sx;
        else
            err += dx, y0 += sy;
    }
}

// A filled shape of six corners with no dents (the chart's area).
static void FillHexagon(u8 windowId, u32 color, const s16 (*points)[2])
{
    s32 y, top = points[0][1], bottom = points[0][1], i;

    for (i = 1; i < 6; i++)
    {
        if (points[i][1] < top)
            top = points[i][1];
        if (points[i][1] > bottom)
            bottom = points[i][1];
    }
    for (y = top; y <= bottom; y++)
    {
        s32 left = 1000, right = -1000;

        for (i = 0; i < 6; i++)
        {
            s32 x0 = points[i][0], y0 = points[i][1], x1 = points[(i + 1) % 6][0], y1 = points[(i + 1) % 6][1], x;

            if ((y < y0 && y < y1) || (y > y0 && y > y1))
                continue;
            if (y0 == y1)
            {
                left = min(left, min(x0, x1));
                right = max(right, max(x0, x1));
                continue;
            }
            x = x0 + (x1 - x0) * (y - y0) / (y1 - y0);
            left = min(left, x);
            right = max(right, x);
        }
        if (left <= right)
            Rect(windowId, color, left, y, right - left + 1, 1);
    }
}

// --- the Pokemon --------------------------------------------------------------------------------------------------

static void LoadMon(void)
{
    u32 i;

    if (sS->isBox)
        BoxMonToMon(&((struct BoxPokemon *)sS->mons)[sS->index], &sS->mon);
    else
        sS->mon = ((struct Pokemon *)sS->mons)[sS->index];
    sS->species = GetMonData(&sS->mon, MON_DATA_SPECIES);
    sS->isEgg = GetMonData(&sS->mon, MON_DATA_IS_EGG);
    sS->types[0] = sS->isEgg ? TYPE_NORMAL : GetSpeciesType(sS->species, 0);
    sS->types[1] = sS->isEgg ? TYPE_NORMAL : GetSpeciesType(sS->species, 1);
    sS->drop = sS->isEgg ? 0 : (s32)gSpeciesInfo[sS->species].frontPicYOffset - (s32)gSpeciesInfo[sS->species].enemyMonElevation;
    sS->moveCount = 0;
    for (i = 0; i < MAX_MON_MOVES; i++)
    {
        sS->moves[i] = GetMonData(&sS->mon, MON_DATA_MOVE1 + i);
        if (sS->moves[i] != MOVE_NONE)
            sS->moveCount = i + 1;
    }
    sS->moves[MAX_MON_MOVES] = sS->newMove;
    if (sS->isEgg)
        sS->page = PAGE_INFO;
}

static bool32 HasMon(u32 index)
{
    if (sS->isBox)
        return GetBoxMonData(&((struct BoxPokemon *)sS->mons)[index], MON_DATA_SPECIES) != SPECIES_NONE;
    return GetMonData(&((struct Pokemon *)sS->mons)[index], MON_DATA_SPECIES) != SPECIES_NONE;
}

// The type's icon, printed once and again on the Pokemon's region: a pixel of the icon takes the lighter twin of the
// ground's color. Each cell of the region has a tile of its own (see CB2_KSummaryInit).
static void PrintGround(void)
{
    const u32 *icon = &sTypeIconsGfx[(sS->types[0] < NUM_TYPE_CHIPS ? sS->types[0] : TYPE_NORMAL) * 32];
    u32 tx, ty, row, column;

    for (ty = TOP / 8; ty < 18; ty++)
    {
        for (tx = PRINT_LEFT; tx < 30; tx++)
        {
            const u32 *src = &sFieldTiles[(sFieldMap[ty * 32 + tx] & 0x3FF) * 8];
            u32 *dest = (u32 *)(BG_CHAR_ADDR(2) + (PRINT_TILES + (ty - TOP / 8) * 30 + tx) * TILE_SIZE_4BPP);

            for (row = 0; row < 8; row++)
            {
                u32 pixels = src[row], y = ty * 8 + row - TOP - 1, line = y / 18;

                if (y % 18 < 16 && ty * 8 + row > TOP)
                {
                    for (column = 0; column < 8; column++)
                    {
                        u32 color = (pixels >> (column * 4)) & 15, x = (tx * 8 + column + (line & 1) * 12) % 24;

                        if (color >= FD_LIGHT && color <= FD_DEEPER && x < 16
                         && ((icon[(y % 18 / 8 * 2 + x / 8) * 8 + y % 18 % 8] >> (x % 8 * 4)) & 15) > 1)
                            pixels += (FD_PRINT - FD_LIGHT) << (column * 4);
                    }
                }
                dest[row] = pixels;
            }
        }
    }
}

// The ground and the cards take their colors from the first type.
static void SetTypeColors(void)
{
    const u8 *type = TypeColor(sS->types[0]);
    u8 left[3], base[3];
    u32 i;

    Mix(left, sDark, type, 51);
    Mix(base, sDark, type, 184);
    SetColor(0, Pack(sDark));
    SetColor(FD_DARK, Pack(sDark));
    SetColor(FD_LEFT, Pack(left));
    SetColor(FD_LEFT2, Mixed(left, sDark, 77));
    SetColor(FD_LIGHT, Mixed(base, sWhite, 36));
    SetColor(FD_BASE, Pack(base));
    SetColor(FD_DEEP, Mixed(base, sDark, 67));
    SetColor(FD_DEEPER, Mixed(base, sDark, 118));
    SetColor(FD_SHEEN, Mixed(base, sWhite, 67));
    SetColor(FD_GAP, RGB(0, 0, 1));
    SetColor(FD_BRIGHT, RGB(29, 31, 31));
    SetColor(FD_ACCENT, Mixed(type, sWhite, 115));
    for (i = 0; i < 4; i++)
    {
        static const u8 sShades[4] = {0, 0, 67, 118};
        u8 ground[3];

        Mix(ground, base, i == 0 ? sWhite : sDark, i == 0 ? 36 : sShades[i]);
        SetColor(FD_PRINT + i, Mixed(ground, sWhite, 44));
    }
    PrintGround();

    SetColor(BG_PLTT_ID(PAL_CARD) + C_HEAD, Mixed(sGround, type, 115));
    SetColor(BG_PLTT_ID(PAL_CARD) + C_ACCENT, Mixed(type, sWhite, 141));
    SetColor(BG_PLTT_ID(PAL_CARD) + C_LABEL, Mixed(type, sWhite, 179));

    for (i = 0; i < PAGE_COUNT; i++)
    {
        bool32 on = i == sS->page;

        SetColor(BG_PLTT_ID(PAL_HEAD) + 3 + 2 * i, on ? Mixed(sDark, type, 192) : RGB(2, 2, 4));
        SetColor(BG_PLTT_ID(PAL_HEAD) + 4 + 2 * i, on ? RGB(29, 31, 31) : RGB(5, 7, 10));
    }
    // The sprites' own: the outline; the shadow's ring (half see-through, as the party menu's)
    SetColor(OBJ_PLTT_ID(sS->uiPalette) + 1, Mixed(type, sWhite, 205));
    SetColor(OBJ_PLTT_ID(sS->uiPalette) + 2, Mixed(sDark, base, 123));
    SetColor(OBJ_PLTT_ID(sS->uiPalette) + 3, RGB_BLACK);
}

static u32 *ObjTiles(u32 tile)
{
    return (u32 *)(OBJ_VRAM0 + tile * TILE_SIZE_4BPP);
}

static void StopAnim(void)
{
    struct Sprite *sprite = &gSprites[sS->picId];

    if (sprite->oam.affineMode != ST_OAM_AFFINE_OFF)
    {
        FreeOamMatrix(sprite->oam.matrixNum);
        sprite->oam.affineMode = ST_OAM_AFFINE_OFF;
        sprite->oam.matrixNum = 0;
        CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, ST_OAM_AFFINE_OFF);
    }
    sprite->hFlip = FALSE;
    sprite->x2 = sprite->y2 = 0;
    sprite->callback = SpriteCallbackDummy;
    sprite->oam.tileNum = sS->picTile;
    sS->animState = 0;
}

// The picture (both frames), its outline, its colors, where it stands, and its shadow by the third generation's
// rule: only under those that stand off the ground.
static void LoadPic(void)
{
    struct Sprite *sprite = &gSprites[sS->picId];
    u32 personality = GetMonData(&sS->mon, MON_DATA_PERSONALITY), i;
    void *buffer = Alloc(MON_PIC_SIZE * MAX_MON_PIC_FRAMES);
    bool32 shadow = !sS->isEgg && gSpeciesInfo[sS->species].enemyMonElevation != 0;

    StopAnim();
    if (buffer != NULL)
    {
        const u32 *src = buffer;
        u32 *dest = ObjTiles(sS->outlineTile);

        LoadSpecialPokePicIsEgg(buffer, sS->species, personality, TRUE, sS->isEgg);
        CpuCopy32(buffer, ObjTiles(sS->picTile), MON_PIC_SIZE);
        if (!sS->isEgg && HasTwoFramesAnimation(sS->species))
            CpuCopy32((u8 *)buffer + MON_PIC_SIZE, ObjTiles(sS->frameTile), MON_PIC_SIZE);
        else
            CpuCopy32(buffer, ObjTiles(sS->frameTile), MON_PIC_SIZE);
        for (i = 0; i < PIC_TILES * 8; i++)
            dest[i] = (src[i] | src[i] >> 1 | src[i] >> 2 | src[i] >> 3) & 0x11111111;
        Free(buffer);
    }
    LoadPalette(GetMonSpritePalFromSpeciesAndPersonalityIsEgg(sS->species, GetMonData(&sS->mon, MON_DATA_IS_SHINY), personality, sS->isEgg),
                OBJ_PLTT_ID(sprite->oam.paletteNum), PLTT_SIZE_4BPP);
    sprite->x = PIC_X;
    sprite->y = PIC_Y + sS->drop;
    sprite->invisible = FALSE;
    for (i = 0; i < 4; i++)
    {
        static const s8 sAround[4][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};

        gSprites[sS->outlineIds[i]].x = PIC_X + sAround[i][0];
        gSprites[sS->outlineIds[i]].y = PIC_Y + sS->drop + sAround[i][1];
        gSprites[sS->outlineIds[i]].invisible = FALSE;
    }
    gSprites[sS->shadowId].x = PIC_X;
    gSprites[sS->shadowId].y = PIC_Y + 27;
    gSprites[sS->shadowId].invisible = !shadow;
    sS->animState = sS->isEgg ? 0 : 1;
    sS->animTimer = 4;
}

// Its cry, its second frame and its movement, a moment after it shows.
static void RunAnim(void)
{
    struct Sprite *sprite = &gSprites[sS->picId];
    u32 i;

    switch (sS->animState)
    {
    case 1:
        if (gPaletteFade.active || --sS->animTimer != 0)
            break;
        for (i = 0; i < ARRAY_COUNT(sprite->data); i++)
            sprite->data[i] = 0;
        sprite->data[1] = TRUE;     // not mirrored
        for (i = 0; i < 4; i++)
            gSprites[sS->outlineIds[i]].invisible = TRUE;   // the outline is the first frame's
        if (GetMonData(&sS->mon, MON_DATA_HP) != 0 || sS->isBox)
            PlayCry_Normal(sS->species, 0);
        StartMonSummaryAnimation(sprite, gSpeciesInfo[sS->species].frontAnimId);
        sS->animCmd = HasTwoFramesAnimation(sS->species) ? 0 : 0xFF;
        sS->animTimer = 0;
        sS->animState = 2;
        break;
    case 2:
        if (sS->animCmd != 0xFF)
        {
            if (sS->animTimer != 0)
            {
                sS->animTimer--;
            }
            else
            {
                const union AnimCmd *cmd = &gSpeciesInfo[sS->species].frontAnimFrames[1][sS->animCmd];

                if (cmd->type < 0)
                {
                    sS->animCmd = 0xFF;
                    sprite->oam.tileNum = sS->picTile;
                }
                else
                {
                    sprite->oam.tileNum = cmd->frame.imageValue ? sS->frameTile : sS->picTile;
                    sS->animTimer = cmd->frame.duration ? cmd->frame.duration - 1 : 0;
                    sS->animCmd++;
                }
            }
        }
        if (sS->animCmd == 0xFF && sprite->callback == SpriteCallbackDummy)
        {
            StopAnim();
            for (i = 0; i < 4; i++)
                gSprites[sS->outlineIds[i]].invisible = FALSE;
        }
        break;
    }
}

// A type's chip, its upper left corner at (x, y); its picture begins two rows under it.
static void SetTypeSprite(u32 which, u32 type, s32 x, s32 y)
{
    struct Sprite *sprite = &gSprites[sS->typeIds[which]];

    if (type >= NUM_TYPE_CHIPS)
        type = TYPE_NORMAL;
    if (gKuroniaLanguage != KLANG_SPANISH)
        type += NUM_TYPE_CHIPS;
    CpuCopy32(&sTypeChipsGfx[type * 64], ObjTiles(sS->typesTile + which * 8), 8 * TILE_SIZE_4BPP);
    sprite->x = x + 16;
    sprite->y = y + 8;
    sprite->invisible = FALSE;
}

static void HidePageSprites(void)
{
    u32 i;

    for (i = 2; i < TYPE_SPRITES; i++)
        gSprites[sS->typeIds[i]].invisible = TRUE;
    gSprites[sS->categoryId].invisible = TRUE;
    gSprites[sS->itemId].invisible = TRUE;
}

// --- the parts that stay --------------------------------------------------------------------------------------------

static void DrawHead(void)
{
    static const u8 *const sNames[PAGE_COUNT] = {gKSummaryText_Info, gKSummaryText_Stats, gKSummaryText_Moves};
    u8 *text;
    u32 i;

    BlitBitmapToWindow(WIN_HEAD, sHeadGfx, 0, 0, 240, 16);
    for (i = 0; i < PAGE_COUNT; i++)
    {
        u8 colors[3] = {TEXT_COLOR_TRANSPARENT, i == sS->page ? HD_WHITE : HD_SOFT, HD_INK};

        AddTextPrinterParameterized3(WIN_HEAD, FONT_SMALL, 6 + i * 58 + 29 - GetStringWidth(FONT_SMALL, sNames[i], 0) / 2, 0, colors, TEXT_SKIP_DRAW, sNames[i]);
    }
    {
        u8 colors[3] = {TEXT_COLOR_TRANSPARENT, HD_WHITE, HD_INK};

        text = ConvertIntToDecimalStringN(gStringVar4, sS->index + 1, STR_CONV_MODE_LEFT_ALIGN, 2);
        *text++ = CHAR_SLASH;
        ConvertIntToDecimalStringN(text, sS->max + 1, STR_CONV_MODE_LEFT_ALIGN, 2);
        AddTextPrinterParameterized3(WIN_HEAD, FONT_SMALL, 234 - GetStringWidth(FONT_SMALL, gStringVar4, 0), 0, colors, TEXT_SKIP_DRAW, gStringVar4);
    }
    CopyWindowToVram(WIN_HEAD, COPYWIN_GFX);
}

static s32 Hint(s32 x, const u8 *key, const u8 *what)
{
    static const u8 sColors[3] = {TEXT_COLOR_TRANSPARENT, FT_WHITE, FT_SHADE};
    s32 width = GetStringWidth(FONT_SMALL, key, 0) + 6;

    Rect(WIN_FOOT, FT_KEY_EDGE, x, 3, width, 11);
    Rect(WIN_FOOT, FT_KEY, x + 1, 4, width - 2, 9);
    AddTextPrinterParameterized3(WIN_FOOT, FONT_SMALL, x + 3, 1, sColors, TEXT_SKIP_DRAW, key);
    AddTextPrinterParameterized3(WIN_FOOT, FONT_SMALL_NARROW, x + width + 2, 1, sColors, TEXT_SKIP_DRAW, what);
    return x + width + GetStringWidth(FONT_SMALL_NARROW, what, 0) + 5;
}

// The Pokedex from the first page: not amid a battle or a link, and only where its list has the species.
static bool32 CanOpenDex(void)
{
    return sS->page == PAGE_INFO && !sS->isEgg && (sS->mode == SUMMARY_MODE_NORMAL || sS->mode == SUMMARY_MODE_BOX) && !gMain.inBattle
        && !gReceivedRemoteLinkPlayers && FlagGet(FLAG_SYS_POKEDEX_GET) && Pokedex_HasInList(sS->species);
}

static void DrawFoot(void)
{
    s32 x = 21;

    BlitBitmapToWindow(WIN_FOOT, sFootGfx, 0, 0, 240, 16);
    if (sS->cantForget)
    {
        static const u8 sColors[3] = {TEXT_COLOR_TRANSPARENT, FT_WHITE, FT_SHADE};

        AddTextPrinterParameterized3(WIN_FOOT, FONT_SMALL, x, 1, sColors, TEXT_SKIP_DRAW, gKSummaryText_HintCantForget);
    }
    else if (sS->mode == SUMMARY_MODE_SELECT_MOVE)
    {
        x = Hint(x, gKSummaryText_KeyA, gKSummaryText_HintForget);
        x = Hint(x, gKSummaryText_KeyB, gKSummaryText_HintCancel);
    }
    else if (sS->inside)
    {
        x = Hint(x, gKSummaryText_KeyA, gKSummaryText_HintSwap);
        x = Hint(x, gKSummaryText_KeyB, gKSummaryText_HintDone);
    }
    else
    {
        if (!sS->isEgg)
            x = Hint(x, gKSummaryText_KeyPage, gKSummaryText_HintPage);
        if (!sS->lockMon && sS->max > 0)
            x = Hint(x, gKSummaryText_KeyMon, gKSummaryText_HintMon);
        if (sS->page == PAGE_MOVES && !sS->lockMoves && !sS->isEgg)
            x = Hint(x, gKSummaryText_KeyA, gKSummaryText_HintMoves);
        if (sS->page == PAGE_STATS)
            x = Hint(x, gKSummaryText_KeyStart, gKSummaryText_HintView);
        if (CanOpenDex())
            x = Hint(x, gKSummaryText_KeySelect, gKSummaryText_HintDex);
        x = Hint(x, gKSummaryText_KeyB, gKSummaryText_HintBack);
    }
    CopyWindowToVram(WIN_FOOT, COPYWIN_GFX);
    sS->footStale = FALSE;
}

// The party menu's plate: name, gender, level, state, types (sprites) and Kuronia's HP; under the picture, a ball
// and the marks.
static void DrawSide(void)
{
    static const s8 sTags[] =
    {
        [AILMENT_NONE] = -1, [AILMENT_PSN] = 0, [AILMENT_PRZ] = 1, [AILMENT_SLP] = 2, [AILMENT_FRZ] = 3,
        [AILMENT_BRN] = 4, [AILMENT_PKRS] = -1, [AILMENT_FNT] = 5, [AILMENT_FRB] = 3,
    };
    static const u8 sMarkPictures[] = {0, 2, 1, 3};     // the game's marks are circle, square, triangle, heart
    u8 name[POKEMON_NAME_LENGTH + 1];
    u32 hp = GetMonData(&sS->mon, MON_DATA_HP), maxHp = GetMonData(&sS->mon, MON_DATA_MAX_HP), i, marks;
    u32 ailment = GetMonAilment(&sS->mon);
    u8 *text;

    FillWindowPixelBuffer(WIN_SIDE, PIXEL_FILL(0));
    Card(WIN_SIDE, 0, 2, 88, 46, 13);
    GetMonData(&sS->mon, MON_DATA_NICKNAME, name);
    StringGet_Nickname(name);
    if (!sS->isEgg)
    {
        u32 gender = GetMonGender(&sS->mon), count = (sS->types[1] != sS->types[0] && sS->types[1] != TYPE_NONE && sS->types[1] != TYPE_MYSTERY) ? 2 : 1;
        s32 tag = (ailment < ARRAY_COUNT(sTags)) ? sTags[ailment] : -1, room;
        bool32 shiny = GetMonData(&sS->mon, MON_DATA_IS_SHINY);

        text = StringCopy(gStringVar4, gKuroniaLanguage == KLANG_SPANISH ? COMPOUND_STRING("Nv") : gText_LevelSymbol);
        ConvertIntToDecimalStringN(text, GetMonData(&sS->mon, MON_DATA_LEVEL), STR_CONV_MODE_LEFT_ALIGN, 3);
        PrintRight(WIN_SIDE, 83, 1, C_YELLOW, gStringVar4);
        room = 83 - GetStringWidth(FONT_SMALL, gStringVar4, 0) - 3 - 6 - (shiny ? 9 : 0);
        PrintFit(WIN_SIDE, 6, 1, C_WHITE, name, room);
        if (shiny)
        {
            static const u8 sStar[7] = {0x08, 0x08, 0x7F, 0x3E, 0x1C, 0x36, 0x22};
            s32 x = 6 + min(room, GetStringWidth(GetFontIdToFit(name, FONT_SMALL, 0, room), name, 0)) + 2, column;

            for (i = 0; i < 7; i++)
                for (column = 0; column < 7; column++)
                    if (sStar[i] >> column & 1)
                        Rect(WIN_SIDE, C_YELLOW, x + column, 5 + i, 1, 1);
        }
        if (gender == MON_MALE)
            Bit(WIN_SIDE, 0, 16, 77, 18, 8, 10);
        else if (gender == MON_FEMALE)
            Bit(WIN_SIDE, 8, 16, 77, 18, 8, 10);
        if (tag >= 0)
        {
            LoadPalette(sStateColors[tag], BG_PLTT_ID(PAL_CARD) + C_STATE1, sizeof(sStateColors[tag]));
            Bit(WIN_SIDE, tag * 32, 32, 5, 39, 28, 8);
        }
        for (i = 0; i < 2; i++)
        {
            if (i < count)
                SetTypeSprite(i, sS->types[i], 152 + 6 + i * 34, TOP + 15);
            else
                gSprites[sS->typeIds[i]].invisible = TRUE;
        }
        // Kuronia's HP: label, a gauge as wide as the plate, the numbers under it
        if (!sS->isBox || maxHp != 0)
        {
            u32 fill = 0, bright = C_GREEN, deep = C_GREEN2;
            u8 glyphs[10];
            u32 count2 = 0, value, div, j;
            s32 x;

            Bit(WIN_SIDE, gKuroniaLanguage == KLANG_SPANISH ? 16 : 0, 0, 5, 30, 16, 7);
            Rect(WIN_SIDE, C_DARK, 22, 31, 60, 5);
            Rect(WIN_SIDE, C_GREY, 23, 32, 58, 3);
            Rect(WIN_SIDE, C_WHITE, 23, 33, 58, 1);
            if (maxHp != 0 && hp != 0)
            {
                fill = max(1, hp * 58 / maxHp);
                if (hp * 5 <= maxHp)
                    bright = C_RED, deep = C_RED2;
                else if (hp * 2 <= maxHp)
                    bright = C_YELLOW, deep = C_YELLOW2;
                Rect(WIN_SIDE, deep, 23, 32, fill, 3);
                Rect(WIN_SIDE, bright, 23, 33, fill, 1);
            }
            for (j = 0; j < 2; j++)
            {
                bool32 started = FALSE;

                value = (j == 0) ? hp : maxHp;
                for (div = 1000; div != 0; div /= 10)
                {
                    u32 digit = value / div % 10;

                    if (digit != 0 || started || div == 1)
                        glyphs[count2++] = digit, started = TRUE;
                }
                if (j == 0)
                    glyphs[count2++] = 10;
            }
            x = 83;
            for (j = 0; j < count2; j++)
                x -= (glyphs[j] == 10) ? 5 : 7;
            for (j = 0; j < count2; j++)
            {
                Bit(WIN_SIDE, glyphs[j] * 8, 8, x, 38, 8, 8);
                x += (glyphs[j] == 10) ? 5 : 7;
            }
        }
    }
    else
    {
        PrintFit(WIN_SIDE, 6, 1, C_WHITE, name, 76);
        gSprites[sS->typeIds[0]].invisible = TRUE;
        gSprites[sS->typeIds[1]].invisible = TRUE;
    }
    CopyWindowToVram(WIN_SIDE, COPYWIN_GFX);

    FillWindowPixelBuffer(WIN_BOTTOM, PIXEL_FILL(0));
    Card(WIN_BOTTOM, 0, 8, 88, 13, 0);
    BlitBitmapRectToWindow(WIN_BOTTOM, sMarksGfx, 48, 0, 64, 16, 4, 9, 10, 10);
    marks = GetMonData(&sS->mon, MON_DATA_MARKINGS);
    for (i = 0; i < NUM_MON_MARKINGS; i++)
        BlitBitmapRectToWindow(WIN_BOTTOM, sMarksGfx, sMarkPictures[i] * 8, (marks >> i & 1) ? 8 : 0, 64, 16, 22 + i * 14, 10, 8, 8);
    CopyWindowToVram(WIN_BOTTOM, COPYWIN_GFX);
}

// --- the pages ------------------------------------------------------------------------------------------------------

static void Row(s32 y, const u8 *label, const u8 *value, u32 color)
{
    Print(WIN_LEFT, 10, y, C_LABEL, label);
    if (value != NULL)
    {
        u32 room = 126 - GetStringWidth(FONT_SMALL, label, 0), font = GetFontIdToFit(value, FONT_SMALL, 0, room), width = GetStringWidth(font, value, 0);

        PrintFit(WIN_LEFT, 140 - min(room, width), y, color, value, room);
    }
}

// Its description under the ability's name, in the two lines there are.
static void DrawAbility(s32 y)
{
    enum Ability ability = GetMonAbility(&sS->mon);

    Card(WIN_LEFT, 4, y, 142, 40, 13);
    Print(WIN_LEFT, 10, y - 1, C_LABEL, gKSummaryText_Ability);
    PrintRight(WIN_LEFT, 140, y - 1, C_WHITE, gAbilitiesInfo[ability].name);
    StringCopy(gStringVar4, gAbilitiesInfo[ability].description);
    BreakStringAutomatic(gStringVar4, 132, 2, FONT_SMALL, HIDE_SCROLL_PROMPT);
    Print(WIN_LEFT, 9, y + 13, C_WHITE, gStringVar4);
}

// What it holds: the item's own picture, nothing behind it.
static void DrawItem(s32 y)
{
    u32 item = GetMonData(&sS->mon, MON_DATA_HELD_ITEM);
    s32 x = item != ITEM_NONE ? 38 : 10;

    Card(WIN_LEFT, 4, y, 142, 28, 0);
    Print(WIN_LEFT, x, y, C_LABEL, gKSummaryText_Item);
    PrintFit(WIN_LEFT, x, y + 13, item != ITEM_NONE ? C_WHITE : C_GREY, item != ITEM_NONE ? GetItemName(item) : gKSummaryText_None, 140 - x);
    if (item != ITEM_NONE && AllocItemIconTemporaryBuffers())
    {
        DecompressDataWithHeaderWram(GetItemIconPic(item), gItemIconDecompressionBuffer);
        CpuFill32(0, gItemIcon4x4Buffer, 0x200);
        CopyItemIconPicTo4x4Buffer(gItemIconDecompressionBuffer, gItemIcon4x4Buffer);
        CpuCopy32(gItemIcon4x4Buffer, ObjTiles(sS->itemTile), 0x200);
        FreeItemIconTemporaryBuffers();
        LoadPalette(GetItemIconPalette(item), OBJ_PLTT_ID(sS->itemPalette), PLTT_SIZE_4BPP);
        gSprites[sS->itemId].x = 10 + 16;
        gSprites[sS->itemId].y = TOP + y + 2 + 16;
        gSprites[sS->itemId].invisible = FALSE;
    }
}

static void DrawInfo(void)
{
    u8 buffer[32];
    u8 *text;

    Card(WIN_LEFT, 4, 2, 142, 50, 13);
    if (sS->isEgg)
    {
        Print(WIN_LEFT, 10, 1, C_WHITE, gKSummaryText_Profile);
        Row(16, gKSummaryText_Species, gText_EggNickname, C_WHITE);
        Card(WIN_LEFT, 4, 55, 142, 28, 0);
        Print(WIN_LEFT, 10, 55, C_WHITE, gKSummaryText_Egg);
        Print(WIN_LEFT, 10, 67, C_WHITE, gKSummaryText_EggWait);
        return;
    }
    text = StringCopy(gStringVar4, gKSummaryText_Number);
    *text++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(text, SpeciesToNationalPokedexNum(sS->species), STR_CONV_MODE_LEADING_ZEROS, 4);
    Print(WIN_LEFT, 10, 1, C_LABEL, gStringVar4);
    PrintRight(WIN_LEFT, 140, 1, C_WHITE, GetSpeciesName(sS->species));
    GetMonData(&sS->mon, MON_DATA_OT_NAME, buffer);
    buffer[PLAYER_NAME_LENGTH] = EOS;
    text = StringCopy(gStringVar4, buffer);
    *text++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(text, GetMonData(&sS->mon, MON_DATA_OT_ID) & 0xFFFF, STR_CONV_MODE_LEADING_ZEROS, 5);
    Row(14, gKSummaryText_OT, gStringVar4, C_BLUE);
    Row(26, gKSummaryText_Nature, gKuroniaLanguage == KLANG_SPANISH ? sNaturesSpanish[GetNature(&sS->mon)] : gNaturesInfo[GetNature(&sS->mon)].name, C_WHITE);
    ConvertIntToDecimalStringN(gStringVar1, GetMonData(&sS->mon, MON_DATA_MET_LEVEL), STR_CONV_MODE_LEFT_ALIGN, 3);
    GetMapNameGeneric(gStringVar2, GetMonData(&sS->mon, MON_DATA_MET_LOCATION));
    StringExpandPlaceholders(gStringVar4, gKSummaryText_MetAt);
    Row(38, gKSummaryText_Met, gStringVar4, C_WHITE);

    DrawAbility(55);
    DrawItem(98);
}

static void DrawExp(s32 y)
{
    u32 level = GetMonData(&sS->mon, MON_DATA_LEVEL), exp = GetMonData(&sS->mon, MON_DATA_EXP);
    u32 rate = gSpeciesInfo[sS->species].growthRate, toNext = 0, part = 0;

    if (level < MAX_LEVEL)
    {
        u32 from = gExperienceTables[rate][level], to = gExperienceTables[rate][level + 1];

        toNext = to - exp;
        if (to > from && exp >= from)
            part = (exp - from) * 130 / (to - from);
    }
    Card(WIN_LEFT, 4, y, 142, 34, 0);
    Row(y, gKSummaryText_Exp, Number(exp), C_WHITE);
    Row(y + 12, gKSummaryText_ToNext, Number(toNext), C_WHITE);
    Rect(WIN_LEFT, C_GREY, 9, y + 27, 132, 4);
    Rect(WIN_LEFT, C_DARK, 10, y + 28, 130, 2);
    Rect(WIN_LEFT, C_BLUE, 10, y + 28, part, 2);
}

// The six stats in the screen's order: as the game's numbers of them, and where each one's value is in each view
static const u8 sStatIds[NUM_STATS] = {STAT_HP, STAT_ATK, STAT_DEF, STAT_SPATK, STAT_SPDEF, STAT_SPEED};
static const u8 sStatData[VIEW_COUNT][NUM_STATS] =
{
    {MON_DATA_MAX_HP, MON_DATA_ATK, MON_DATA_DEF, MON_DATA_SPATK, MON_DATA_SPDEF, MON_DATA_SPEED},
    {MON_DATA_HP_IV, MON_DATA_ATK_IV, MON_DATA_DEF_IV, MON_DATA_SPATK_IV, MON_DATA_SPDEF_IV, MON_DATA_SPEED_IV},
    {MON_DATA_HP_EV, MON_DATA_ATK_EV, MON_DATA_DEF_EV, MON_DATA_SPATK_EV, MON_DATA_SPDEF_EV, MON_DATA_SPEED_EV},
};

// One page for the stats, the IVs and the EVs (START changes which): a chart of the six at the left, their numbers
// in a column beside it (the nature's raised and lowered ones colored), the Tera type; under them the experience.
static void DrawStats(void)
{
    static const u8 *const sViews[VIEW_COUNT] = {gKSummaryText_ViewStats, gKSummaryText_ViewIVs, gKSummaryText_ViewEVs};
    static const u8 *const sNames[NUM_STATS] = {gKSummaryText_HP, gKSummaryText_Attack, gKSummaryText_Defense, gKSummaryText_SpAtk, gKSummaryText_SpDef, gKSummaryText_Speed};
    // The chart's corners clockwise from the top: HP, Attack, Defense, Speed, Sp. Def, Sp. Atk
    static const u8 sCornerStats[NUM_STATS] = {0, 1, 2, 5, 4, 3};
    static const s8 sCorners[NUM_STATS][2] = {{0, -33}, {28, -16}, {28, 16}, {0, 33}, {-28, 16}, {-28, -16}};
    const struct NatureInfo *nature = &gNaturesInfo[GetNature(&sS->mon)];
    s16 points[NUM_STATS][2];
    u32 values[NUM_STATS], most = 1, i;
    s32 cx = 41, cy = 53, x = 10;
    u8 *text;

    Card(WIN_LEFT, 4, 2, 142, 88, 13);
    for (i = 0; i < VIEW_COUNT; i++)
    {
        Print(WIN_LEFT, x, 1, i == sS->view ? C_WHITE : C_LABEL, sViews[i]);
        if (i == sS->view)
            Rect(WIN_LEFT, C_WHITE, x, 13, GetStringWidth(FONT_SMALL, sViews[i], 0), 1);
        x += GetStringWidth(FONT_SMALL, sViews[i], 0) + 8;
    }
    Print(WIN_LEFT, 107 - GetStringWidth(FONT_SMALL, gKSummaryText_Tera, 0), 1, C_LABEL, gKSummaryText_Tera);
    SetTypeSprite(TYPE_SPRITES - 1, GetMonData(&sS->mon, MON_DATA_TERA_TYPE), 110, TOP);

    for (i = 0; i < NUM_STATS; i++)
    {
        values[i] = GetMonData(&sS->mon, sStatData[sS->view][i]);
        if (values[i] > most)
            most = values[i];
    }
    if (sS->view == VIEW_IVS)
        most = MAX_PER_STAT_IVS;
    else if (sS->view == VIEW_EVS)
        most = MAX_PER_STAT_EVS;
    // The chart: the outline, the ring at half, the spokes; then the area of the values
    for (i = 0; i < NUM_STATS; i++)
    {
        u32 next = (i + 1) % NUM_STATS;

        Line(WIN_LEFT, C_GREY, cx + sCorners[i][0], cy + sCorners[i][1], cx + sCorners[next][0], cy + sCorners[next][1]);
        Line(WIN_LEFT, C_HEAD, cx + sCorners[i][0] / 2, cy + sCorners[i][1] / 2, cx + sCorners[next][0] / 2, cy + sCorners[next][1] / 2);
        Line(WIN_LEFT, C_HEAD, cx, cy, cx + sCorners[i][0], cy + sCorners[i][1]);
    }
    for (i = 0; i < NUM_STATS; i++)
    {
        s32 part = max(20, min(256, values[sCornerStats[i]] * 256 / most));

        points[i][0] = cx + sCorners[i][0] * part / 256;
        points[i][1] = cy + sCorners[i][1] * part / 256;
    }
    FillHexagon(WIN_LEFT, C_HEAD, points);
    for (i = 0; i < NUM_STATS; i++)
        Line(WIN_LEFT, C_ACCENT, points[i][0], points[i][1], points[(i + 1) % NUM_STATS][0], points[(i + 1) % NUM_STATS][1]);
    for (i = 0; i < NUM_STATS; i++)
        Rect(WIN_LEFT, C_WHITE, points[i][0] - 1, points[i][1] - 1, 3, 3);
    // The numbers
    for (i = 0; i < NUM_STATS; i++)
    {
        s32 y = 15 + i * 12;
        u32 color = C_LABEL, valueColor = C_WHITE;

        if (nature->statUp != nature->statDown && i != 0)
        {
            if (sStatIds[i] == nature->statUp)
                color = C_RED;
            else if (sStatIds[i] == nature->statDown)
                color = C_BLUE;
        }
        if (sS->view == VIEW_IVS && values[i] == MAX_PER_STAT_IVS)
            valueColor = C_YELLOW;
        PrintFit(WIN_LEFT, 78, y, color, sNames[i], 44);
        if (i == 0 && sS->view == VIEW_STATS)
        {
            text = ConvertIntToDecimalStringN(gStringVar4, GetMonData(&sS->mon, MON_DATA_HP), STR_CONV_MODE_LEFT_ALIGN, 4);
            *text++ = CHAR_SLASH;
            ConvertIntToDecimalStringN(text, values[0], STR_CONV_MODE_LEFT_ALIGN, 4);
            PrintRight(WIN_LEFT, 142, y, valueColor, gStringVar4);
        }
        else
        {
            PrintRight(WIN_LEFT, 142, y, valueColor, Number(values[i]));
        }
    }
    DrawExp(93);
}

static u32 ShownMoves(void)
{
    return sS->mode == SUMMARY_MODE_SELECT_MOVE ? MAX_MON_MOVES + 1 : MAX_MON_MOVES;
}

// A move's plate, in a window with a palette of its own: its type's color, brighter under the cursor.
static void DrawMove(u32 slot)
{
    u8 windowId = WIN_MOVES + slot;
    u32 move = sS->moves[slot], index = BG_PLTT_ID(PAL_MOVES + slot), pp, maxPp;
    const u8 *type = TypeColor(move != MOVE_NONE ? GetMoveType(move) : TYPE_NONE);
    bool32 on = (sS->inside || sS->mode == SUMMARY_MODE_SELECT_MOVE) && slot == sS->cursor, marked = sS->inside && sS->swapFrom == (s32)slot;
    u8 *text;

    if (move == MOVE_NONE)
        type = sGround;
    LoadPalette(sCardPal, index, PLTT_SIZE_4BPP);
    SetColor(index + C_HEAD, Mixed(sGround, type, on ? 150 : 60));
    SetColor(index + C_ACCENT, marked ? RGB(31, 26, 0) : on ? RGB(29, 31, 31) : Mixed(type, sDark, 110));
    SetColor(index + C_LABEL, Mixed(type, sWhite, 154));
    FillWindowPixelBuffer(windowId, PIXEL_FILL(0));
    Card(windowId, 4, 1, 142, 14, 14);
    if (move != MOVE_NONE)
    {
        PrintFit(windowId, 43, 1, C_WHITE, GetMoveName(move), 68);
        if (slot < MAX_MON_MOVES)
        {
            pp = GetMonData(&sS->mon, MON_DATA_PP1 + slot);
            maxPp = CalculatePPWithBonus(move, GetMonData(&sS->mon, MON_DATA_PP_BONUSES), slot);
        }
        else
        {
            pp = maxPp = GetMovePP(move);
        }
        text = ConvertIntToDecimalStringN(gStringVar4, pp, STR_CONV_MODE_LEFT_ALIGN, 3);
        *text++ = CHAR_SLASH;
        ConvertIntToDecimalStringN(text, maxPp, STR_CONV_MODE_LEFT_ALIGN, 3);
        PrintRight(windowId, 142, 1, C_WHITE, gStringVar4);
        SetTypeSprite(2 + slot, GetMoveType(move), 7, TOP + slot * 16);
    }
    else
    {
        Print(windowId, 43, 1, C_GREY, gText_ThreeDashes);
        gSprites[sS->typeIds[2 + slot]].invisible = TRUE;
    }
    PutWindowTilemap(windowId);
    CopyWindowToVram(windowId, COPYWIN_GFX);
}

static void DrawMoveDetail(void)
{
    static const u8 sDashes[] = _("---");
    u32 count = ShownMoves(), move = sS->moves[sS->cursor], category;
    s32 y = count * 16 + 1, height = 128 - y - 1;
    struct Sprite *sprite = &gSprites[sS->categoryId];

    Rect(WIN_LEFT, C_NONE, 0, y - 1, 152, 128 - y + 1);
    Card(WIN_LEFT, 4, y, 142, height, 15);
    sprite->invisible = TRUE;
    if (move == MOVE_NONE)
        return;
    category = GetMoveCategory(move);
    if (category >= DAMAGE_CATEGORY_PHYSICAL && category <= DAMAGE_CATEGORY_STATUS)
    {
        sprite->oam.tileNum = sS->categoryTile + (category - DAMAGE_CATEGORY_PHYSICAL) * 8;
        sprite->x = 6 + 16;
        sprite->y = TOP + y + 8;
        sprite->invisible = FALSE;
    }
    Print(WIN_LEFT, 42, y + 1, C_LABEL, gKSummaryText_Power);
    Print(WIN_LEFT, 70, y + 1, C_WHITE, GetMovePower(move) > 1 ? Number(GetMovePower(move)) : sDashes);
    Print(WIN_LEFT, 94, y + 1, C_LABEL, gKSummaryText_Accuracy);
    PrintRight(WIN_LEFT, 141, y + 1, C_WHITE, GetMoveAccuracy(move) != 0 ? Number(GetMoveAccuracy(move)) : sDashes);
    Print(WIN_LEFT, 9, y + 15, C_WHITE, GetMoveDescription(move));
}

static void DrawMoves(void)
{
    u32 i, count = ShownMoves();

    for (i = 0; i < count; i++)
        DrawMove(i);
    DrawMoveDetail();
}

static void DrawPage(void)
{
    u32 i;

    HidePageSprites();
    FillWindowPixelBuffer(WIN_LEFT, PIXEL_FILL(0));
    PutWindowTilemap(WIN_LEFT);
    switch (sS->page)
    {
    case PAGE_INFO:
        DrawInfo();
        break;
    case PAGE_STATS:
        DrawStats();
        break;
    case PAGE_MOVES:
        DrawMoves();
        break;
    }
    CopyWindowToVram(WIN_LEFT, COPYWIN_GFX);
    ScheduleBgCopyTilemapToVram(0);
    for (i = 0; i < PAGE_COUNT; i++)
    {
        bool32 on = i == sS->page;

        SetColor(BG_PLTT_ID(PAL_HEAD) + 3 + 2 * i, on ? Mixed(sDark, TypeColor(sS->types[0]), 192) : RGB(2, 2, 4));
        SetColor(BG_PLTT_ID(PAL_HEAD) + 4 + 2 * i, on ? RGB(29, 31, 31) : RGB(5, 7, 10));
    }
    DrawHead();
    sS->pageStale = FALSE;
    sS->footStale = TRUE;
}

static void DrawMon(void)
{
    LoadMon();
    SetTypeColors();
    LoadPic();
    DrawSide();
    sS->monStale = FALSE;
    sS->pageStale = TRUE;
}

// --- what the pad does ----------------------------------------------------------------------------------------------

static void SwapMoves(u32 a, u32 b)
{
    u32 moveA = sS->moves[a], moveB = sS->moves[b];
    u32 ppA = GetMonData(&sS->mon, MON_DATA_PP1 + a), ppB = GetMonData(&sS->mon, MON_DATA_PP1 + b);
    u32 bonuses = GetMonData(&sS->mon, MON_DATA_PP_BONUSES);
    u32 bonusA = (bonuses >> (a * 2)) & 3, bonusB = (bonuses >> (b * 2)) & 3;
    u8 newBonuses = (bonuses & ~(3 << (a * 2)) & ~(3 << (b * 2))) | bonusB << (a * 2) | bonusA << (b * 2);

    if (sS->isBox)
    {
        struct BoxPokemon *mon = &((struct BoxPokemon *)sS->mons)[sS->index];

        SetBoxMonData(mon, MON_DATA_MOVE1 + a, &moveB);
        SetBoxMonData(mon, MON_DATA_MOVE1 + b, &moveA);
        SetBoxMonData(mon, MON_DATA_PP1 + a, &ppB);
        SetBoxMonData(mon, MON_DATA_PP1 + b, &ppA);
        SetBoxMonData(mon, MON_DATA_PP_BONUSES, &newBonuses);
    }
    else
    {
        struct Pokemon *mon = &((struct Pokemon *)sS->mons)[sS->index];

        SetMonData(mon, MON_DATA_MOVE1 + a, &moveB);
        SetMonData(mon, MON_DATA_MOVE1 + b, &moveA);
        SetMonData(mon, MON_DATA_PP1 + a, &ppB);
        SetMonData(mon, MON_DATA_PP1 + b, &ppA);
        SetMonData(mon, MON_DATA_PP_BONUSES, &newBonuses);
    }
    LoadMon();
}

static void ChangeMon(s32 step)
{
    s32 target = sS->index, i;

    if (sS->lockMon || sS->max == 0)
        return;
    for (i = 0; i <= sS->max; i++)
    {
        target += step;
        if (target < 0)
            target = sS->max;
        else if (target > sS->max)
            target = 0;
        if (HasMon(target))
            break;
    }
    if (target == sS->index)
        return;
    PlaySE(SE_SELECT);
    sS->index = target;
    sS->monStale = TRUE;
}

static void ChangePage(s32 step)
{
    s32 target = sS->page + step;

    if (sS->isEgg || target < sS->minPage || target > sS->maxPage)
        return;
    PlaySE(SE_SELECT);
    sS->page = target;
    sS->pageStale = TRUE;
}

static void MoveCursor(s32 step)
{
    s32 count = (sS->mode == SUMMARY_MODE_SELECT_MOVE) ? MAX_MON_MOVES + 1 : sS->moveCount, old = sS->cursor;

    if (count < 2)
        return;
    sS->cursor = (sS->cursor + count + step) % count;
    PlaySE(SE_SELECT);
    if (sS->cantForget)
    {
        sS->cantForget = FALSE;
        sS->footStale = TRUE;
    }
    DrawMove(old);
    DrawMove(sS->cursor);
    DrawMoveDetail();
    CopyWindowToVram(WIN_LEFT, COPYWIN_GFX);
}

static void Close(u8 taskId)
{
    sS->closing = TRUE;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    (void)taskId;
}

static void HandleInput(u8 taskId)
{
    if (sS->mode == SUMMARY_MODE_SELECT_MOVE)
    {
        if (JOY_NEW(DPAD_UP))
        {
            MoveCursor(-1);
        }
        else if (JOY_NEW(DPAD_DOWN))
        {
            MoveCursor(1);
        }
        else if (JOY_NEW(A_BUTTON))
        {
            if (sS->cursor < MAX_MON_MOVES && CannotForgetMove(sS->moves[sS->cursor]))
            {
                PlaySE(SE_FAILURE);
                sS->cantForget = TRUE;
                sS->footStale = TRUE;
            }
            else
            {
                PlaySE(SE_SELECT);
                SummaryScreen_SetMoveSlotToReplace(sS->cursor);
                gSpecialVar_0x8005 = sS->cursor;
                gSpecialVar_Result = sS->cursor < MAX_MON_MOVES;
                Close(taskId);
            }
        }
        else if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_SELECT);
            SummaryScreen_SetMoveSlotToReplace(MAX_MON_MOVES);
            gSpecialVar_0x8005 = MAX_MON_MOVES;
            gSpecialVar_Result = FALSE;
            Close(taskId);
        }
        return;
    }
    if (sS->inside)
    {
        if (JOY_NEW(DPAD_UP))
        {
            MoveCursor(-1);
        }
        else if (JOY_NEW(DPAD_DOWN))
        {
            MoveCursor(1);
        }
        else if (JOY_NEW(A_BUTTON))
        {
            PlaySE(SE_SELECT);
            if (sS->swapFrom < 0)
            {
                sS->swapFrom = sS->cursor;
            }
            else
            {
                if (sS->swapFrom != sS->cursor)
                    SwapMoves(sS->swapFrom, sS->cursor);
                sS->swapFrom = -1;
            }
            sS->pageStale = TRUE;
        }
        else if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_SELECT);
            if (sS->swapFrom >= 0)
            {
                sS->swapFrom = -1;
            }
            else
            {
                sS->inside = FALSE;
            }
            sS->pageStale = TRUE;
        }
        return;
    }
    if (JOY_NEW(DPAD_UP))
    {
        ChangeMon(-1);
    }
    else if (JOY_NEW(DPAD_DOWN))
    {
        ChangeMon(1);
    }
    else if (JOY_NEW(DPAD_LEFT) || GetLRKeysPressed() == MENU_L_PRESSED)
    {
        ChangePage(-1);
    }
    else if (JOY_NEW(DPAD_RIGHT) || GetLRKeysPressed() == MENU_R_PRESSED)
    {
        ChangePage(1);
    }
    else if (JOY_NEW(A_BUTTON))
    {
        if ((sS->page == PAGE_STATS || sS->page == PAGE_MOVES) && !sS->lockMoves && !sS->isEgg && sS->moveCount != 0)
        {
            PlaySE(SE_SELECT);
            sS->page = PAGE_MOVES;
            sS->inside = TRUE;
            sS->swapFrom = -1;
            if (sS->cursor >= sS->moveCount)
                sS->cursor = 0;
            sS->pageStale = TRUE;
        }
    }
    else if (JOY_NEW(START_BUTTON))
    {
        if (sS->page == PAGE_STATS)
        {
            PlaySE(SE_SELECT);
            sS->view = (sS->view + 1) % VIEW_COUNT;
            sS->pageStale = TRUE;
        }
    }
    else if (JOY_NEW(SELECT_BUTTON))
    {
        if (CanOpenDex())
        {
            PlaySE(SE_SELECT);
            sS->toDex = TRUE;
            Close(taskId);
        }
    }
    else if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        Close(taskId);
    }
}

static void Task_KSummary(u8 taskId)
{
    if (sS->closing)
    {
        if (!gPaletteFade.active)
        {
            MainCallback callback = sS->callback;
            enum Species toDex = sS->toDex ? sS->species : SPECIES_NONE;

            sBack.callback = callback;
            sBack.mons = sS->mons;
            sBack.mode = sS->mode;
            sBack.index = sS->index;
            sBack.max = sS->max;
            sBack.isBox = sS->isBox;
            if (callback == gInitialSummaryScreenCallback && toDex == SPECIES_NONE)
                gInitialSummaryScreenCallback = NULL;
            gLastViewedMonIndex = sS->index;
            ResetSpriteData();
            FreeAllSpritePalettes();
            StopCryAndClearCrySongs();
            m4aMPlayVolumeControl(&gMPlayInfo_BGM, TRACKS_ALL, 0x100);
            SetGpuReg(REG_OFFSET_BLDCNT, 0);
            FreeAllWindowBuffers();
            Free(sS->fieldMap);
            FREE_AND_SET_NULL(sS);
            DestroyTask(taskId);
            if (toDex != SPECIES_NONE)
                Pokedex_OpenAt(toDex, CB2_BackFromDex);
            else
                SetMainCallback2(callback);
        }
        return;
    }
    if (gPaletteFade.active || MenuHelpers_ShouldWaitForLinkRecv())
        return;
    // One thing to draw anew a frame; the pad is read when nothing waits
    if (sS->monStale)
    {
        DrawMon();
    }
    else if (sS->pageStale)
    {
        if (sS->cursor >= ShownMoves() || (sS->mode != SUMMARY_MODE_SELECT_MOVE && sS->moveCount != 0 && sS->cursor >= sS->moveCount))
            sS->cursor = 0;
        DrawPage();
    }
    else if (sS->footStale)
    {
        DrawFoot();
    }
    else
    {
        HandleInput(taskId);
    }
    RunAnim();
}

static void CB2_KSummary(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB_KSummary(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static u8 MakeSprite(const struct SpriteTemplate *template, u32 subpriority)
{
    u8 spriteId = CreateSprite(template, 0, -64, subpriority);

    gSprites[spriteId].invisible = TRUE;
    return spriteId;
}

static void CB2_KSummaryInit(void)
{
    struct SpriteSheet sheet;
    struct SpritePalette palette;
    u32 i;

    SetVBlankHBlankCallbacksToNull();
    ResetVramOamAndBgCntRegs();
    ClearScheduledBgCopiesToVram();
    ScanlineEffect_Stop();
    ResetPaletteFade();
    gPaletteFade.bufferTransferDisabled = TRUE;
    ResetSpriteData();
    FreeAllSpritePalettes();

    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    sS->fieldMap = Alloc(BG_SCREEN_SIZE);
    CpuCopy16(sFieldMap, sS->fieldMap, sizeof(sFieldMap));
    for (i = TOP / 8 * 32; i < 18 * 32; i++)
    {
        if (i % 32 >= PRINT_LEFT && i % 32 < 30)
            sS->fieldMap[i] = PRINT_TILES + (i / 32 - TOP / 8) * 30 + i % 32;
    }
    SetBgTilemapBuffer(1, sS->fieldMap);
    LoadBgTiles(1, sFieldTiles, sizeof(sFieldTiles), 0);
    ScheduleBgCopyTilemapToVram(1);
    ResetAllBgsCoordinates();
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    for (i = WIN_LEFT; i <= WIN_FOOT; i++)
        FillWindowPixelBuffer(i, PIXEL_FILL(0));
    PutWindowTilemap(WIN_LEFT);
    PutWindowTilemap(WIN_SIDE);
    PutWindowTilemap(WIN_BOTTOM);
    PutWindowTilemap(WIN_HEAD);
    PutWindowTilemap(WIN_FOOT);
    ScheduleBgCopyTilemapToVram(0);
    ScheduleBgCopyTilemapToVram(3);
    LoadPalette(sCardPal, BG_PLTT_ID(PAL_CARD), PLTT_SIZE_4BPP);
    LoadPalette(sHeadPal, BG_PLTT_ID(PAL_HEAD), PLTT_SIZE_4BPP);
    LoadPalette(sFootPal, BG_PLTT_ID(PAL_FOOT), PLTT_SIZE_4BPP);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT2_BG1);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(8, 5));
    ShowBg(0);
    ShowBg(1);
    ShowBg(3);

    // Sprites: tiles that are written over as the Pokemon changes
    palette.data = sBlankPal;
    palette.tag = TAG_PIC;
    LoadSpritePalette(&palette);
    palette.tag = TAG_MARKS;
    sS->uiPalette = LoadSpritePalette(&palette);
    palette.data = sTypeChipsPal;
    palette.tag = TAG_TYPES;
    LoadSpritePalette(&palette);
    palette.data = sCategoryPal;
    palette.tag = TAG_CATEGORY;
    LoadSpritePalette(&palette);
    sheet.data = sTypeIconsGfx;         // only to have the tiles
    sheet.size = 2 * PIC_TILES * TILE_SIZE_4BPP;
    sheet.tag = TAG_PIC;
    sS->picTile = LoadSpriteSheet(&sheet);
    sS->frameTile = sS->picTile + PIC_TILES;
    sheet.size = PIC_TILES * TILE_SIZE_4BPP;
    sheet.tag = TAG_OUTLINE;
    sS->outlineTile = LoadSpriteSheet(&sheet);
    sheet.size = TYPE_SPRITES * 8 * TILE_SIZE_4BPP;
    sheet.tag = TAG_TYPES;
    sS->typesTile = LoadSpriteSheet(&sheet);
    sheet.data = sShadowGfx;
    sheet.size = 32 * TILE_SIZE_4BPP;
    sheet.tag = TAG_MARKS;
    LoadSpriteSheet(&sheet);
    sheet.data = sCategoryGfx;
    sheet.size = sizeof(sCategoryGfx);
    sheet.tag = TAG_CATEGORY;
    sS->categoryTile = LoadSpriteSheet(&sheet);
    sheet.data = sTypeChipsGfx;
    sheet.size = 16 * TILE_SIZE_4BPP;
    sheet.tag = TAG_ITEM;
    sS->itemTile = LoadSpriteSheet(&sheet);
    palette.data = sBlankPal;
    palette.tag = TAG_ITEM;
    sS->itemPalette = LoadSpritePalette(&palette);

    sS->shadowId = MakeSprite(&sShadowTemplate, 40);
    for (i = 0; i < 4; i++)
        sS->outlineIds[i] = MakeSprite(&sOutlineTemplate, 2);
    sS->picId = MakeSprite(&sPicTemplate, 1);
    for (i = 0; i < TYPE_SPRITES; i++)
    {
        sS->typeIds[i] = MakeSprite(&sTypeTemplate, 0);
        gSprites[sS->typeIds[i]].oam.tileNum = sS->typesTile + i * 8;
    }
    sS->categoryId = MakeSprite(&sCategoryTemplate, 0);
    sS->itemId = MakeSprite(&sItemTemplate, 0);

    DrawMon();
    if (sS->mode == SUMMARY_MODE_SELECT_MOVE)
        sS->page = PAGE_MOVES;
    DrawPage();
    DrawFoot();
    CreateTask(Task_KSummary, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    gPaletteFade.bufferTransferDisabled = FALSE;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_KSummary);
    SetMainCallback2(CB2_KSummary);
}

void KSummary_Open(u8 mode, void *mons, u8 monIndex, u8 maxMonIndex, MainCallback callback, u16 newMove)
{
    sS = AllocZeroed(sizeof(*sS));
    sS->mode = mode;
    sS->callback = callback;
    if (gInitialSummaryScreenCallback == NULL)
        gInitialSummaryScreenCallback = callback;
    if (monIndex == PC_MON_CHOSEN)
    {
        sS->mons = GetBoxedMonPtr(gSpecialVar_MonBoxId, 0);
        sS->index = gSpecialVar_MonBoxPos;
        sS->max = IN_BOX_COUNT - 1;
        sS->isBox = TRUE;
    }
    else
    {
        sS->mons = mons;
        sS->index = monIndex;
        sS->max = maxMonIndex;
        sS->isBox = mode == SUMMARY_MODE_BOX;
    }
    sS->minPage = PAGE_INFO;
    sS->maxPage = PAGE_COUNT - 1;
    sS->swapFrom = -1;
    sS->newMove = newMove;
    switch (mode)
    {
    case SUMMARY_MODE_LOCK_MOVES:
    case SUMMARY_MODE_BXPY:
        sS->lockMoves = TRUE;
        break;
    case SUMMARY_MODE_SELECT_MOVE:
        sS->minPage = sS->maxPage = PAGE_MOVES;
        sS->page = PAGE_MOVES;
        sS->lockMon = TRUE;
        sS->lockMoves = TRUE;
        break;
    case SUMMARY_MODE_RELEARNER_BATTLE:
    case SUMMARY_MODE_RELEARNER_CONTEST:
        sS->page = PAGE_MOVES;
        break;
    }
    SummaryScreen_SetAnimDelayTaskId(TASK_NONE);
    SetMainCallback2(CB2_KSummaryInit);
}

static void CB2_BackFromDex(void)
{
    KSummary_Open(sBack.mode, sBack.mons, sBack.index, sBack.max, sBack.callback, MOVE_NONE);
    sS->isBox = sBack.isBox;
}
