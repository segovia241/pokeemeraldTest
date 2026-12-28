#include "global.h"
#include "kuronia_challenge.h"
#include "kuronia_gfx.h"
#include "bg.h"
#include "gpu_regs.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "pokemon_storage_system.h"
#include "pokemon_summary_screen.h"
#include "region_map.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/characters.h"
#include "constants/pokemon_icon.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// The challenge modes' screens, as previews/menu/desafio_boceto.png (tools/title_mock/challenge_mock.py): the mode and its rules
// when a game begins (panels a and a2), the visited zones (b and b2) and the box of the fallen (d). All four are one window
// the size of the screen, painted by code over a grid, with the Pokedex's plates and six-sided frames.

// The palette. The ground and its grid are the two colors that Noom chose (FONDO = 'celeste' in the sketch): change them here.
#define GROUND_COLOR    RGB2GBA(84, 128, 164)
#define GRID_COLOR      RGB2GBA(70, 112, 146)
enum { C_NONE, C_BACK, C_GRID, C_PLATE, C_EDGE, C_LIT, C_GOLD, C_SOFT, C_RED, C_WHITE, C_GREY, C_CELL, C_STRIP, C_GOOD, C_LOST, C_AWAY };
static const u16 sPalette[16] =
{
    [C_BACK] = GROUND_COLOR, [C_GRID] = GRID_COLOR, [C_PLATE] = RGB2GBA(26, 24, 24), [C_EDGE] = RGB2GBA(96, 92, 90),
    [C_LIT] = RGB2GBA(8, 6, 6), [C_GOLD] = RGB2GBA(224, 180, 74), [C_SOFT] = RGB2GBA(196, 196, 200), [C_RED] = RGB2GBA(232, 64, 56),
    [C_WHITE] = RGB2GBA(240, 240, 240), [C_GREY] = RGB2GBA(132, 128, 128), [C_CELL] = RGB2GBA(44, 40, 38), [C_STRIP] = RGB2GBA(24, 24, 24),
    [C_GOOD] = RGB2GBA(120, 220, 140), [C_LOST] = RGB2GBA(255, 120, 104), [C_AWAY] = RGB2GBA(240, 190, 96),
};

#define PAL_SCREEN  13
#define WIN_MAIN    0
#define WIN_BALLS   1       // over the icons: the Poke Ball on the corner of each frame of the zones' list
#define ICON_MATRIX 31
#define TAG_GREY    0xD7C0
#define ROWS        5
#define ROW_PITCH   25
#define BALLS_X     24      // the balls' window: two tiles across, from the list's first row to its last
#define BALLS_Y     16

// Global so that the translations' tables can name them (translations/*.txt).
const u8 gKChallengeText_Title[] = _("Game mode");
const u8 gKChallengeText_Normal[] = _("Normal");
const u8 gKChallengeText_Nuzlocke[] = _("Nuzlocke");
const u8 gKChallengeText_Randomlocke[] = _("Randomlocke");
const u8 gKChallengeText_AboutNormal[] = _("The adventure as ever,\nwith no added rules.");
const u8 gKChallengeText_AboutNuzlocke[] = _("Only the first Pokémon\nof each zone.\nOne that faints is\nlost for good.\nIt goes to the Fallen box,\nits item to the bag.\nNames are a must.");
const u8 gKChallengeText_AboutRandomlocke[] = _("The Nuzlocke's rules,\nand at random: wild\nPokémon, starters and\nthe rivals' teams.");
const u8 gKChallengeText_NoChange[] = _("It can't be changed later.");
const u8 gKChallengeText_Rules[] = _("{STR_VAR_1}: rules");
const u8 gKChallengeText_Lives[] = _("Lives");
const u8 gKChallengeText_Dupes[] = _("Duplicates clause");
const u8 gKChallengeText_Shiny[] = _("Shiny clause");
const u8 gKChallengeText_Gifts[] = _("Gift Pokémon");
const u8 gKChallengeText_Style[] = _("Battle style");
const u8 gKChallengeText_Items[] = _("Items in battle");
const u8 gKChallengeText_Yes[] = _("Yes");
const u8 gKChallengeText_No[] = _("No");
const u8 gKChallengeText_NoLives[] = _("None");
const u8 gKChallengeText_Allowed[] = _("Allowed");
const u8 gKChallengeText_Count[] = _("Take the zone");
const u8 gKChallengeText_Set[] = _("Set");
const u8 gKChallengeText_Shift[] = _("Shift");
const u8 gKChallengeText_Banned[] = _("Not vs. trainers");
const u8 gKChallengeText_HelpLives[] = _("With no lives left, the game turns Normal.");
const u8 gKChallengeText_HelpDupes[] = _("One of a line already caught does not count.");
const u8 gKChallengeText_HelpShiny[] = _("A shiny Pokémon may always be caught.");
const u8 gKChallengeText_HelpGifts[] = _("Those you are given: apart, or as the zone's.");
const u8 gKChallengeText_HelpStyle[] = _("Set: no switching after a foe faints.");
const u8 gKChallengeText_HelpItems[] = _("Whether the bag opens against trainers.");
const u8 gKChallengeText_Change[] = _("Change");
const u8 gKChallengeText_Begin[] = _("Begin");
const u8 gKChallengeText_Caught[] = _("Caught");
const u8 gKChallengeText_Defeated[] = _("Defeated");
const u8 gKChallengeText_Fled[] = _("Fled");
const u8 gKChallengeText_Pending[] = _("Pending");
const u8 gKChallengeText_CaughtCount[] = _("Caught");
const u8 gKChallengeText_LostCount[] = _("Lost");
const u8 gKChallengeText_PendingCount[] = _("Pending");
const u8 gKChallengeText_OnlyPending[] = _("Only pending");
const u8 gKChallengeText_All[] = _("All");
const u8 gKChallengeText_FallenKey[] = _("Fallen");
const u8 gKChallengeText_NoZones[] = _("No zone to show yet.");
const u8 gKChallengeText_FallenBox[] = _("Fallen box");
const u8 gKChallengeText_NameLevel[] = _("{STR_VAR_1} · Lv. {STR_VAR_2}");
const u8 gKChallengeText_Data[] = _("Data");
const u8 gKChallengeText_Zones[] = _("Zones");
const u8 gKChallengeText_KeyL[] = _("L");
static const u8 sText_Question[] = _("?");

extern const u8 gKChallengeText_Fallen[];

enum { RULE_LIVES, RULE_DUPES, RULE_SHINY, RULE_GIFTS, RULE_STYLE, RULE_ITEMS, RULE_COUNT };

static const u8 *const sModeNames[KCHALLENGE_MODES] = {gKChallengeText_Normal, gKChallengeText_Nuzlocke, gKChallengeText_Randomlocke};
static const u8 *const sModeAbout[KCHALLENGE_MODES] = {gKChallengeText_AboutNormal, gKChallengeText_AboutNuzlocke, gKChallengeText_AboutRandomlocke};
static const u8 *const sRuleNames[RULE_COUNT] = {gKChallengeText_Lives, gKChallengeText_Dupes, gKChallengeText_Shiny, gKChallengeText_Gifts, gKChallengeText_Style, gKChallengeText_Items};
static const u8 *const sRuleHelp[RULE_COUNT] = {gKChallengeText_HelpLives, gKChallengeText_HelpDupes, gKChallengeText_HelpShiny, gKChallengeText_HelpGifts, gKChallengeText_HelpStyle, gKChallengeText_HelpItems};
static const u8 sRuleChoices[RULE_COUNT] = {KCHALLENGE_MAX_LIVES + 1, 2, 2, 2, 2, 2};
static const u8 sRuleDefaults[RULE_COUNT] = {3, 1, 1, 0, 1, 0};
static const u8 *const sRuleWords[RULE_COUNT][2] =
{
    [RULE_DUPES] = {gKChallengeText_No, gKChallengeText_Yes},
    [RULE_SHINY] = {gKChallengeText_No, gKChallengeText_Yes},
    [RULE_GIFTS] = {gKChallengeText_Allowed, gKChallengeText_Count},
    [RULE_STYLE] = {gKChallengeText_Shift, gKChallengeText_Set},
    [RULE_ITEMS] = {gKChallengeText_Allowed, gKChallengeText_Banned},
};

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 0 },
    { .bg = 1, .charBaseIndex = 2, .mapBaseIndex = 30, .priority = 2 },
};
static const struct WindowTemplate sWindows[] =
{
    [WIN_MAIN] = { .bg = 1, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = PAL_SCREEN, .baseBlock = 1 },
    [WIN_BALLS] = { .bg = 0, .tilemapLeft = BALLS_X / 8, .tilemapTop = BALLS_Y / 8, .width = 2, .height = 16, .paletteNum = PAL_SCREEN, .baseBlock = 1 },
    DUMMY_WIN_TEMPLATE
};
static const struct KuroniaKeyColors sKeyColors = {C_GREY, C_WHITE, C_LIT};

enum { SCREEN_MODE, SCREEN_RULES, SCREEN_ZONES, SCREEN_FALLEN };

static EWRAM_DATA struct
{
    u8 screen;
    u8 leaving;
    u8 cursor;
    u8 top;
    u8 mode;
    u8 rules[RULE_COUNT];
    bool8 onlyPending;
    u8 count;
    u8 counts[3];           // caught, lost, pending
    u8 list[KURONIA_ZONE_COUNT];
    u8 icons[IN_BOX_COUNT];
    u8 *ground;             // the window's pixels with nothing on the grid
    MainCallback next;
} sS = {0};
static EWRAM_DATA MainCallback sChoiceReturn = NULL;
static EWRAM_DATA MainCallback sZonesReturn = NULL;
static EWRAM_DATA bool8 sChoiceMade = FALSE;
static EWRAM_DATA u8 sFallenCursor = 0;

// --- drawing ---

static void Rect(u32 color, s32 x, s32 y, s32 width, s32 height)
{
    KuroniaFillRect(WIN_MAIN, color, x, y, width, height);
}

static s32 Print(u32 font, s32 x, s32 y, u32 color, const u8 *text)
{
    u8 colors[3] = {TEXT_COLOR_TRANSPARENT, color, C_LIT};

    AddTextPrinterParameterized3(WIN_MAIN, font, x, y, colors, TEXT_SKIP_DRAW, text);
    return x + GetStringWidth(font, text, 0);
}

static s32 PrintRight(u32 font, s32 right, s32 y, u32 color, const u8 *text)
{
    s32 x = right - GetStringWidth(font, text, 0);

    Print(font, x, y, color, text);
    return x;
}

static void PrintCentered(u32 font, s32 center, s32 y, u32 color, const u8 *text)
{
    Print(font, center - GetStringWidth(font, text, 0) / 2, y, color, text);
}

// A text of several lines, `pitch` rows apart
static void PrintLines(u32 font, s32 x, s32 y, u32 color, const u8 *text, s32 pitch)
{
    u8 *line = gStringVar4, *p;

    StringCopy(gStringVar4, text);      // in the game's language
    for (p = line; ; p++)
    {
        bool32 end = *p == EOS;

        if (end || *p == CHAR_NEWLINE)
        {
            *p = EOS;
            Print(font, x, y, color, line);
            if (end)
                break;
            line = p + 1;
            y += pitch;
        }
    }
}

// The ground with its grid, kept to put back under what changes
static void Ground(void)
{
    s32 i;

    Rect(C_BACK, 0, 0, 240, 160);
    for (i = 0; i < 240; i += 6)
        Rect(C_GRID, i, 0, 1, 160);
    for (i = 0; i < 160; i += 6)
        Rect(C_GRID, 0, i, 240, 1);
    CpuFastCopy(gWindows[WIN_MAIN].tileData, sS.ground, 30 * 20 * 32);
}

// Tile rows `first` to `first + count - 1` of the screen as the ground has them
static void Restore(u32 first, u32 count)
{
    CpuFastCopy(sS.ground + first * 30 * 32, gWindows[WIN_MAIN].tileData + first * 30 * 32, count * 30 * 32);
}

// A leaning plate, as a row of the Pokedex's list: rows y to y + h, its left side leaning `lean` to the right at the top
static void Plate(s32 x0, s32 y, s32 h, bool32 on, s32 x1, s32 lean)
{
    u32 fill = on ? C_LIT : C_PLATE, edge = on ? C_GOLD : C_EDGE;
    s32 r, left, right = min(x1, 239);

    for (r = 0; r <= h; r++)
    {
        left = x0 + (lean * (h - r) + h / 2) / h;
        if (r == 0 || r == h)
        {
            Rect(edge, left, y + r, right - left + 1, 1);
        }
        else
        {
            Rect(fill, left + 1, y + r, right - left, 1);
            Rect(edge, left, y + r, 1, 1);
            if (x1 < 240)
                Rect(edge, x1, y + r, 1, 1);
        }
    }
}

// The Pokedex's six-sided frame, 33 across and 24 tall
static void Hexa(s32 x, s32 y, u32 fill, u32 edge)
{
    s32 r, inset;

    for (r = 0; r <= 23; r++)
    {
        inset = r <= 11 ? (7 * (11 - r) + 5) / 11 : (7 * (r - 11) + 6) / 12;
        if (r == 0 || r == 23)
        {
            Rect(edge, x + inset, y + r, 33 - 2 * inset, 1);
        }
        else
        {
            Rect(fill, x + inset + 1, y + r, 31 - 2 * inset, 1);
            Rect(edge, x + inset, y + r, 1, 1);
            Rect(edge, x + 32 - inset, y + r, 1, 1);
        }
    }
}

static void Strip(const u8 *title)
{
    Rect(C_STRIP, 0, 0, 240, 14);
    if (title != NULL)
        PrintCentered(FONT_SMALL, 120, 1, C_GOLD, title);
}

static void Bar(void)
{
    Rect(C_GOLD, 0, 144, 240, 1);
    Rect(C_STRIP, 0, 145, 240, 15);
}

static s32 Key(s32 right, const u8 *key, const u8 *what)
{
    return KuroniaKeyRight(WIN_MAIN, right, 144 + KBAR_KEY_Y, &sKeyColors, key, what) - 12;
}

// --- the mode and its rules ---

static void DrawMode(void)
{
    u32 i;

    Restore(0, 20);
    Strip(gKChallengeText_Title);
    for (i = 0; i < KCHALLENGE_MODES; i++)
    {
        s32 y = 22 + i * 26;

        Plate(4, y, 21, i == sS.mode, 100, 5);
        Print(FONT_SMALL, 16, y + 4, C_WHITE, sModeNames[i]);
    }
    Plate(106, 22, 114, FALSE, 236, 5);
    Print(FONT_NARROW, 118, 25, C_GOLD, sModeNames[sS.mode]);
    Rect(C_EDGE, 113, 40, 118, 1);
    PrintLines(FONT_SMALL, 115, 42, C_WHITE, sModeAbout[sS.mode], 11);
    Print(GetFontIdToFit(gKChallengeText_NoChange, FONT_SMALL, 0, 116), 115, 122, C_SOFT, gKChallengeText_NoChange);
    Bar();
    Key(Key(KBAR_RIGHT, gKKeyText_B, gKKeyText_Back), gKKeyText_A, gKKeyText_Choose);
    CopyWindowToVram(WIN_MAIN, COPYWIN_GFX);
}

static const u8 *RuleValue(u32 rule)
{
    if (rule == RULE_LIVES)
    {
        if (sS.rules[rule] == 0)
            return gKChallengeText_NoLives;
        ConvertIntToDecimalStringN(gStringVar2, sS.rules[rule], STR_CONV_MODE_LEFT_ALIGN, 2);
        return gStringVar2;
    }
    return sRuleWords[rule][sS.rules[rule]];
}

static void DrawRules(void)
{
    u32 i;

    Restore(0, 20);
    StringCopy(gStringVar1, sModeNames[sS.mode]);
    StringExpandPlaceholders(gStringVar3, gKChallengeText_Rules);
    Strip(gStringVar3);
    for (i = 0; i < RULE_COUNT; i++)
    {
        s32 y = 17 + i * 18;
        bool32 on = i == sS.cursor;

        Plate(4, y, 15, on, 236, 5);
        Print(FONT_SMALL, 16, y + 1, on ? C_GOLD : C_SOFT, sRuleNames[i]);
        PrintRight(FONT_SMALL, 228, y + 1, C_WHITE, RuleValue(i));
    }
    Plate(4, 127, 14, FALSE, 236, 5);
    PrintCentered(GetFontIdToFit(sRuleHelp[sS.cursor], FONT_SMALL, 0, 224), 121, 128, C_WHITE, sRuleHelp[sS.cursor]);
    Bar();
    Key(Key(Key(KBAR_RIGHT, gKKeyText_B, gKKeyText_Back), gKKeyText_Start, gKChallengeText_Begin), gKKeyText_A, gKChallengeText_Change);
    CopyWindowToVram(WIN_MAIN, COPYWIN_GFX);
}

static void KeepChoice(void)
{
    struct Pokedex *save = &gSaveBlock2Ptr->pokedex;
    bool32 on = sS.mode != KCHALLENGE_NORMAL;

    save->kuroniaMode = sS.mode;
    save->kuroniaLivesAtStart = on ? sS.rules[RULE_LIVES] : 0;
    save->kuroniaLives = save->kuroniaLivesAtStart;
    save->kuroniaNoDupes = on && sS.rules[RULE_DUPES];
    save->kuroniaShiny = on && sS.rules[RULE_SHINY];
    save->kuroniaGiftsCount = on && sS.rules[RULE_GIFTS];
    save->kuroniaSetStyle = on && sS.rules[RULE_STYLE];
    save->kuroniaNoItems = on && sS.rules[RULE_ITEMS];
    save->kuroniaNotice = FALSE;
    sChoiceMade = TRUE;
}

// --- the visited zones ---

static void BuildList(void)
{
    u32 i;

    sS.count = 0;
    sS.counts[0] = sS.counts[1] = sS.counts[2] = 0;
    for (i = 0; i < KURONIA_ZONE_COUNT; i++)
    {
        u32 state = KChallenge_ZoneState(i);

        if (state == KZONE_UNSEEN)
            continue;
        sS.counts[state == KZONE_CAUGHT ? 0 : state == KZONE_PENDING ? 2 : 1]++;
        if (!sS.onlyPending || state == KZONE_PENDING)
            sS.list[sS.count++] = i;
    }
    if (sS.cursor >= sS.count)
        sS.cursor = sS.count ? sS.count - 1 : 0;
    if (sS.top > sS.cursor)
        sS.top = sS.cursor;
    if (sS.cursor >= sS.top + ROWS)
        sS.top = sS.cursor - ROWS + 1;
}

static void NoIcons(void)
{
    u32 i;

    for (i = 0; i < IN_BOX_COUNT; i++)
    {
        if (sS.icons[i] < MAX_SPRITES)
            FreeAndDestroyMonIconSprite(&gSprites[sS.icons[i]]);
        sS.icons[i] = MAX_SPRITES;
    }
}

// A species' icon at three quarters of its size, in its colors or without them
static u32 Icon(u32 species, s32 x, s32 y, bool32 grey)
{
    u32 id = CreateMonIcon(species, SpriteCallbackDummy, x, y, 2, 0);

    if (id < MAX_SPRITES)
    {
        struct Sprite *icon = &gSprites[id];

        icon->oam.priority = 1;
        icon->oam.affineMode = ST_OAM_AFFINE_NORMAL;
        icon->oam.matrixNum = ICON_MATRIX;
        icon->affineAnimPaused = TRUE;
        if (grey)
            icon->oam.paletteNum = IndexOfSpritePaletteTag(TAG_GREY + gSpeciesInfo[species].iconPalIndex);
    }
    return id;
}

static void SetIconGrey(u32 id, u32 species, bool32 grey)
{
    if (id < MAX_SPRITES)
        gSprites[id].oam.paletteNum = IndexOfSpritePaletteTag((grey ? TAG_GREY : POKE_ICON_BASE_PAL_TAG) + gSpeciesInfo[species].iconPalIndex);
}

static void LoadGreyPalettes(void)
{
    u16 colors[16];
    struct SpritePalette palette = {colors, 0};
    u32 i, j;

    for (i = 0; i < 6; i++)
    {
        for (j = 0; j < 16; j++)
        {
            u32 c = gMonIconPaletteTable[i].data[j];
            u32 l = (GET_R(c) * 77 + GET_G(c) * 151 + GET_B(c) * 28) * 7 / 2560;

            colors[j] = RGB(l, l, l);
        }
        palette.tag = TAG_GREY + i;
        LoadSpritePalette(&palette);
    }
}

// The small Poke Ball that tells what became of a first encounter: whole, caught; grey, defeated; its ring alone, fled
static void Ball(s32 x, s32 y, u32 state)
{
    static const u8 sShape[9][10] = {"..ooooo..", ".orrrrro.", "orrrrrrro", "orrrrrrro", "oooowoooo", "owwwwwwwo", "owwwwwwwo", ".owwwwwo.", "..ooooo.."};
    s32 i, j;

    for (j = 0; j < 9; j++)
    {
        for (i = 0; i < 9; i++)
        {
            u32 c = sShape[j][i], color;

            if (c == '.')
                continue;
            if (state == KZONE_CAUGHT)
                color = c == 'o' ? C_LIT : c == 'r' ? C_RED : C_WHITE;
            else if (state == KZONE_BEATEN)
                color = c == 'o' ? C_LIT : C_EDGE;
            else if (c == 'o' && !(j == 4 && i > 0 && i < 8))
                color = C_AWAY;
            else
                continue;
            KuroniaFillRect(WIN_BALLS, color, x + i, y + j, 1, 1);
        }
    }
}

static void DrawZones(void)
{
    static const u8 *const sCountNames[3] = {gKChallengeText_CaughtCount, gKChallengeText_LostCount, gKChallengeText_PendingCount};
    static const u8 sCountColors[3] = {C_GOOD, C_LOST, C_WHITE};
    static const u8 *const sStateNames[] = {[KZONE_PENDING] = gKChallengeText_Pending, [KZONE_CAUGHT] = gKChallengeText_Caught, [KZONE_BEATEN] = gKChallengeText_Defeated, [KZONE_FLED] = gKChallengeText_Fled};
    static const u8 sStateColors[] = {[KZONE_PENDING] = C_GREY, [KZONE_CAUGHT] = C_GOOD, [KZONE_BEATEN] = C_LOST, [KZONE_FLED] = C_AWAY};
    u8 name[32];
    s32 x = 6, right;
    u32 i, j;

    Restore(0, 20);
    FillWindowPixelBuffer(WIN_BALLS, PIXEL_FILL(0));
    NoIcons();
    Strip(NULL);
    for (i = 0; i < 3; i++)
    {
        x = Print(FONT_SMALL, x, 1, C_SOFT, sCountNames[i]) + 4;
        ConvertIntToDecimalStringN(gStringVar2, sS.counts[i], STR_CONV_MODE_LEFT_ALIGN, 3);
        x = Print(FONT_SMALL, x, 1, sCountColors[i], gStringVar2) + 12;
    }
    if (KChallenge_HasLives())
    {
        ConvertIntToDecimalStringN(gStringVar2, KChallenge_Lives(), STR_CONV_MODE_LEFT_ALIGN, 2);
        right = PrintRight(FONT_SMALL, 235, 1, KChallenge_Lives() ? C_GOLD : C_LOST, gStringVar2);
        PrintRight(FONT_SMALL, right - 3, 1, C_SOFT, gKChallengeText_Lives);
    }
    for (j = 0; j < ROWS && sS.top + j < sS.count; j++)
    {
        u32 zone = sS.list[sS.top + j], state = KChallenge_ZoneState(zone), species = KChallenge_ZoneSpecies(zone);
        s32 y = 17 + j * ROW_PITCH;
        bool32 on = sS.top + j == sS.cursor;

        Plate(20, y + 2, 19, on, 233, 6);
        GetMapName(name, zone, 0);
        Print(GetFontIdToFit(name, FONT_SMALL, 0, 80), 46, y + 5, C_WHITE, name);
        PrintRight(FONT_SMALL, 228, y + 5, sStateColors[state], sStateNames[state]);
        Hexa(4, y, C_CELL, state == KZONE_CAUGHT ? C_GOLD : C_EDGE);
        if (state == KZONE_PENDING || species == SPECIES_NONE)
        {
            PrintCentered(FONT_SMALL, 21, y + 5, C_GREY, sText_Question);
        }
        else
        {
            const u8 *speciesName = GetSpeciesName(species);

            Print(GetFontIdToFit(speciesName, FONT_SMALL, 0, 54), 130, y + 5, state == KZONE_CAUGHT ? C_WHITE : C_GREY, speciesName);
            sS.icons[j] = Icon(species, 4 + 16, y + 11, state != KZONE_CAUGHT);
            Ball(4 + 22 - BALLS_X, y + 13 - BALLS_Y, state);
        }
    }
    if (sS.count == 0)
    {
        PrintCentered(FONT_SMALL, 120, 70, C_WHITE, gKChallengeText_NoZones);
    }
    else
    {
        // where the list stands
        s32 height = sS.count <= ROWS ? 123 : max(8, 123 * ROWS / sS.count);
        s32 at = sS.count <= ROWS ? 0 : (123 - height) * sS.top / (sS.count - ROWS);

        Rect(C_CELL, 237, 18, 2, 123);
        Rect(C_GOLD, 237, 18 + at, 2, height);
    }
    Bar();
    // three keys, and the middle one is long: 6 between them instead of the usual 12, or the first does not fit
    right = Key(KBAR_RIGHT, gKKeyText_B, gKKeyText_Back) + 6;
    {
        // "only pending" in full where the three fit (they do not in Spanish); else its one word
        const u8 *what = sS.onlyPending ? gKChallengeText_All : gKChallengeText_OnlyPending;

        if (right - KuroniaKeyWidth(gKKeyText_Select, what) - 6 - KuroniaKeyWidth(gKKeyText_A, gKChallengeText_FallenKey) < 4)
            what = gKChallengeText_PendingCount;
        right = Key(right, gKKeyText_Select, what) + 6;
    }
    Key(right, gKKeyText_A, gKChallengeText_FallenKey);
    CopyWindowToVram(WIN_MAIN, COPYWIN_GFX);
    CopyWindowToVram(WIN_BALLS, COPYWIN_GFX);
}

// --- the box of the fallen ---

static struct BoxPokemon *FallenAt(u32 spot)
{
    return GetBoxedMonPtr(KCHALLENGE_FALLEN_BOX, spot);
}

static bool32 FallenThere(u32 spot)
{
    return GetBoxMonData(FallenAt(spot), MON_DATA_SPECIES) != SPECIES_NONE;
}

static void FallenXY(u32 spot, s32 *x, s32 *y)
{
    *x = 8 + spot % 6 * 36 + (spot / 6 % 2) * 12;
    *y = 18 + spot / 6 * 25;
}

// A frame and, in the bar, who lies in the chosen one
static void DrawFallenSpot(u32 spot)
{
    s32 x, y;

    FallenXY(spot, &x, &y);
    Hexa(x, y, spot == sS.cursor ? C_LIT : C_CELL, spot == sS.cursor ? C_GOLD : C_EDGE);
    if (FallenThere(spot))
        SetIconGrey(sS.icons[spot], GetBoxMonData(FallenAt(spot), MON_DATA_SPECIES), spot != sS.cursor);
}

static void DrawFallenBar(void)
{
    s32 right;

    Bar();
    right = Key(KBAR_RIGHT, gKKeyText_B, gKKeyText_Back);
    if (FallenThere(sS.cursor))
    {
        Key(right, gKKeyText_A, gKChallengeText_Data);
        GetBoxMonData(FallenAt(sS.cursor), MON_DATA_NICKNAME, gStringVar1);
        StringGet_Nickname(gStringVar1);
        ConvertIntToDecimalStringN(gStringVar2, GetLevelFromBoxMonExp(FallenAt(sS.cursor)), STR_CONV_MODE_LEFT_ALIGN, 3);
        StringExpandPlaceholders(gStringVar4, gKChallengeText_NameLevel);
        Print(FONT_NORMAL, 8, 144 + KBAR_KEY_Y - 2, C_WHITE, gStringVar4);
    }
    CopyWindowToVram(WIN_MAIN, COPYWIN_GFX);
}

static void DrawFallen(void)
{
    u32 i;
    s32 x, y;

    Restore(0, 20);
    NoIcons();
    Strip(NULL);
    Print(FONT_SMALL, 6, 1, C_GOLD, gKChallengeText_FallenBox);
    for (i = 0; i < IN_BOX_COUNT; i++)
    {
        FallenXY(i, &x, &y);
        if (FallenThere(i))
            sS.icons[i] = Icon(GetBoxMonData(FallenAt(i), MON_DATA_SPECIES), x + 16, y + 11, TRUE);
        DrawFallenSpot(i);
    }
    DrawFallenBar();
}

// --- every screen ---

static void Leave(MainCallback next)
{
    sS.next = next;
    sS.leaving = TRUE;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
}

static void Open(u32 screen);
static void CB2_FallenSummary(void);

static void Task_KChallenge(u8 taskId)
{
    s32 step = JOY_REPEAT(DPAD_UP) ? -1 : JOY_REPEAT(DPAD_DOWN) ? 1 : 0;

    if (sS.leaving)
    {
        if (!gPaletteFade.active)
        {
            MainCallback next = sS.next;

            DestroyTask(taskId);
            NoIcons();
            ResetSpriteData();
            FreeAllSpritePalettes();
            FreeAllWindowBuffers();
            TRY_FREE_AND_SET_NULL(sS.ground);
            SetMainCallback2(next);
        }
        return;
    }
    if (gPaletteFade.active)
        return;
    switch (sS.screen)
    {
    case SCREEN_MODE:
        if (step != 0)
        {
            PlaySE(SE_SELECT);
            sS.mode = (sS.mode + KCHALLENGE_MODES + step) % KCHALLENGE_MODES;
            DrawMode();
        }
        else if (JOY_NEW(A_BUTTON))
        {
            PlaySE(SE_SELECT);
            if (sS.mode == KCHALLENGE_NORMAL)
            {
                KeepChoice();
                Leave(sChoiceReturn);
            }
            else
            {
                sS.screen = SCREEN_RULES;
                sS.cursor = 0;
                DrawRules();
            }
        }
        else if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_SELECT);
            Leave(sChoiceReturn);       // nothing chosen: who opened it asks again
        }
        break;
    case SCREEN_RULES:
        if (step != 0)
        {
            PlaySE(SE_SELECT);
            sS.cursor = (sS.cursor + RULE_COUNT + step) % RULE_COUNT;
            DrawRules();
        }
        else if (JOY_NEW(A_BUTTON | DPAD_RIGHT | DPAD_LEFT))
        {
            u32 count = sRuleChoices[sS.cursor];

            PlaySE(SE_SELECT);
            sS.rules[sS.cursor] = (sS.rules[sS.cursor] + count + (JOY_NEW(DPAD_LEFT) ? -1 : 1)) % count;
            DrawRules();
        }
        else if (JOY_NEW(START_BUTTON))
        {
            PlaySE(SE_SELECT);
            KeepChoice();
            Leave(sChoiceReturn);
        }
        else if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_SELECT);
            sS.screen = SCREEN_MODE;
            DrawMode();
        }
        break;
    case SCREEN_ZONES:
        if (step != 0 && sS.count != 0)
        {
            u32 was = sS.cursor;

            sS.cursor = min(max((s32)sS.cursor + step, 0), sS.count - 1);
            if (sS.cursor != was)
            {
                PlaySE(SE_SELECT);
                BuildList();
                DrawZones();
            }
        }
        else if (JOY_NEW(SELECT_BUTTON))
        {
            PlaySE(SE_SELECT);
            sS.onlyPending ^= TRUE;
            sS.cursor = sS.top = 0;
            BuildList();
            DrawZones();
        }
        else if (JOY_NEW(A_BUTTON))
        {
            PlaySE(SE_SELECT);
            sFallenCursor = 0;
            Leave(CB2_KChallengeFallen);
        }
        else if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_SELECT);
            Leave(sZonesReturn);
        }
        break;
    case SCREEN_FALLEN:
    {
        s32 to = sS.cursor;

        if (JOY_REPEAT(DPAD_UP))
            to -= 6;
        else if (JOY_REPEAT(DPAD_DOWN))
            to += 6;
        else if (JOY_REPEAT(DPAD_LEFT))
            to -= 1;
        else if (JOY_REPEAT(DPAD_RIGHT))
            to += 1;
        if (to != sS.cursor && to >= 0 && to < IN_BOX_COUNT)
        {
            u32 was = sS.cursor;

            PlaySE(SE_SELECT);
            sS.cursor = to;
            DrawFallenSpot(was);
            DrawFallenSpot(to);
            DrawFallenBar();
        }
        else if (JOY_NEW(A_BUTTON) && FallenThere(sS.cursor))
        {
            PlaySE(SE_SELECT);
            sFallenCursor = sS.cursor;
            Leave(CB2_FallenSummary);
        }
        else if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_SELECT);
            Leave(CB2_KChallengeZones);
        }
        break;
    }
    }
}

static void CB2_FallenSummary(void)
{
    u32 last = sFallenCursor;

    while (last + 1 < IN_BOX_COUNT && FallenThere(last + 1))
        last++;
    ShowPokemonSummaryScreen(SUMMARY_MODE_BOX, FallenAt(0), sFallenCursor, last, CB2_KChallengeFallen);
}

static void CB2_Run(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void Open(u32 screen)
{
    u32 i;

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
    LoadPalette(sPalette, BG_PLTT_ID(PAL_SCREEN), PLTT_SIZE_4BPP);
    FillWindowPixelBuffer(WIN_BALLS, PIXEL_FILL(0));
    PutWindowTilemap(WIN_MAIN);
    PutWindowTilemap(WIN_BALLS);
    ScheduleBgCopyTilemapToVram(0);
    ScheduleBgCopyTilemapToVram(1);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    ShowBg(1);

    sS.screen = screen;
    sS.leaving = FALSE;
    for (i = 0; i < IN_BOX_COUNT; i++)
        sS.icons[i] = MAX_SPRITES;
    sS.ground = Alloc(30 * 20 * 32);
    LoadMonIconPalettes();
    LoadGreyPalettes();
    SetOamMatrix(ICON_MATRIX, 0x155, 0, 0, 0x155);      // three quarters of the size
    Ground();
    switch (screen)
    {
    case SCREEN_MODE:
        DrawMode();
        break;
    case SCREEN_ZONES:
        BuildList();
        DrawZones();
        break;
    case SCREEN_FALLEN:
        DrawFallen();
        break;
    }
    CopyWindowToVram(WIN_MAIN, COPYWIN_FULL);
    CopyWindowToVram(WIN_BALLS, COPYWIN_FULL);
    CreateTask(Task_KChallenge, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    gPaletteFade.bufferTransferDisabled = FALSE;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB);
    SetMainCallback2(CB2_Run);
}

static void CB2_OpenChoice(void)
{
    u32 i;

    sS.mode = KCHALLENGE_NUZLOCKE;
    for (i = 0; i < RULE_COUNT; i++)
        sS.rules[i] = sRuleDefaults[i];
    sS.cursor = sS.top = 0;
    Open(SCREEN_MODE);
}

void KChallenge_OpenChoice(MainCallback callback)
{
    sChoiceReturn = callback;
    sChoiceMade = FALSE;
    SetMainCallback2(CB2_OpenChoice);
}

bool32 KChallenge_ChoiceMade(void)
{
    return sChoiceMade;
}

void CB2_KChallengeZones(void)
{
    sS.cursor = sS.top = 0;
    sS.onlyPending = FALSE;
    Open(SCREEN_ZONES);
}

void KChallenge_OpenZones(MainCallback callback)
{
    sZonesReturn = callback;
    SetMainCallback2(CB2_KChallengeZones);
}

void CB2_KChallengeFallen(void)
{
    sS.cursor = sFallenCursor < IN_BOX_COUNT ? sFallenCursor : 0;
    Open(SCREEN_FALLEN);
}
