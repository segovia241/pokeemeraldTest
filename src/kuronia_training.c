#include "global.h"
#include "bg.h"
#include "gpu_regs.h"
#include "malloc.h"
#include "main.h"
#include "menu.h"
#include "menu_helpers.h"
#include "trig.h"
#include "party_menu.h"
#include "battle_main.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "pokemon_summary_screen.h"
#include "random.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "trainer_pokemon_sprites.h"
#include "window.h"
#include "kuronia_dex.h"
#include "kuronia_gfx.h"
#include "kuronia_lang.h"
#include "kuronia_training.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "data/kuronia_training.h"

// Layers: 3 the ground's picture; the sprites (the Pokémon, the bag, the party's icons); 2 a window over the whole screen (names, the
// meter's shapes and letters, the bars), over the sprites so that a wide Pokémon does not hide the meter's letters; then, only while the bags kept are shown, 1 the panel's teal and 0 a second window with the bags and its
// buttons. A bag in the panel takes the BG palette of its cell (3 to 14): its tiles are the window's, the palette theirs alone.

static const u8 sBg_Gfx[] = INCGFX_U8("graphics/kuronia/training/bg.png", ".4bpp");
static const u16 sBg_Pal[] = INCGFX_U16("graphics/kuronia/training/bg.pal", ".gbapal");
static const u16 sBg_Map[] = INCBIN_U16("graphics/kuronia/training/bg.bin");
static const u16 sShare_Map[] = INCBIN_U16("graphics/kuronia/training/share.bin");     // the ground of the screen that moves effort
static const u8 sBags_Gfx[] = INCGFX_U8("graphics/kuronia/training/bags.png", ".4bpp");      // a piece of 32x64 for each kind, side by side
static const u16 sBagPals[KBAG_COUNT][16] =
{
    INCGFX_U16("graphics/kuronia/training/bag_00.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_01.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_02.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_03.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_04.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_05.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_06.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_07.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_08.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_09.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_10.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_11.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_12.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_13.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_14.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_15.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_16.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_17.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_18.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_19.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_20.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_21.pal", ".gbapal"), INCGFX_U16("graphics/kuronia/training/bag_22.pal", ".gbapal"),
    INCGFX_U16("graphics/kuronia/training/bag_23.pal", ".gbapal"),
};

const u8 gKTrainText_Train[] = _("Train");
const u8 gKTrainText_Bags[] = _("Bags");
const u8 gKTrainText_Use[] = _("Use");
const u8 gKTrainText_Discard[] = _("Discard");
const u8 gKTrainText_EmptyBag[] = _("Empty bag");
const u8 gKTrainText_Bag[] = _("Bag");
const u8 gKTrainText_ResetBag[] = _("Reset Bag");
const u8 gKTrainText_SoothingBag[] = _("Soothing Bag");
const u8 gKTrainText_DescStat[] = _("{STR_VAR_1} +{STR_VAR_2}");
const u8 gKTrainText_DescReset[] = _("Effort to zero");
const u8 gKTrainText_DescSoothing[] = _("More friendship");
const u8 gKTrainText_TokenBag[] = _("Token Bag");
const u8 gKTrainText_Tokens[] = _("Tokens");
const u8 gKTrainText_DescTokens[] = _("Tokens +{STR_VAR_2}");
const u8 gKTrainText_TokensUp[] = _("Tokens +{STR_VAR_2}!");
const u8 gKTrainText_Share[] = _("Share");
const u8 gKTrainText_Accept[] = _("Accept");
const u8 gKTrainText_Free[] = _("Free");
const u8 gKTrainText_Cost[] = _("Costs");
const u8 gKTrainText_Short[] = _("{STR_VAR_2} tokens short");
const u8 gKTrainText_Place[] = _("Place the free ones");
const u8 gKTrainText_ShortHP[] = _("HP");
const u8 gKTrainText_ShortAtk[] = _("Atk");
const u8 gKTrainText_ShortDef[] = _("Def");
const u8 gKTrainText_ShortSpe[] = _("Spe");
const u8 gKTrainText_ShortSpD[] = _("SpD");
const u8 gKTrainText_ShortSpA[] = _("SpA");
const u8 gKTrainText_Hits[] = _("{STR_VAR_3} hits");
const u8 gKTrainText_Found[] = _("Found a bag!");
const u8 gKTrainText_NoRoom[] = _("No room for bags");
const u8 gKTrainText_NoEffect[] = _("It would do nothing");
const u8 gKTrainText_Up[] = _("{STR_VAR_1} +{STR_VAR_2}!");
const u8 gKTrainText_ResetDone[] = _("Effort reset!");
const u8 gKTrainText_Friendlier[] = _("It grew friendlier!");
const u8 gKTrainText_Full[] = _("Fully trained!");
extern const u8 gKSummaryText_HP[], gKSummaryText_Attack[], gKSummaryText_Defense[], gKSummaryText_SpAtk[], gKSummaryText_SpDef[], gKSummaryText_Speed[];
extern const u8 gKPageText_HowLevel[];

enum { WIN_MAIN, WIN_PANEL };
enum { PAL_TEXT, PAL_GROUND, PAL_CELLS = 3 };
// the window's palette (tools/kuronia/training_screen.py)
enum { C_NONE, C_WHITE, C_KEY, C_DARK, C_BASE, C_EFFORT, C_EDGE, C_HP, C_ATK, C_DEF, C_SPEED, C_SPECIAL, C_BAR, C_LINE, C_FILL, C_TEAL };
enum { S_MAIN, S_PANEL, S_MENU, S_SHARE, S_LEAVE };

#define TAG_BAG         0x5A00
#define TILE_BOX        4       // of the ground's tiles (tools/kuronia/training_screen.py): nine of a box, nine of a cell, nine of the chosen cell, a cross
#define TILE_CELL       13
#define TILE_CELL_ON    22
#define TILE_PLUS       31
#define CELL_W          24
#define CELL_H          56      // the bag, and under it a row for how many there are
#define CELLS           12      // shown at once: two rows of six
#define MAX_STOCK       99
#define GRID_X          8
#define GRID_Y          24
#define GRID_COLS       6
#define BOX_X           160     // the panel's text and, under it, its three buttons
#define BOX_W           72
#define HIT_FRAMES      10
#define EMPTY_HITS      10      // the empty bag may give one every so many hits
#define ICON_PAL_FIRST  0

struct KTrain
{
    MainCallback exit;
    u8 slot, count;
    u8 state, sel, menu;
    u8 picId, bagId;
    u8 iconIds[PARTY_SIZE];
    u8 hit;             // frames left of a hit
    u8 gone;            // frames left without a bag after one broke
    u8 swing;           // how far the bag swings, in degrees; it dies down
    u8 phase;
    u8 messageTime;
    u8 shareSel;            // the row of the screen that moves effort, in the meter's order
    u8 ev[NUM_STATS], old[NUM_STATS];       // there: as it would be left, and as it is
    u8 message[48];
    u16 map1[0x400], map3[0x400];
};

static EWRAM_DATA struct KTrain *sTrain = NULL;

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 2, .mapBaseIndex = 29, .priority = 0 },
    { .bg = 1, .charBaseIndex = 0, .mapBaseIndex = 28, .priority = 0 },
    { .bg = 2, .charBaseIndex = 1, .mapBaseIndex = 30, .priority = 1 },
    { .bg = 3, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 3 },
};

static const struct WindowTemplate sWindows[] =
{
    [WIN_MAIN] = { .bg = 2, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = PAL_TEXT, .baseBlock = 1 },
    [WIN_PANEL] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = PAL_TEXT, .baseBlock = 1 },
    DUMMY_WIN_TEMPLATE,
};

static const struct KuroniaKeyColors sKeyColors = {C_KEY, C_WHITE, C_NONE};

static const struct OamData sBagOam =
{
    .affineMode = ST_OAM_AFFINE_NORMAL, .shape = SPRITE_SHAPE(32x64), .size = SPRITE_SIZE(32x64), .priority = 2,
};

static const struct SpriteTemplate sBagTemplate =
{
    .tileTag = TAG_BAG, .paletteTag = TAG_BAG, .oam = &sBagOam, .anims = gDummySpriteAnimTable, .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};

#define STOCK gSaveBlock2Ptr->pokedex.kuroniaBagCount       // how many of each kind are kept; [kind - 1]
#define HUNG gSaveBlock2Ptr->pokedex.kuroniaBagHung
#define HITS gSaveBlock2Ptr->pokedex.kuroniaBagHits
#define TOKENS gSaveBlock2Ptr->pokedex.kuroniaTokens

// --- the bags ---------------------------------------------------------------------------------------------------------

static const u8 sStatAmount[] = {1, 4, 12};
static const u8 sStatHits[] = {10, 25, 50};
static const u8 *const sStatNames[NUM_STATS] =
{
    [STAT_HP] = gKSummaryText_HP, [STAT_ATK] = gKSummaryText_Attack, [STAT_DEF] = gKSummaryText_Defense,
    [STAT_SPEED] = gKSummaryText_Speed, [STAT_SPATK] = gKSummaryText_SpAtk, [STAT_SPDEF] = gKSummaryText_SpDef,
};

static const u8 sTokenAmount[] = {1, 3, 8};

static bool32 IsTokenBag(u32 kind)
{
    return kind >= KBAG_TOKEN_S && kind <= KBAG_TOKEN_L;
}

static bool32 IsStatBag(u32 kind)
{
    return kind >= KBAG_STAT_FIRST && kind <= KBAG_STAT_LAST;
}

static u32 HitsOf(u32 kind)
{
    if (IsStatBag(kind))
        return sStatHits[(kind - KBAG_STAT_FIRST) % 3];
    if (IsTokenBag(kind))
        return sStatHits[kind - KBAG_TOKEN_S];
    return kind == KBAG_RESET ? 100 : kind == KBAG_SOOTHING ? 250 : EMPTY_HITS;
}

static u32 Kind(u32 kind)
{
    return kind < KBAG_COUNT ? kind : KBAG_EMPTY;
}

// How many bags are kept in all.
static u32 NumBags(void)
{
    u32 i, n = 0;

    for (i = 1; i < KBAG_COUNT; i++)
        n += STOCK[i - 1];
    return n;
}

// The kinds there is at least one of, in their order; gives how many.
static u32 KindsKept(u8 *kinds)
{
    u32 i, n = 0;

    for (i = 1; i < KBAG_COUNT; i++)
    {
        if (STOCK[i - 1] != 0)
            kinds[n++] = i;
    }
    return n;
}

bool32 KuroniaTraining_GiveBag(u32 kind)
{
    if (Kind(kind) == KBAG_EMPTY || STOCK[kind - 1] >= MAX_STOCK)
        return FALSE;
    STOCK[kind - 1]++;
    return TRUE;
}

static void TakeBag(u32 kind)
{
    if (Kind(kind) != KBAG_EMPTY && STOCK[kind - 1] != 0)
        STOCK[kind - 1]--;
}

// "Saco Ataque M" / "Attack Bag M"; `word` leaves the word for bag out (the bar has little room)
static void BagName(u8 *dest, u32 kind, bool32 word)
{
    static const u8 sSizes[] = _("SML");
    u8 stat[24];

    if (IsTokenBag(kind))
    {
        // "Saco Fichas S" / "Token Bag S"; short, "Fichas S"
        dest = StringCopy(dest, word ? gKTrainText_TokenBag : gKTrainText_Tokens);
        *dest++ = CHAR_SPACE;
        *dest++ = sSizes[kind - KBAG_TOKEN_S];
        *dest = EOS;
        return;
    }
    if (!IsStatBag(kind))
    {
        StringCopy(dest, kind == KBAG_RESET ? gKTrainText_ResetBag : kind == KBAG_SOOTHING ? gKTrainText_SoothingBag : gKTrainText_EmptyBag);
        return;
    }
    StringCopy(stat, sStatNames[(kind - KBAG_STAT_FIRST) / 3]);
    if (word && gKuroniaLanguage == KLANG_SPANISH)
    {
        dest = StringCopy(dest, gKTrainText_Bag);
        *dest++ = CHAR_SPACE;
    }
    dest = StringCopy(dest, stat);
    if (word && gKuroniaLanguage != KLANG_SPANISH)
    {
        *dest++ = CHAR_SPACE;
        dest = StringCopy(dest, gKTrainText_Bag);
    }
    *dest++ = CHAR_SPACE;
    *dest++ = sSizes[(kind - KBAG_STAT_FIRST) % 3];
    *dest = EOS;
}

static struct Pokemon *Mon(void)
{
    return &gParties[B_TRAINER_PLAYER][sTrain->slot];
}

static u32 TotalEvs(struct Pokemon *mon)
{
    u32 i, total = 0;

    for (i = 0; i < NUM_STATS; i++)
        total += GetMonData(mon, MON_DATA_HP_EV + i);
    return total;
}

static bool32 WouldDoSomething(u32 kind)
{
    struct Pokemon *mon = Mon();

    if (IsStatBag(kind))
        return GetMonData(mon, MON_DATA_HP_EV + (kind - KBAG_STAT_FIRST) / 3) < MAX_PER_STAT_EVS && TotalEvs(mon) < MAX_TOTAL_EVS;
    if (kind == KBAG_RESET)
        return TotalEvs(mon) != 0;
    if (kind == KBAG_SOOTHING)
        return GetMonData(mon, MON_DATA_FRIENDSHIP) < MAX_FRIENDSHIP;
    if (IsTokenBag(kind))
        return TOKENS < KTRAIN_MAX_TOKENS;
    return TRUE;
}

static void Say(const u8 *text)
{
    StringCopy(gStringVar4, text);      // StringCopy is what translates
    StringExpandPlaceholders(sTrain->message, gStringVar4);
    sTrain->messageTime = 120;
}

// What a broken bag gives.
static void Break(u32 kind)
{
    struct Pokemon *mon = Mon();
    u32 i;

    if (IsStatBag(kind))
    {
        u32 stat = (kind - KBAG_STAT_FIRST) / 3, ev = GetMonData(mon, MON_DATA_HP_EV + stat), total = TotalEvs(mon);
        u32 add = sStatAmount[(kind - KBAG_STAT_FIRST) % 3];
        u8 value;

        add = min(add, MAX_PER_STAT_EVS - ev);
        add = min(add, MAX_TOTAL_EVS - total);
        value = ev + add;
        SetMonData(mon, MON_DATA_HP_EV + stat, &value);
        CalculateMonStats(mon);
        StringCopy(gStringVar1, sStatNames[stat]);
        ConvertIntToDecimalStringN(gStringVar2, add, STR_CONV_MODE_LEFT_ALIGN, 2);
        Say(total + add >= MAX_TOTAL_EVS ? gKTrainText_Full : gKTrainText_Up);
    }
    else if (kind == KBAG_RESET)
    {
        u8 zero = 0;

        for (i = 0; i < NUM_STATS; i++)
            SetMonData(mon, MON_DATA_HP_EV + i, &zero);
        CalculateMonStats(mon);
        Say(gKTrainText_ResetDone);
    }
    else if (IsTokenBag(kind))
    {
        u32 add = min(sTokenAmount[kind - KBAG_TOKEN_S], KTRAIN_MAX_TOKENS - TOKENS);

        TOKENS += add;
        ConvertIntToDecimalStringN(gStringVar2, add, STR_CONV_MODE_LEFT_ALIGN, 2);
        Say(gKTrainText_TokensUp);
    }
    else if (kind == KBAG_SOOTHING)
    {
        u8 friendship = min(GetMonData(mon, MON_DATA_FRIENDSHIP) + 20, MAX_FRIENDSHIP);

        SetMonData(mon, MON_DATA_FRIENDSHIP, &friendship);
        Say(gKTrainText_Friendlier);
    }
    else
    {
        // the empty bag: more often than not a bag to keep, the small ones the most
        // of a hundred found: 40 a small stat bag, 25 a medium one, 10 a large one, 5 the reset one, 10 the soothing one, 10 one of tokens
        // (of those, 70 small, 25 medium, 5 large)
        u32 roll = Random() % 100, found;

        if (Random() % 100 >= 60)
            return;
        if (roll < 75)
            found = KBAG_STAT_FIRST + (Random() % NUM_STATS) * 3 + (roll < 40 ? 0 : roll < 65 ? 1 : 2);
        else if (roll < 80)
            found = KBAG_RESET;
        else if (roll < 90)
            found = KBAG_SOOTHING;
        else
            found = (roll = Random() % 100) < 70 ? KBAG_TOKEN_S : roll < 95 ? KBAG_TOKEN_M : KBAG_TOKEN_L;
        if (!KuroniaTraining_GiveBag(found))
        {
            Say(gKTrainText_NoRoom);
            return;
        }
        PlaySE(SE_SUCCESS);
        Say(gKTrainText_Found);
        return;
    }
    PlaySE(SE_SUCCESS);
}

// --- drawing ----------------------------------------------------------------------------------------------------------

static s32 Print(u32 win, u32 font, s32 x, s32 y, u32 color, u32 shadow, const u8 *text)
{
    u8 colors[3] = {C_NONE, color, shadow};

    AddTextPrinterParameterized3(win, font, x, y, colors, TEXT_SKIP_DRAW, text);
    return x + GetStringWidth(font, text, 0);
}

static void PrintAt(u32 win, u32 font, s32 x, s32 y, s32 align, u32 color, const u8 *text)
{
    s32 width = GetStringWidth(font, text, 0);

    Print(win, font, align < 0 ? x - width : align == 0 ? x - width / 2 : x, y, color, C_DARK, text);
}

// A filled triangle, row by row.
static void Triangle(u32 color, const s16 (*p)[2])
{
    s32 y, top = min(p[0][1], min(p[1][1], p[2][1])), bottom = max(p[0][1], max(p[1][1], p[2][1])), i;

    for (y = top; y <= bottom; y++)
    {
        s32 left = 1000, right = -1000;

        for (i = 0; i < 3; i++)
        {
            s32 ax = p[i][0], ay = p[i][1], bx = p[(i + 1) % 3][0], by = p[(i + 1) % 3][1];

            if (y < min(ay, by) || y > max(ay, by))
                continue;
            if (ay == by)
            {
                left = min(left, min(ax, bx));
                right = max(right, max(ax, bx));
            }
            else
            {
                s32 x = ax + ((bx - ax) * (y - ay) * 2 + (by - ay)) / ((by - ay) * 2);

                if ((bx - ax) * (y - ay) * (by - ay) < 0)       // the division rounds toward zero: round the same way on both sides
                    x = ax - ((ax - bx) * (y - ay) * 2 + (by - ay)) / ((by - ay) * 2);
                left = min(left, x);
                right = max(right, x);
            }
        }
        if (right >= left)
            KuroniaFillRect(WIN_MAIN, color, left, y, right - left + 1, 1);
    }
}

static void Line(u32 color, s32 x0, s32 y0, s32 x1, s32 y1)
{
    s32 dx = abs(x1 - x0), dy = abs(y1 - y0), steps = max(dx, dy), i;

    for (i = 0; i <= steps; i++)
        KuroniaFillRect(WIN_MAIN, color, x0 + (x1 - x0) * i / max(steps, 1), y0 + (y1 - y0) * i / max(steps, 1), 1, 1);
}

// The meter's six corners, clockwise from the top (HP, Attack, Defense, Speed, Sp. Def, Sp. Atk), `reach` of 256 from its center.
static const u8 sCornerStats[6] = {STAT_HP, STAT_ATK, STAT_DEF, STAT_SPEED, STAT_SPDEF, STAT_SPATK};

static EWRAM_DATA s16 sHexX = 0, sHexY = 0, sHexR = 0;      // the meter being drawn: the training's, or the larger one where effort is moved

static void Corner(s16 *point, u32 corner, s32 reach)
{
    static const s16 sSin[6] = {0, 222, 222, 0, -222, -222}, sCos[6] = {256, 128, -128, -256, -128, 128};

    point[0] = sHexX + sHexR * reach * sSin[corner] / 65536;
    point[1] = sHexY - sHexR * reach * sCos[corner] / 65536;
}

static void Shape(u32 color, u32 edge, const s16 (*points)[2])
{
    s16 tri[3][2];
    u32 i;

    for (i = 0; i < 6; i++)
    {
        tri[0][0] = sHexX;
        tri[0][1] = sHexY;
        tri[1][0] = points[i][0];
        tri[1][1] = points[i][1];
        tri[2][0] = points[(i + 1) % 6][0];
        tri[2][1] = points[(i + 1) % 6][1];
        Triangle(color, tri);
    }
    for (i = 0; i < 6 && edge != C_NONE; i++)
        Line(edge, points[i][0], points[i][1], points[(i + 1) % 6][0], points[(i + 1) % 6][1]);
}

static void DrawBar(void)
{
    u8 text[16], *end;
    s32 right;

    KuroniaFillRect(WIN_MAIN, C_BAR, 0, 145, DISPLAY_WIDTH, 15);
    KuroniaFillRect(WIN_MAIN, C_LINE, 0, 144, DISPLAY_WIDTH, 1);
    right = KuroniaKeyRight(WIN_MAIN, KBAR_RIGHT, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_B, gKKeyText_Back);
    right = KuroniaKeyRight(WIN_MAIN, right, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_Start, gKTrainText_Bags);
    if (sTrain->messageTime != 0)
        Print(WIN_MAIN, FONT_SMALL, 6, 144 + KBAR_KEY_Y - 1, C_WHITE, C_NONE, sTrain->message);     // what just happened takes the place of the third key
    else
        KuroniaKeyRight(WIN_MAIN, right, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_Select, gKTrainText_Share);

    // under the bag, how far along it is
    KuroniaFillRect(WIN_MAIN, C_NONE, 4, 68, 48, 12);
    if (sTrain->gone == 0)
    {
        end = ConvertIntToDecimalStringN(text, HITS, STR_CONV_MODE_LEFT_ALIGN, 3);
        *end++ = CHAR_SLASH;
        ConvertIntToDecimalStringN(end, HitsOf(Kind(HUNG)), STR_CONV_MODE_LEFT_ALIGN, 3);
        PrintAt(WIN_MAIN, FONT_SMALL, KTRAIN_BAG_X, 68, 0, C_WHITE, text);
    }
    CopyWindowToVram(WIN_MAIN, COPYWIN_GFX);
}

static void DrawMain(void)
{
    static const struct { const u8 *name; u8 color; s8 align, x, y; } sLabels[6] =
    {
        {gKSummaryText_HP, C_HP, 0, 0, -45}, {gKSummaryText_Attack, C_ATK, 1, 24, -27}, {gKSummaryText_Defense, C_DEF, 1, 24, 15},
        {gKSummaryText_Speed, C_SPEED, 0, 0, 37}, {gKSummaryText_SpDef, C_SPECIAL, -1, -24, 15}, {gKSummaryText_SpAtk, C_SPECIAL, -1, -24, -27},
    };
    struct Pokemon *mon = Mon();
    enum Species species = GetMonData(mon, MON_DATA_SPECIES);
    const struct SpeciesInfo *info = &gSpeciesInfo[species];
    u8 text[32], *end;
    s16 base[6][2], effort[6][2];
    u32 i, total = TotalEvs(mon), fill;
    const u8 stats[NUM_STATS] = {[STAT_HP] = info->baseHP, [STAT_ATK] = info->baseAttack, [STAT_DEF] = info->baseDefense,
                                 [STAT_SPEED] = info->baseSpeed, [STAT_SPATK] = info->baseSpAttack, [STAT_SPDEF] = info->baseSpDefense};

    sHexX = KTRAIN_HEX_X;
    sHexY = KTRAIN_HEX_Y;
    sHexR = KTRAIN_HEX_R;
    FillWindowPixelBuffer(WIN_MAIN, PIXEL_FILL(C_NONE));
    GetMonNickname(mon, text);
    PrintAt(WIN_MAIN, FONT_SMALL, 120, 3, 0, C_WHITE, text);
    end = StringCopy(text, gKPageText_HowLevel);
    *end++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(end, GetMonData(mon, MON_DATA_LEVEL), STR_CONV_MODE_LEFT_ALIGN, 3);
    PrintAt(WIN_MAIN, FONT_SMALL, 198, 1, 0, C_WHITE, text);

    // the tokens, on the grey plate at the left
    end = StringCopy(text, gKTrainText_Tokens);
    *end++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(end, TOKENS, STR_CONV_MODE_LEFT_ALIGN, 3);
    PrintAt(WIN_MAIN, GetFontIdToFit(text, FONT_SMALL, 0, 44), 42, 1, 0, C_WHITE, text);

    // the meter: the base stats take from 18 to 68 hundredths of the way to a corner; the effort, up to 32 more
    for (i = 0; i < 6; i++)
    {
        u32 stat = sCornerStats[i], reach = 46 + 128 * min(stats[stat], 180) / 180;

        Corner(base[i], i, reach);
        Corner(effort[i], i, reach + 82 * GetMonData(mon, MON_DATA_HP_EV + stat) / MAX_PER_STAT_EVS);
    }
    if (total != 0)
        Shape(C_EFFORT, C_EDGE, effort);
    Shape(C_BASE, C_NONE, base);
    for (i = 0; i < 6; i++)
        PrintAt(WIN_MAIN, FONT_SMALL, KTRAIN_HEX_X + sLabels[i].x, KTRAIN_HEX_Y + sLabels[i].y, sLabels[i].align, sLabels[i].color, sLabels[i].name);

    // the effort bar fills from below
    fill = KTRAIN_BAR_H * min(total, MAX_TOTAL_EVS) / MAX_TOTAL_EVS;
    KuroniaFillRect(WIN_MAIN, C_TEAL, KTRAIN_BAR_X, KTRAIN_BAR_Y, KTRAIN_BAR_W, KTRAIN_BAR_H - fill);
    if (fill != 0)
        KuroniaFillRect(WIN_MAIN, C_FILL, KTRAIN_BAR_X, KTRAIN_BAR_Y + KTRAIN_BAR_H - fill, KTRAIN_BAR_W, fill);
    DrawBar();
}

static void Pill(s32 y, bool32 on, const u8 *text)
{
    u8 colors[3] = {C_NONE, C_DARK, C_NONE};

    KuroniaFillRect(WIN_PANEL, C_DARK, BOX_X, y, BOX_W + 4, 14);
    KuroniaFillRect(WIN_PANEL, C_DARK, BOX_X - 1, y + 2, BOX_W + 6, 10);
    KuroniaFillRect(WIN_PANEL, on ? C_HP : C_FILL, BOX_X + 1, y + 1, BOX_W + 2, 12);
    KuroniaFillRect(WIN_PANEL, on ? C_HP : C_FILL, BOX_X, y + 3, BOX_W + 4, 8);
    if (on)
        KuroniaFillRect(WIN_PANEL, C_EFFORT, BOX_X + 3, y + 2, BOX_W - 2, 2);
    AddTextPrinterParameterized3(WIN_PANEL, FONT_SMALL, BOX_X + 8, y, colors, TEXT_SKIP_DRAW, text);
}

static void Slice(u32 tile, u32 left, u32 top, u32 width, u32 height)
{
    u32 x, y;

    for (y = 0; y < height; y++)
    {
        for (x = 0; x < width; x++)
            sTrain->map1[(top + y) * 32 + left + x] = (tile + (y == 0 ? 0 : y == height - 1 ? 6 : 3) + (x == 0 ? 0 : x == width - 1 ? 2 : 1)) | (PAL_GROUND << 12);
    }
}

// "x12" in letters of three by five, for the row under a bag: the game's own do not fit in its eight rows.
static void Tiny(s32 right, s32 y, u32 number)
{
    static const u16 sDigits[11] = {075557, 026222, 071747, 071717, 055711, 074717, 074757, 071122, 075757, 075717, 000525};      // fifteen bits each, a row at a time; the last, the x
    u8 glyphs[3] = {10, number / 10, number % 10};
    s32 i, x, row, col;

    for (i = 2; i >= 0; i--)
    {
        if (i == 1 && number < 10)
            continue;
        right -= 4;
        x = right;
        for (row = 0; row < 5; row++)
        {
            for (col = 0; col < 3; col++)
            {
                if (sDigits[glyphs[i]] & (1 << (14 - row * 3 - col)))
                    KuroniaFillRect(WIN_PANEL, C_WHITE, x + col, y + row, 1, 1);
            }
        }
    }
}

// The bags kept, as the lower screen of the 3DS has them (previews/menu/entreno_sacos_panel_boceto.png, the first): a framed tray of
// twelve cells, a kind of bag in each with how many there are, the chosen one lit with marked corners; at the right what it does and
// the three things to do with it.
static void DrawPanel(void)
{
    static const u8 *const sActions[] = {gKTrainText_Use, gKTrainText_Discard, gKKeyText_Back};
    u8 text[40], kinds[KBAG_COUNT], *end;
    u32 i, n = KindsKept(kinds), kind, top;
    s32 x;

    if (sTrain->sel >= max(n, 1))
        sTrain->sel = max(n, 1) - 1;
    top = sTrain->sel / CELLS * CELLS;      // a page of twelve at a time
    FillWindowPixelBuffer(WIN_PANEL, PIXEL_FILL(C_NONE));
    PutWindowTilemap(WIN_PANEL);
    for (i = 0; i < 0x400; i++)
        sTrain->map1[i] = 0;
    Slice(TILE_BOX, GRID_X / 8 - 1, GRID_Y / 8 - 1, GRID_COLS * 3 + 2, 2 * 7 + 2);
    for (i = 0; i < CELLS; i++)
    {
        u32 col = i % GRID_COLS, row = i / GRID_COLS, tx = GRID_X / 8 + col * 3, ty = GRID_Y / 8 + row * 7;

        Slice(top + i == sTrain->sel && n != 0 ? TILE_CELL_ON : TILE_CELL, tx, ty, 3, 7);
        if (top + i >= n)
        {
            sTrain->map1[(ty + 3) * 32 + tx + 1] = TILE_PLUS | (PAL_GROUND << 12);
            continue;
        }
        kind = kinds[top + i];
        BlitBitmapRectToWindow(WIN_PANEL, sBags_Gfx, kind * 32 + 4, 0, 32 * KBAG_COUNT, 64, GRID_X + col * CELL_W, GRID_Y + row * CELL_H, CELL_W, 48);
        LoadPalette(sBagPals[kind], BG_PLTT_ID(PAL_CELLS + i), PLTT_SIZE_4BPP);
        SetBgTilemapPalette(0, tx, ty, 3, 6, PAL_CELLS + i);
        Tiny(GRID_X + col * CELL_W + 21, GRID_Y + row * CELL_H + 49, STOCK[kind - 1]);
    }
    // what the chosen one is: its name on a darker strip, what it gives, how many hits it takes
    Slice(TILE_BOX, BOX_X / 8, GRID_Y / 8, 9, 8);
    if (n != 0)
    {
        kind = kinds[sTrain->sel];
        KuroniaFillRect(WIN_PANEL, C_TEAL, BOX_X + 1, GRID_Y + 1, BOX_W - 2, 13);
        BagName(text, kind, TRUE);
        Print(WIN_PANEL, GetFontIdToFit(text, FONT_SMALL, 0, BOX_W - 8), BOX_X + 4, GRID_Y + 1, C_WHITE, C_NONE, text);
        if (IsStatBag(kind))
        {
            StringCopy(gStringVar1, sStatNames[(kind - KBAG_STAT_FIRST) / 3]);
            ConvertIntToDecimalStringN(gStringVar2, sStatAmount[(kind - KBAG_STAT_FIRST) % 3], STR_CONV_MODE_LEFT_ALIGN, 2);
        }
        if (IsTokenBag(kind))
            ConvertIntToDecimalStringN(gStringVar2, sTokenAmount[kind - KBAG_TOKEN_S], STR_CONV_MODE_LEFT_ALIGN, 2);
        ConvertIntToDecimalStringN(gStringVar3, HitsOf(kind), STR_CONV_MODE_LEFT_ALIGN, 3);
        StringCopy(gStringVar4, IsStatBag(kind) ? gKTrainText_DescStat : IsTokenBag(kind) ? gKTrainText_DescTokens : kind == KBAG_RESET ? gKTrainText_DescReset : gKTrainText_DescSoothing);
        StringExpandPlaceholders(text, gStringVar4);
        Print(WIN_PANEL, GetFontIdToFit(text, FONT_SMALL, 0, BOX_W - 8), BOX_X + 4, GRID_Y + 18, C_EFFORT, C_DARK, text);
        StringCopy(gStringVar4, gKTrainText_Hits);
        StringExpandPlaceholders(text, gStringVar4);
        Print(WIN_PANEL, FONT_SMALL, BOX_X + 4, GRID_Y + 32, C_WHITE, C_DARK, text);
        for (i = 0; i < ARRAY_COUNT(sActions); i++)
            Pill(90 + i * 17, sTrain->state == S_MENU && i == sTrain->menu, sActions[i]);
    }
    KuroniaFillRect(WIN_PANEL, C_BAR, 0, 145, DISPLAY_WIDTH, 15);
    KuroniaFillRect(WIN_PANEL, C_LINE, 0, 144, DISPLAY_WIDTH, 1);
    KuroniaKeyRight(WIN_PANEL, KBAR_RIGHT, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_B, gKKeyText_Back);
    x = Print(WIN_PANEL, FONT_SMALL, 6, 144 + KBAR_KEY_Y - 1, C_WHITE, C_NONE, gKTrainText_Bags) + 6;
    end = ConvertIntToDecimalStringN(text, NumBags(), STR_CONV_MODE_LEFT_ALIGN, 4);
    if (n > CELLS)      // more kinds than cells: which page of them this is
    {
        *end++ = CHAR_SPACE;
        *end++ = CHAR_SPACE;
        end = ConvertIntToDecimalStringN(end, top / CELLS + 1, STR_CONV_MODE_LEFT_ALIGN, 1);
        *end++ = CHAR_SLASH;
        ConvertIntToDecimalStringN(end, (n + CELLS - 1) / CELLS, STR_CONV_MODE_LEFT_ALIGN, 1);
    }
    Print(WIN_PANEL, FONT_SMALL, x, 144 + KBAR_KEY_Y - 1, C_WHITE, C_NONE, text);
    CopyWindowToVram(WIN_PANEL, COPYWIN_FULL);
    CopyBgTilemapBufferToVram(1);
}

// --- moving effort from one stat to another, for tokens -----------------------------------------------------------

#define SHARE_STEP      4       // a token moves four points: one of the stat at level 100
#define ROW_X           124
#define ROW_Y           24
#define ROW_STEP        17

static s32 ShareFree(void)
{
    s32 i, total = 0;

    for (i = 0; i < NUM_STATS; i++)
        total += sTrain->old[i] - sTrain->ev[i];
    return total;
}

// a token for every four points taken out of where they were, rounded up
static s32 ShareCost(void)
{
    s32 i, moved = 0;

    for (i = 0; i < NUM_STATS; i++)
        moved += max(sTrain->old[i] - sTrain->ev[i], 0);
    return (moved + SHARE_STEP - 1) / SHARE_STEP;
}

static u32 StatWith(u32 stat, const u8 *evs)
{
    static const u8 sData[NUM_STATS] = {[STAT_HP] = MON_DATA_MAX_HP, [STAT_ATK] = MON_DATA_ATK, [STAT_DEF] = MON_DATA_DEF,
                                        [STAT_SPEED] = MON_DATA_SPEED, [STAT_SPATK] = MON_DATA_SPATK, [STAT_SPDEF] = MON_DATA_SPDEF};
    struct Pokemon copy = *Mon();
    u32 i;

    for (i = 0; i < NUM_STATS; i++)
        SetMonData(&copy, MON_DATA_HP_EV + i, &evs[i]);
    CalculateMonStats(&copy);
    return GetMonData(&copy, sData[stat]);
}

static void DrawShare(void)
{
    static const struct { const u8 *name; u8 color; s8 align, x, y; } sLabels[6] =
    {
        {gKTrainText_ShortHP, C_HP, 0, 0, -47}, {gKTrainText_ShortAtk, C_ATK, 1, 26, -28}, {gKTrainText_ShortDef, C_DEF, 1, 26, 16},
        {gKTrainText_ShortSpe, C_SPEED, 0, 0, 39}, {gKTrainText_ShortSpD, C_SPECIAL, -1, -26, 16}, {gKTrainText_ShortSpA, C_SPECIAL, -1, -26, -28},
    };
    static const u8 sRowColors[6] = {C_HP, C_ATK, C_DEF, C_SPEED, C_SPECIAL, C_SPECIAL};
    static const u8 sArrow[] = _(" > ");
    struct Pokemon *mon = Mon();
    const struct SpeciesInfo *info = &gSpeciesInfo[GetMonData(mon, MON_DATA_SPECIES)];
    const u8 stats[NUM_STATS] = {[STAT_HP] = info->baseHP, [STAT_ATK] = info->baseAttack, [STAT_DEF] = info->baseDefense,
                                 [STAT_SPEED] = info->baseSpeed, [STAT_SPATK] = info->baseSpAttack, [STAT_SPDEF] = info->baseSpDefense};
    u8 text[40], *end;
    s16 base[6][2], effort[6][2], before[6][2];
    s32 i, free = ShareFree(), cost = ShareCost(), right, was, now;
    bool32 short_ = cost > TOKENS;
    u32 stat = sCornerStats[sTrain->shareSel];

    sHexX = KTRAIN_SHARE_HEX_X;
    sHexY = KTRAIN_SHARE_HEX_Y;
    sHexR = KTRAIN_SHARE_HEX_R;
    FillWindowPixelBuffer(WIN_MAIN, PIXEL_FILL(C_NONE));
    GetMonNickname(mon, text);
    PrintAt(WIN_MAIN, FONT_SMALL, 120, 3, 0, C_WHITE, text);
    end = StringCopy(text, gKPageText_HowLevel);
    *end++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(end, GetMonData(mon, MON_DATA_LEVEL), STR_CONV_MODE_LEFT_ALIGN, 3);
    PrintAt(WIN_MAIN, FONT_SMALL, 198, 1, 0, C_WHITE, text);
    end = StringCopy(text, gKTrainText_Tokens);
    *end++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(end, TOKENS, STR_CONV_MODE_LEFT_ALIGN, 3);
    PrintAt(WIN_MAIN, GetFontIdToFit(text, FONT_SMALL, 0, 44), 42, 1, 0, short_ ? C_DEF : C_WHITE, text);

    // the meter: as it would be left, and in a white line as it is
    for (i = 0; i < 6; i++)
    {
        u32 st = sCornerStats[i], reach = 46 + 128 * min(stats[st], 180) / 180;

        Corner(base[i], i, reach);
        Corner(effort[i], i, reach + 82 * sTrain->ev[st] / MAX_PER_STAT_EVS);
        Corner(before[i], i, reach + 82 * sTrain->old[st] / MAX_PER_STAT_EVS);
    }
    Shape(C_EFFORT, C_EDGE, effort);
    Shape(C_BASE, C_NONE, base);
    for (i = 0; i < 6; i++)
        Line(C_WHITE, before[i][0], before[i][1], before[(i + 1) % 6][0], before[(i + 1) % 6][1]);
    for (i = 0; i < 6; i++)
        PrintAt(WIN_MAIN, FONT_SMALL, sHexX + sLabels[i].x, sHexY + sLabels[i].y, sLabels[i].align, sLabels[i].color, sLabels[i].name);

    // a row for each stat: its name, its effort as a bar with a mark where it was, the number
    for (i = 0; i < 6; i++)
    {
        u32 st = sCornerStats[i];
        s32 y = ROW_Y + i * ROW_STEP, x0 = ROW_X + 52, x1 = 236 - 26, mark = x0 + (x1 - x0) * sTrain->old[st] / MAX_PER_STAT_EVS;

        KuroniaFillRect(WIN_MAIN, i == sTrain->shareSel ? C_EFFORT : C_TEAL, ROW_X, y, 113, ROW_STEP - 2);
        KuroniaFillRect(WIN_MAIN, C_BAR, ROW_X + 1, y + 1, 111, ROW_STEP - 4);
        Print(WIN_MAIN, GetFontIdToFit(sStatNames[st], FONT_SMALL, 0, 46), ROW_X + 4, y + 1, sRowColors[i], C_DARK, sStatNames[st]);
        KuroniaFillRect(WIN_MAIN, C_TEAL, x0, y + 5, x1 - x0 + 1, 5);
        if (sTrain->ev[st] != 0)
            KuroniaFillRect(WIN_MAIN, C_EFFORT, x0, y + 5, max((x1 - x0) * sTrain->ev[st] / MAX_PER_STAT_EVS, 1), 5);
        KuroniaFillRect(WIN_MAIN, C_WHITE, mark, y + 3, 1, 9);
        ConvertIntToDecimalStringN(text, sTrain->ev[st], STR_CONV_MODE_LEFT_ALIGN, 3);
        PrintAt(WIN_MAIN, FONT_SMALL, 233, y + 1, -1, C_WHITE, text);
    }
    // under them, what is left to place and what it costs
    KuroniaFillRect(WIN_MAIN, C_TEAL, ROW_X, 127, 113, 15);
    KuroniaFillRect(WIN_MAIN, C_BAR, ROW_X + 1, 128, 111, 13);
    end = StringCopy(text, gKTrainText_Free);
    *end++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(end, free, STR_CONV_MODE_LEFT_ALIGN, 3);
    Print(WIN_MAIN, FONT_SMALL, ROW_X + 4, 128, free ? C_EFFORT : C_KEY, C_NONE, text);
    end = StringCopy(text, gKTrainText_Cost);
    *end++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(end, cost, STR_CONV_MODE_LEFT_ALIGN, 3);
    PrintAt(WIN_MAIN, FONT_SMALL, 233, 128, -1, short_ ? C_DEF : C_WHITE, text);

    // at the left, what the chosen stat itself becomes
    was = StatWith(stat, sTrain->old);
    now = StatWith(stat, sTrain->ev);
    end = StringCopy(text, sStatNames[stat]);
    *end++ = CHAR_SPACE;
    end = ConvertIntToDecimalStringN(end, was, STR_CONV_MODE_LEFT_ALIGN, 3);
    if (now != was)
    {
        end = StringCopy(end, sArrow);
        ConvertIntToDecimalStringN(end, now, STR_CONV_MODE_LEFT_ALIGN, 3);
    }
    Print(WIN_MAIN, GetFontIdToFit(text, FONT_SMALL, 0, 112), 6, 128, C_WHITE, C_DARK, text);

    KuroniaFillRect(WIN_MAIN, C_BAR, 0, 145, DISPLAY_WIDTH, 15);
    KuroniaFillRect(WIN_MAIN, C_LINE, 0, 144, DISPLAY_WIDTH, 1);
    right = KuroniaKeyRight(WIN_MAIN, KBAR_RIGHT, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_B, gKKeyText_Back);
    if (short_)
    {
        ConvertIntToDecimalStringN(gStringVar2, cost - TOKENS, STR_CONV_MODE_LEFT_ALIGN, 3);
        StringCopy(gStringVar4, gKTrainText_Short);
        StringExpandPlaceholders(text, gStringVar4);
        Print(WIN_MAIN, FONT_SMALL, 6, 144 + KBAR_KEY_Y - 1, C_DEF, C_NONE, text);
    }
    else if (free != 0)
    {
        Print(WIN_MAIN, FONT_SMALL, 6, 144 + KBAR_KEY_Y - 1, C_WHITE, C_NONE, gKTrainText_Place);
    }
    else if (cost != 0)
    {
        KuroniaKeyRight(WIN_MAIN, right, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_A, gKTrainText_Accept);
    }
    CopyWindowToVram(WIN_MAIN, COPYWIN_GFX);
}

static void ShowSprites(bool32 show)
{
    u32 i;

    if (sTrain->picId < MAX_SPRITES)
        gSprites[sTrain->picId].invisible = !show;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (sTrain->iconIds[i] < MAX_SPRITES)
            gSprites[sTrain->iconIds[i]].invisible = !show;
    }
}

static void DrawMain(void);

static void OpenShare(bool32 open)
{
    u32 i;

    sTrain->state = open ? S_SHARE : S_MAIN;
    CpuCopy16(open ? sShare_Map : sBg_Map, sTrain->map3, sizeof(sBg_Map));
    CopyBgTilemapBufferToVram(3);
    ShowSprites(!open);
    if (open)
    {
        for (i = 0; i < NUM_STATS; i++)
            sTrain->old[i] = sTrain->ev[i] = GetMonData(Mon(), MON_DATA_HP_EV + i);
        sTrain->shareSel = 0;
        sTrain->messageTime = 0;
        DrawShare();
    }
    else
    {
        DrawMain();
    }
}

static void ShareKeys(void)
{
    u32 stat = sCornerStats[sTrain->shareSel];
    s32 step = JOY_REPEAT(L_BUTTON | R_BUTTON) ? 1 : SHARE_STEP, free = ShareFree(), i;

    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        OpenShare(FALSE);
    }
    else if (JOY_NEW(A_BUTTON))
    {
        s32 cost = ShareCost();

        if (free != 0 || cost == 0 || cost > TOKENS)
        {
            PlaySE(SE_FAILURE);
            return;
        }
        for (i = 0; i < NUM_STATS; i++)
            SetMonData(Mon(), MON_DATA_HP_EV + i, &sTrain->ev[i]);
        CalculateMonStats(Mon());
        TOKENS -= cost;
        PlaySE(SE_SUCCESS);
        OpenShare(FALSE);
    }
    else if (JOY_REPEAT(DPAD_UP | DPAD_DOWN))
    {
        PlaySE(SE_SELECT);
        sTrain->shareSel = (sTrain->shareSel + (JOY_REPEAT(DPAD_UP) ? 5 : 1)) % 6;
        DrawShare();
    }
    else if (JOY_REPEAT(DPAD_LEFT | L_BUTTON))
    {
        step = min(step, sTrain->ev[stat]);
        if (step != 0)
        {
            sTrain->ev[stat] -= step;
            PlaySE(SE_SELECT);
            DrawShare();
        }
    }
    else if (JOY_REPEAT(DPAD_RIGHT | R_BUTTON))
    {
        step = min(step, min(free, MAX_PER_STAT_EVS - sTrain->ev[stat]));
        if (step > 0)
        {
            sTrain->ev[stat] += step;
            PlaySE(SE_SELECT);
            DrawShare();
        }
    }
}

// --- the sprites ------------------------------------------------------------------------------------------------------

// The bag that hangs: its picture and its colors into the one sprite.
static void ShowBag(void)
{
    struct Sprite *sprite = &gSprites[sTrain->bagId];
    u32 kind = Kind(HUNG), tx, ty;

    if (sTrain->bagId >= MAX_SPRITES)
        return;
    for (ty = 0; ty < 8; ty++)
    {
        for (tx = 0; tx < 4; tx++)
            CpuCopy32(&sBags_Gfx[(ty * 4 * KBAG_COUNT + kind * 4 + tx) * TILE_SIZE_4BPP], (void *)(OBJ_VRAM0 + (sprite->sheetTileStart + ty * 4 + tx) * TILE_SIZE_4BPP), TILE_SIZE_4BPP);
    }
    LoadPalette(sBagPals[kind], OBJ_PLTT_ID(sprite->oam.paletteNum), PLTT_SIZE_4BPP);
    sprite->invisible = FALSE;
}

#define PIC_MATRIX  8       // the Pokémon's: twice the size

static void NoPic(void)
{
    if (sTrain->picId < MAX_SPRITES)
        FreeAndDestroyMonIconSprite(&gSprites[sTrain->picId]);
    sTrain->picId = MAX_SPRITES;
}

// The Pokémon that trains: its icon at twice its size, as the lower screen of the 3DS shows it (Noom: "debes usar el icon"), not its battle picture.
static void ShowPic(void)
{
    struct Pokemon *mon = Mon();
    u32 id;

    NoPic();
    id = CreateMonIcon(GetMonData(mon, MON_DATA_SPECIES), SpriteCB_MonIcon, KTRAIN_PIC_X, KTRAIN_PIC_Y, 4, GetMonData(mon, MON_DATA_PERSONALITY));
    if (id < MAX_SPRITES)
    {
        struct Sprite *sprite = &gSprites[id];

        sTrain->picId = id;
        sprite->oam.priority = 2;
        sprite->oam.affineMode = ST_OAM_AFFINE_DOUBLE;
        sprite->oam.matrixNum = PIC_MATRIX;
        sprite->affineAnimPaused = TRUE;        // the icon's own would put the matrix back to its size
        SetOamMatrix(PIC_MATRIX, 0x80, 0, 0, 0x80);
        CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, ST_OAM_AFFINE_DOUBLE);
    }
}

static void PlaceIcons(void)
{
    u32 i;

    for (i = 0; i < sTrain->count; i++)
    {
        if (sTrain->iconIds[i] < MAX_SPRITES)
            gSprites[sTrain->iconIds[i]].y2 = i == sTrain->slot ? -5 : 0;
    }
}

// Every frame: the Pokémon lunges at the bag and comes back; the bag swings about its hook and comes to rest.
static void Animate(void)
{
    static const s8 sLunge[HIT_FRAMES + 1] = {0, -2, -5, -9, -13, -15, -13, -9, -5, -2, 0};
    struct Sprite *bag = &gSprites[sTrain->bagId];
    s32 angle;

    if (sTrain->picId < MAX_SPRITES)
    {
        gSprites[sTrain->picId].x2 = sLunge[sTrain->hit];
        SetOamMatrix(PIC_MATRIX, 0x80, 0, 0, 0x80);
    }
    if (sTrain->bagId >= MAX_SPRITES)
        return;
    angle = -sTrain->swing * gSineTable[sTrain->phase] / 256;     // degrees; hit from the right, it first goes to the left
    sTrain->phase += 10;
    if (sTrain->swing != 0 && sTrain->phase % 32 == 0)
        sTrain->swing -= (sTrain->swing + 5) / 6;
    SetOamMatrixRotationScaling(bag->oam.matrixNum, 0x100, 0x100, (u16)(angle * 182));
    // it turns about its middle: move it so that its hook stays where it hangs from
    bag->x2 = -(24 * gSineTable[(u8)(angle * 256 / 360)]) / 256;
    bag->invisible = sTrain->state == S_SHARE || (sTrain->gone != 0 && (sTrain->gone > 20 || sTrain->gone % 4 < 2));
}

// --- the keys ---------------------------------------------------------------------------------------------------------

static void Hit(void)
{
    u32 kind = Kind(HUNG);

    if (!WouldDoSomething(kind))
    {
        PlaySE(SE_FAILURE);
        Say(gKTrainText_NoEffect);
        DrawBar();
        return;
    }
    sTrain->hit = HIT_FRAMES;
}

// The lunge reaches the bag.
static void Land(void)
{
    u32 kind = Kind(HUNG);

    PlaySE(SE_M_COMET_PUNCH);
    sTrain->swing = 16;
    sTrain->phase = 0;
    if (sTrain->messageTime > 30)
        sTrain->messageTime = 30;
    if (HITS < 255)
        HITS++;
    if (HITS >= HitsOf(kind))
    {
        HITS = 0;
        HUNG = KBAG_EMPTY;
        Break(kind);
        if (kind != KBAG_EMPTY)
        {
            sTrain->gone = 40;
            PlaySE(SE_SUPER_EFFECTIVE);
        }
        DrawMain();
    }
    else
    {
        DrawBar();
    }
}

static void ChangeMon(s32 by)
{
    u32 i, slot = sTrain->slot;

    for (i = 0; i < sTrain->count; i++)
    {
        slot = (slot + sTrain->count + by) % sTrain->count;
        if (!GetMonData(&gParties[B_TRAINER_PLAYER][slot], MON_DATA_IS_EGG))
            break;
    }
    if (slot == sTrain->slot)
        return;
    PlaySE(SE_SELECT);
    sTrain->slot = slot;
    ShowPic();
    PlaceIcons();
    DrawMain();
}

static void OpenPanel(bool32 open)
{
    if (open)
    {
        sTrain->state = S_PANEL;
        DrawPanel();
        ShowBg(0);
        ShowBg(1);
        SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_EFFECT_DARKEN | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_BG3 | BLDCNT_TGT1_OBJ | BLDCNT_TGT1_BD);
        SetGpuReg(REG_OFFSET_BLDY, 7);
    }
    else
    {
        sTrain->state = S_MAIN;
        HideBg(0);
        HideBg(1);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
    }
}

static void Task_Leave(u8 taskId)
{
    MainCallback exit;

    if (gPaletteFade.active)
        return;
    exit = sTrain->exit;
    gLastViewedMonIndex = sTrain->slot;      // the party's menu comes back to the one trained last
    NoPic();
    FreeMonIconPalettes();
    ResetSpriteData();
    FreeAllSpritePalettes();
    FreeAllWindowBuffers();
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    FREE_AND_SET_NULL(sTrain);
    DestroyTask(taskId);
    SetMainCallback2(exit);
}

static void Task_Train(u8 taskId)
{
    u8 kinds[KBAG_COUNT];
    u32 n;

    Animate();
    if (sTrain->messageTime != 0 && --sTrain->messageTime == 0 && sTrain->state == S_MAIN)
        DrawBar();
    if (sTrain->gone != 0)
    {
        if (--sTrain->gone == 0)
        {
            ShowBag();
            DrawBar();
        }
        return;
    }
    if (sTrain->hit != 0)
    {
        if (--sTrain->hit == HIT_FRAMES / 2)
            Land();
        return;
    }
    if (gPaletteFade.active)
        return;

    switch (sTrain->state)
    {
    case S_MAIN:
        if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_SELECT);
            sTrain->state = S_LEAVE;
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
            gTasks[taskId].func = Task_Leave;
        }
        else if (JOY_NEW(START_BUTTON))
        {
            PlaySE(SE_SELECT);
            OpenPanel(TRUE);
        }
        else if (JOY_NEW(SELECT_BUTTON))
        {
            PlaySE(SE_SELECT);
            OpenShare(TRUE);
        }
        else if (JOY_NEW(L_BUTTON | DPAD_LEFT))
        {
            ChangeMon(-1);
        }
        else if (JOY_NEW(R_BUTTON | DPAD_RIGHT))
        {
            ChangeMon(1);
        }
        else if (JOY_HELD(A_BUTTON))
        {
            if (JOY_NEW(A_BUTTON) || WouldDoSomething(Kind(HUNG)))      // held, it keeps hitting; what would do nothing says so once
                Hit();
        }
        break;
    case S_SHARE:
        ShareKeys();
        break;
    case S_PANEL:
        n = KindsKept(kinds);
        if (JOY_NEW(B_BUTTON | START_BUTTON))
        {
            PlaySE(SE_SELECT);
            OpenPanel(FALSE);
        }
        else if (JOY_NEW(A_BUTTON) && n != 0)
        {
            PlaySE(SE_SELECT);
            sTrain->state = S_MENU;
            sTrain->menu = 0;
            DrawPanel();
        }
        else if (JOY_REPEAT(DPAD_ANY) && n > 1)
        {
            s32 sel = sTrain->sel;

            if (JOY_REPEAT(DPAD_LEFT))
                sel = sel == 0 ? n - 1 : sel - 1;
            else if (JOY_REPEAT(DPAD_RIGHT))
                sel = sel == (s32)n - 1 ? 0 : sel + 1;
            else if (JOY_REPEAT(DPAD_UP))
                sel = sel >= GRID_COLS ? sel - GRID_COLS : sel;
            else
                sel = min(sel + GRID_COLS, (s32)n - 1);
            if (sel != sTrain->sel)
            {
                PlaySE(SE_SELECT);
                sTrain->sel = sel;
                DrawPanel();
            }
        }
        break;
    case S_MENU:
        if (JOY_NEW(B_BUTTON) || (JOY_NEW(A_BUTTON) && sTrain->menu == 2))
        {
            PlaySE(SE_SELECT);
            sTrain->state = S_PANEL;
            DrawPanel();
        }
        else if (JOY_NEW(DPAD_UP | DPAD_DOWN))
        {
            PlaySE(SE_SELECT);
            sTrain->menu = (sTrain->menu + (JOY_NEW(DPAD_UP) ? 2 : 1)) % 3;
            DrawPanel();
        }
        else if (JOY_NEW(A_BUTTON) && sTrain->menu == 1)
        {
            PlaySE(SE_SELECT);
            KindsKept(kinds);
            TakeBag(kinds[sTrain->sel]);
            sTrain->state = S_PANEL;
            DrawPanel();
        }
        else if (JOY_NEW(A_BUTTON))
        {
            u32 kind, old = Kind(HUNG);

            KindsKept(kinds);
            kind = kinds[sTrain->sel];

            if (!WouldDoSomething(kind))
            {
                PlaySE(SE_FAILURE);
                Say(gKTrainText_NoEffect);
            }
            else
            {
                // the one that hung goes back among the kept ones, where this one was
                PlaySE(SE_SELECT);
                TakeBag(kind);
                KuroniaTraining_GiveBag(old);
                HUNG = kind;
                HITS = 0;
                sTrain->messageTime = 0;
                ShowBag();
            }
            OpenPanel(FALSE);
            DrawMain();
        }
        break;
    }
}

// --- opening ----------------------------------------------------------------------------------------------------------

static void CB2_Train(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB_Train(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

void KuroniaTraining_Open(u32 slot, MainCallback exit)
{
    static const struct SpriteSheet sBagSheet = {sBags_Gfx, 32 * TILE_SIZE_4BPP, TAG_BAG};      // only to have the tiles: ShowBag writes them
    static const struct SpritePalette sBagPalette = {sBagPals[0], TAG_BAG};
    u32 i;

    SetVBlankHBlankCallbacksToNull();
    ResetVramOamAndBgCntRegs();
    ClearScheduledBgCopiesToVram();
    ScanlineEffect_Stop();
    ResetPaletteFade();
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetTasks();

    sTrain = AllocZeroed(sizeof(*sTrain));
    sTrain->exit = exit;
    sTrain->count = CalculatePlayerPartyCount();
    sTrain->slot = slot < sTrain->count ? slot : 0;
    sTrain->picId = MAX_SPRITES;
    HUNG = Kind(HUNG);
    if (TOKENS > KTRAIN_MAX_TOKENS)
        TOKENS = 0;
    for (i = 1; i < KBAG_COUNT; i++)
    {
        if (STOCK[i - 1] > MAX_STOCK)
            STOCK[i - 1] = MAX_STOCK;
    }

    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    SetBgTilemapBuffer(1, sTrain->map1);
    SetBgTilemapBuffer(3, sTrain->map3);
    ResetAllBgsCoordinates();
    LoadBgTiles(3, sBg_Gfx, sizeof(sBg_Gfx), 0);
    CpuCopy16(sBg_Map, sTrain->map3, sizeof(sBg_Map));
    LoadPalette(sKTrainTextPal, BG_PLTT_ID(PAL_TEXT), PLTT_SIZE_4BPP);
    LoadPalette(sBg_Pal, BG_PLTT_ID(PAL_GROUND), PLTT_SIZE_4BPP);
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    PutWindowTilemap(WIN_MAIN);

    LoadMonIconPalettes();
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];

        sTrain->iconIds[i] = MAX_SPRITES;
        if (i >= sTrain->count)
            continue;
        sTrain->iconIds[i] = CreateMonIcon(GetMonData(mon, MON_DATA_SPECIES_OR_EGG), SpriteCB_MonIcon, KTRAIN_ICON_X + i * KTRAIN_ICON_STEP, KTRAIN_ICON_Y - 4, 2,
                                           GetMonData(mon, MON_DATA_PERSONALITY));
        if (sTrain->iconIds[i] < MAX_SPRITES)
            gSprites[sTrain->iconIds[i]].oam.priority = 2;
    }
    LoadSpriteSheet(&sBagSheet);
    LoadSpritePalette(&sBagPalette);
    sTrain->bagId = CreateSprite(&sBagTemplate, KTRAIN_BAG_X, KTRAIN_BAG_Y + 32, 6);
    ShowBag();
    ShowPic();
    PlaceIcons();
    DrawMain();

    CopyBgTilemapBufferToVram(1);
    CopyBgTilemapBufferToVram(2);
    CopyBgTilemapBufferToVram(3);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(2);
    ShowBg(3);
    HideBg(0);
    HideBg(1);
    CreateTask(Task_Train, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_Train);
    SetMainCallback2(CB2_Train);
}

// From the map, as a script's special would call it: the first of the party, and back to the map.
void CB2_KuroniaTraining(void)
{
    KuroniaTraining_Open(0, gMain.savedCallback);
}

// A new game starts with no bags kept, the empty one hanging and no tokens (the block they live in is not cleared by itself).
void KuroniaTraining_NewGame(void)
{
    u32 i;

    for (i = 1; i < KBAG_COUNT; i++)
        STOCK[i - 1] = 0;
    HUNG = KBAG_EMPTY;
    HITS = 0;
    TOKENS = 0;
}
