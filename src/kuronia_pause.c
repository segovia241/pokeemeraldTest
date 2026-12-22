#include "global.h"
#include "kuronia_pause.h"
#include "bg.h"
#include "constants/rgb.h"
#include "data.h"
#include "event_data.h"
#include "field_weather.h"
#include "gpu_regs.h"
#include "item.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "overworld.h"
#include "palette.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "region_map.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "trig.h"
#include "window.h"
#include "constants/songs.h"
#include "constants/weather.h"

// See kuronia_pause.h. The map is darkened through its palettes (the menu's own sprites must stay bright, so the
// hardware's darkening of all sprites would not do); what the palettes were is kept and put back on closing.

extern bool8 gKuroniaLightHidden;

#define POKE_ICON_BASE_PAL_TAG 56000      // as in pokemon_icon.c
#define TAG_WHEEL           0xD7F0      // tiles: + the option; palettes: + 0 plain, + 1 chosen
#define TAG_HP              0xD7C0      // tiles: + the place in the team; palette: itself
#define PAL_BODY            13
#define PAL_HEAD            14

#define PAL_CARO            15          // the dialogs' palette, borrowed: closing the menu loads theirs again

// The carousel of options at the foot: the chosen one's card in the middle, its neighbors peeking in from the sides.
#define CARO_TOP            104         // the window's top on the screen
#define CARO_PITCH          126         // from one card's middle to the next's
#define CARO_W_CHOSEN       124
#define CARO_W_SIDE         104
#define CARO_H_CHOSEN       38
#define CARO_H_SIDE         32

#define CARD_W              64
#define CARD_H              42
#define CARD_PITCH_X        68
#define CARD_PITCH_Y        48
#define TEAM_LEFT           2           // in tiles
#define TEAM_TOP            1
#define TEAM_COLS           3           // cards across
#define TEAM_X0             4           // the first card's left edge inside the window

#define DIM_STEPS           4
#define DIM_LEVEL           7           // of 16: how bright the map stays
#define FADE_STEPS          6

// The body's colors (palette PAL_BODY).
enum { C_NONE, C_CARD, C_EDGE, C_WHITE, C_SOFT, C_GREEN_D, C_GREEN, C_YELLOW, C_RED, C_DARK, C_EXP, C_PURPLE, C_ACCENT, C_KEY, C_YELLOW_D, C_RED_D };
// The header's (palette PAL_HEAD): 1 + 2 * slot and 2 + 2 * slot are that card's types.
enum { H_WHITE = 13, H_GOLD = 14, H_EDGE = 15 };

static const u16 sBodyPalette[16] =
{
    [C_NONE] = RGB(0, 31, 0), [C_CARD] = RGB(2, 3, 4), [C_EDGE] = RGB(12, 14, 19), [C_WHITE] = RGB(30, 30, 31),
    [C_SOFT] = RGB(19, 20, 23), [C_GREEN_D] = RGB(0, 17, 5), [C_GREEN] = RGB(0, 31, 9), [C_YELLOW] = RGB(30, 22, 0),
    [C_RED] = RGB(31, 6, 8), [C_DARK] = RGB(1, 1, 2), [C_EXP] = RGB(10, 24, 31), [C_PURPLE] = RGB(22, 11, 26),
    [C_ACCENT] = RGB(7, 19, 29), [C_KEY] = RGB(7, 8, 12), [C_YELLOW_D] = RGB(19, 12, 2), [C_RED_D] = RGB(18, 4, 6),
};

static const u16 sTypeColors[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL] = RGB(21, 21, 15), [TYPE_FIGHTING] = RGB(24, 6, 5), [TYPE_FLYING] = RGB(21, 18, 30),
    [TYPE_POISON] = RGB(20, 8, 20), [TYPE_GROUND] = RGB(28, 24, 13), [TYPE_ROCK] = RGB(23, 20, 7),
    [TYPE_BUG] = RGB(21, 23, 4), [TYPE_GHOST] = RGB(14, 11, 19), [TYPE_STEEL] = RGB(23, 23, 26),
    [TYPE_MYSTERY] = RGB(13, 20, 18), [TYPE_FIRE] = RGB(30, 16, 6), [TYPE_WATER] = RGB(13, 18, 30),
    [TYPE_GRASS] = RGB(15, 25, 10), [TYPE_ELECTRIC] = RGB(31, 26, 6), [TYPE_PSYCHIC] = RGB(31, 11, 17),
    [TYPE_ICE] = RGB(19, 27, 27), [TYPE_DRAGON] = RGB(14, 11, 27), [TYPE_DARK] = RGB(14, 11, 9),
    [TYPE_FAIRY] = RGB(29, 19, 22),
};

static const u32 sIconGfx_Pokedex[] = INCBIN_U32("graphics/kuronia/pause/pokedex.4bpp");
static const u32 sIconGfx_DexNav[] = INCBIN_U32("graphics/kuronia/pause/dexnav.4bpp");
static const u32 sIconGfx_Pokemon[] = INCBIN_U32("graphics/kuronia/pause/pokemon.4bpp");
static const u32 sIconGfx_Bag[] = INCBIN_U32("graphics/kuronia/pause/bag.4bpp");
static const u32 sIconGfx_PokeNav[] = INCBIN_U32("graphics/kuronia/pause/town_map.4bpp");
static const u32 sIconGfx_Player[] = INCBIN_U32("graphics/kuronia/pause/trainer_card.4bpp");
static const u16 sIconPal_Plain[] = INCBIN_U16("graphics/kuronia/pause/pause_plain.gbapal");
static const u16 sIconPal_Chosen[] = INCBIN_U16("graphics/kuronia/pause/pause_chosen.gbapal");

static const u32 *const sIconGfx[KPAUSE_OPTION_COUNT] =
{
    [KPAUSE_POKEDEX] = sIconGfx_Pokedex, [KPAUSE_DEXNAV] = sIconGfx_DexNav, [KPAUSE_POKEMON] = sIconGfx_Pokemon,
    [KPAUSE_BAG] = sIconGfx_Bag, [KPAUSE_POKENAV] = sIconGfx_PokeNav, [KPAUSE_PLAYER] = sIconGfx_Player,
};

static const u8 sText_Pokedex[] = _("Pokédex");
static const u8 sText_DexNav[] = _("DexNav");
static const u8 sText_Pokemon[] = _("Pokémon");
static const u8 sText_Bag[] = _("Bag");
static const u8 sText_PokeNav[] = _("PokéNav");
static const u8 sText_Seen[] = _("Seen ");
static const u8 sText_InTeam[] = _(" in team");
static const u8 sText_Items[] = _(" items");
static const u8 sText_Badges[] = _(" badges");
static const u8 sText_Lv[] = _("Lv");
static const u8 sText_Egg[] = _("Egg");
static const u8 sText_Sel[] = _("SEL");
static const u8 sText_L[] = _("L");
static const u8 sText_B[] = _("B");
static const u8 sText_Save[] = _("Save");
static const u8 sText_Opt[] = _("Opt.");
static const u8 sText_Close[] = _("Close");
static const u8 sText_Psn[] = _("PSN");
static const u8 sText_Par[] = _("PAR");
static const u8 sText_Slp[] = _("SLP");
static const u8 sText_Frz[] = _("FRZ");
static const u8 sText_Brn[] = _("BRN");
static const u8 sText_Fnt[] = _("FNT");

static const u8 *const sOptionNames[KPAUSE_OPTION_COUNT] =
{
    [KPAUSE_POKEDEX] = sText_Pokedex, [KPAUSE_DEXNAV] = sText_DexNav, [KPAUSE_POKEMON] = sText_Pokemon,
    [KPAUSE_BAG] = sText_Bag, [KPAUSE_POKENAV] = sText_PokeNav, [KPAUSE_PLAYER] = NULL,
};

static const struct OamData sWheelOam =
{
    .affineMode = ST_OAM_AFFINE_DOUBLE,
    .shape = SPRITE_SHAPE(32x32),
    .size = SPRITE_SIZE(32x32),
    .priority = 0,
};

static const struct WindowTemplate sTeamWindow = { .bg = 0, .tilemapLeft = TEAM_LEFT, .tilemapTop = TEAM_TOP, .width = 26, .height = 12, .paletteNum = PAL_BODY, .baseBlock = 1 };
static const struct WindowTemplate sCaroWindow = { .bg = 0, .tilemapLeft = 0, .tilemapTop = CARO_TOP / 8, .width = 30, .height = 5, .paletteNum = PAL_CARO, .baseBlock = 1 + 26 * 12 };
static const struct WindowTemplate sBarWindow = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = PAL_BODY, .baseBlock = 1 + 26 * 12 + 30 * 5 };

// The carousel's colors (palette PAL_CARO).
enum { K_NONE, K_CARD, K_EDGE, K_LIT, K_BAND, K_LIT_EDGE, K_WHITE, K_SOFT, K_INFO, K_SHADOW };
static const u16 sCaroPalette[16] =
{
    [K_NONE] = RGB(0, 31, 0), [K_CARD] = RGB(2, 3, 4), [K_EDGE] = RGB(8, 9, 12), [K_LIT] = RGB(3, 9, 15), [K_BAND] = RGB(5, 12, 20),
    [K_LIT_EDGE] = RGB(17, 25, 31), [K_WHITE] = RGB(31, 31, 31), [K_SOFT] = RGB(19, 20, 23), [K_INFO] = RGB(19, 25, 31), [K_SHADOW] = RGB(1, 1, 2),
};

struct KuroniaPause
{
    bool8 open;
    bool8 dimmed;               // the map's palettes have been darkened (sSaved holds what they were)
    u8 dimStep;
    bool8 moving;               // the carousel was drawn mid slide last frame
    bool8 blending;             // the neighbors are drawn half seen through (the blend's weights are ours meanwhile)
    u16 bldAlpha;
    u8 fadeStep;
    u8 count;
    u8 options[KPAUSE_OPTION_COUNT];
    u8 sprites[KPAUSE_OPTION_COUNT];
    u8 monSprites[PARTY_SIZE];
    u8 textSprites[PARTY_SIZE];  // each card's state and HP numbers again as a sprite, so that a wide icon does not cover them
    u8 hpSprites[PARTY_SIZE];    // the left end of each HP bar, with its label: a sprite, so that it lies over the icon
    u16 monSpecies[PARTY_SIZE];
    u8 palettes[2];             // plain, chosen
    u8 teamWindow;
    u8 caroWindow;
    u8 barWindow;
    u8 taskId;
    s32 pos;                    // 8.8: which option is in the middle
    s32 target;
    u32 dimMask;                // the palettes that are darkened: bits 0-15 the backgrounds', 16-31 the sprites'
};

static EWRAM_DATA struct KuroniaPause *sPause = NULL;
static EWRAM_DATA u16 *sSaved = NULL;
static EWRAM_DATA u8 sRemembered = 0;       // the option the wheel was left on

static void Task_KuroniaPause(u8 taskId);

// ---------------------------------------------------------------------------------------------------------------
// Drawing on the windows
// ---------------------------------------------------------------------------------------------------------------

static void Px(u32 window, s32 x, s32 y, u32 color)
{
    u32 w = gWindows[window].window.width;
    u8 *p;

    if (x < 0 || y < 0 || x >= (s32)(w * 8) || y >= gWindows[window].window.height * 8)
        return;
    p = &gWindows[window].tileData[((y >> 3) * w + (x >> 3)) * 32 + (y & 7) * 4 + ((x & 7) >> 1)];
    if (x & 1)
        *p = (*p & 0x0F) | (color << 4);
    else
        *p = (*p & 0xF0) | color;
}

static void Print(u32 window, u32 font, s32 x, s32 y, u32 fg, u32 shadow, const u8 *str)
{
    u8 colors[3] = { 0, fg, shadow };

    AddTextPrinterParameterized3(window, font, x, y, colors, TEXT_SKIP_DRAW, str);
}

static u16 Darker(u16 color, u32 sixteenths)
{
    return RGB(GET_R(color) * sixteenths >> 4, GET_G(color) * sixteenths >> 4, GET_B(color) * sixteenths >> 4);
}

// The state's short name and its color (0: none).
static const u8 *StatusName(struct Pokemon *mon, u32 *color)
{
    u32 status = GetMonData(mon, MON_DATA_STATUS);

    *color = 0;
    if (GetMonData(mon, MON_DATA_HP) == 0)
    {
        *color = C_RED_D;
        return sText_Fnt;
    }
    if (status & STATUS1_PSN_ANY)
    {
        *color = C_PURPLE;
        return sText_Psn;
    }
    if (status & STATUS1_PARALYSIS)
    {
        *color = C_YELLOW;
        return sText_Par;
    }
    if (status & STATUS1_SLEEP)
    {
        *color = C_SOFT;
        return sText_Slp;
    }
    if (status & STATUS1_FREEZE)
    {
        *color = C_EXP;
        return sText_Frz;
    }
    if (status & STATUS1_BURN)
    {
        *color = C_RED;
        return sText_Brn;
    }
    return NULL;
}

#define HP_SPRITE_X         3       // inside the card: where the bar's sprite (32x8) starts
#define HP_SPRITE_Y         33
#define HP_LABEL_W          11      // the label's box at the sprite's left end
#define HP_BAR_IN_SPRITE    (32 - HP_LABEL_W)
#define HP_BAR_W            (CARD_W - 3 - HP_SPRITE_X - HP_LABEL_W)
#define HP_BAR_Y            (HP_SPRITE_Y + 3)

// How much of the bar is filled, and its two tones (indexes of the body's palette; the sprite's palette has the
// same colors at the same places).
static u32 HpFill(struct Pokemon *mon, u32 *color, u32 *edge)
{
    u32 hp = GetMonData(mon, MON_DATA_HP), maxHp = GetMonData(mon, MON_DATA_MAX_HP);
    u32 fill;

    if (maxHp == 0)
        maxHp = 1;
    fill = hp * HP_BAR_W / maxHp;
    if (hp != 0 && fill == 0)
        fill = 1;
    *color = hp * 2 > maxHp ? C_GREEN : hp * 5 > maxHp ? C_YELLOW : C_RED;
    *edge = hp * 2 > maxHp ? C_GREEN_D : hp * 5 > maxHp ? C_YELLOW_D : C_RED_D;
    return fill;
}

static const struct OamData sHpOam =
{
    .shape = SPRITE_SHAPE(32x8),
    .size = SPRITE_SIZE(32x8),
    .priority = 0,
};

// The label "HP" on a dark box and the first stretch of the bar, as a sprite over the icon.
static void MakeHpSprite(u32 slot, struct Pokemon *mon)
{
    static const u8 sLetters[5] = { 0x56, 0x55, 0x76, 0x54, 0x54 };    // "HP", 7 wide: H in bits 6-4, P in bits 2-0
    u8 tiles[4 * 32];
    struct SpriteSheet sheet = { tiles, sizeof(tiles), TAG_HP + slot };
    struct SpriteTemplate template =
    {
        .tileTag = TAG_HP + slot,
        .paletteTag = TAG_HP,
        .oam = &sHpOam,
        .anims = gDummySpriteAnimTable,
        .images = NULL,
        .affineAnims = gDummySpriteAffineAnimTable,
        .callback = SpriteCallbackDummy,
    };
    u32 color, edge, fill = HpFill(mon, &color, &edge);
    s32 x, y;

    #define SET(px, py, c) (tiles[((px) >> 3) * 32 + (py) * 4 + (((px) & 7) >> 1)] |= (c) << (((px) & 1) * 4))
    memset(tiles, 0, sizeof(tiles));
    for (y = 1; y < 8; y++)
    {
        for (x = 0; x < HP_LABEL_W - 1; x++)
            SET(x, y, C_DARK);
    }
    for (y = 0; y < 5; y++)
    {
        for (x = 0; x < 7; x++)
        {
            if (sLetters[y] & (0x40 >> x))
            {
                tiles[((x + 2) >> 3) * 32 + (y + 2) * 4 + (((x + 2) & 7) >> 1)] &= ~(0xF << (((x + 2) & 1) * 4));
                SET(x + 2, y + 2, C_WHITE);
            }
        }
    }
    for (x = 0; x < HP_BAR_IN_SPRITE; x++)
    {
        bool32 full = (u32)x < fill;

        SET(HP_LABEL_W + x, 3, full ? edge : C_DARK);
        SET(HP_LABEL_W + x, 4, full ? color : C_DARK);
        SET(HP_LABEL_W + x, 5, full ? edge : C_DARK);
    }
    #undef SET
    if (LoadSpriteSheet(&sheet) == 0)
        return;
    sPause->hpSprites[slot] = CreateSprite(&template,
                                           TEAM_LEFT * 8 + TEAM_X0 + (slot % TEAM_COLS) * CARD_PITCH_X + HP_SPRITE_X + 16,
                                           TEAM_TOP * 8 + (slot / TEAM_COLS) * CARD_PITCH_Y + HP_SPRITE_Y + 4, 0);
}

#define TEXT_SPRITE_X       30      // inside the card: the corner of what MakeTextSprite copies (32x16)
#define TEXT_SPRITE_Y       17

static const struct OamData sTextOam =
{
    .shape = SPRITE_SHAPE(32x16),
    .size = SPRITE_SIZE(32x16),
    .priority = 0,
};

// The card's right side (state or gender, HP numbers) as it was just drawn on the window, copied without the
// card's own color into a sprite that lies over the icon.
static void MakeTextSprite(u32 slot)
{
    u8 tiles[8 * 32];
    struct SpriteSheet sheet = { tiles, sizeof(tiles), TAG_HP + 8 + slot };
    struct SpriteTemplate template =
    {
        .tileTag = TAG_HP + 8 + slot,
        .paletteTag = TAG_HP,
        .oam = &sTextOam,
        .anims = gDummySpriteAnimTable,
        .images = NULL,
        .affineAnims = gDummySpriteAffineAnimTable,
        .callback = SpriteCallbackDummy,
    };
    u32 win = sPause->teamWindow;
    u32 winW = gWindows[win].window.width;
    s32 x0 = TEAM_X0 + (slot % TEAM_COLS) * CARD_PITCH_X + TEXT_SPRITE_X;
    s32 y0 = (slot / TEAM_COLS) * CARD_PITCH_Y + TEXT_SPRITE_Y;
    s32 x, y;

    memset(tiles, 0, sizeof(tiles));
    for (y = 0; y < 16; y++)
    {
        for (x = 0; x < 32; x++)
        {
            s32 wx = x0 + x, wy = y0 + y;
            u32 c = gWindows[win].tileData[((wy >> 3) * winW + (wx >> 3)) * 32 + (wy & 7) * 4 + ((wx & 7) >> 1)];

            c = (wx & 1) ? c >> 4 : c & 0xF;
            if (c != C_CARD && c != C_NONE && c != C_KEY)
                tiles[((y >> 3) * 4 + (x >> 3)) * 32 + (y & 7) * 4 + ((x & 7) >> 1)] |= c << ((x & 1) * 4);
        }
    }
    if (LoadSpriteSheet(&sheet) == 0)
        return;
    sPause->textSprites[slot] = CreateSprite(&template, TEAM_LEFT * 8 + x0 + 16, TEAM_TOP * 8 + y0 + 8, 0);
}

// One card: a header in the colors of the two types with the name; below, level, state, HP and experience. The
// icon is a sprite laid over its left half.
static void DrawCard(u32 slot, struct Pokemon *mon, u16 *headPalette)
{
    u32 win = sPause->teamWindow;
    s32 x0 = TEAM_X0 + (slot % TEAM_COLS) * CARD_PITCH_X;
    s32 y0 = (slot / TEAM_COLS) * CARD_PITCH_Y;
    u32 species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);
    bool32 isEgg = GetMonData(mon, MON_DATA_IS_EGG);
    u32 realSpecies = GetMonData(mon, MON_DATA_SPECIES);
    u32 c1 = 1 + 2 * slot, c2 = 2 + 2 * slot;
    u32 type1 = gSpeciesInfo[realSpecies].types[0], type2 = gSpeciesInfo[realSpecies].types[1];
    u8 text[32];
    s32 x, y, w;

    if (isEgg)
        type1 = type2 = TYPE_NORMAL;
    headPalette[c1] = Darker(sTypeColors[type1 < NUMBER_OF_MON_TYPES ? type1 : TYPE_NORMAL], 11);
    headPalette[c2] = Darker(sTypeColors[type2 < NUMBER_OF_MON_TYPES ? type2 : TYPE_NORMAL], 10);

    // Header: the first type's color, and the second's from a slanted cut near the right end.
    FillWindowPixelRect(win, c1, x0, y0, CARD_W, 16);
    for (y = 0; y < 16; y++)
    {
        s32 from = 46 - y / 2;

        FillWindowPixelRect(win, c2, x0 + from, y0 + y, CARD_W - from, 1);
        Px(win, x0 + from - 1, y0 + y, H_EDGE);
    }
    // Body.
    FillWindowPixelRect(win, C_CARD, x0, y0 + 16, CARD_W, CARD_H - 16);
    // The edge, with the corners cut round. The header's edge is drawn in the header's palette, the body's in its own.
    FillWindowPixelRect(win, H_EDGE, x0, y0, CARD_W, 1);
    FillWindowPixelRect(win, H_EDGE, x0, y0, 1, 16);
    FillWindowPixelRect(win, H_EDGE, x0 + CARD_W - 1, y0, 1, 16);
    FillWindowPixelRect(win, C_EDGE, x0, y0 + 16, 1, CARD_H - 16);
    FillWindowPixelRect(win, C_EDGE, x0 + CARD_W - 1, y0 + 16, 1, CARD_H - 16);
    FillWindowPixelRect(win, C_EDGE, x0, y0 + CARD_H - 1, CARD_W, 1);
    for (x = 0; x < 2; x++)
    {
        s32 left = x0, right = x0 + CARD_W - 1, top = y0, bottom = y0 + CARD_H - 1;
        s32 cx = x ? right : left, in = x ? -1 : 1;

        Px(win, cx, top, 0); Px(win, cx + in, top, 0); Px(win, cx, top + 1, 0);
        Px(win, cx + in, top + 1, H_EDGE);
        Px(win, cx, bottom, 0); Px(win, cx + in, bottom, 0); Px(win, cx, bottom - 1, 0);
        Px(win, cx + in, bottom - 1, C_EDGE);
    }
    // A stand behind the icon.
    for (y = 0; y < 21; y++)
    {
        static const u8 sHalf[21] = { 6, 9, 10, 11, 12, 13, 13, 14, 14, 14, 14, 14, 14, 14, 13, 13, 12, 11, 10, 9, 6 };
        FillWindowPixelRect(win, C_KEY, x0 + 18 - sHalf[y], y0 + 17 + y, sHalf[y] * 2, 1);
    }

    // Header: the name, and the level at the right end.
    if (isEgg)
    {
        Print(win, FONT_SMALL_NARROW, x0 + 5, y0 + 2, H_WHITE, H_EDGE, sText_Egg);
        return;
    }
    GetMonData(mon, MON_DATA_NICKNAME, text);
    StringGet_Nickname(text);
    {
        // The level stands at the right end; a name too long to share the header with it gets the narrower
        // letters, then the level loses its "Lv", and what still does not fit is cut off cleanly at the level.
        u8 level[8];
        u8 *end = StringCopy(level, sText_Lv);
        s32 nameW = GetStringWidth(FONT_SMALL_NARROW, text, 0);
        u32 font = FONT_SMALL_NARROW;
        const u8 *shown = level;
        s32 room, nameX = 5, pad = 3;

        ConvertIntToDecimalStringN(end, GetMonData(mon, MON_DATA_LEVEL), STR_CONV_MODE_LEFT_ALIGN, 3);
        w = GetStringWidth(FONT_SMALL_NARROWER, level, 0);
        room = CARD_W - 5 - 3 - w - 2;
        if (nameW > room)
        {
            font = FONT_SMALL_NARROWER;
            nameW = GetStringWidth(FONT_SMALL_NARROWER, text, 0);
            if (nameW > room)
            {
                shown = end;
                w = GetStringWidth(FONT_SMALL_NARROWER, shown, 0);
                nameX = 4;
                pad = 2;
            }
        }
        Print(win, font, x0 + nameX, y0 + 2, H_WHITE, H_EDGE, text);
        if (nameX + nameW > CARD_W - pad - w - 1)
            FillWindowPixelRect(win, c2, x0 + CARD_W - pad - w - 1, y0 + 1, w + pad, 15);
        Print(win, FONT_SMALL_NARROWER, x0 + CARD_W - pad - w, y0 + 2, H_GOLD, H_EDGE, shown);
    }

    // Body, right of the icon. First row: the gender, or the state as a tag in its color.
    {
        u32 gender = GetMonGender(mon);
        u32 stateColor;
        const u8 *state = StatusName(mon, &stateColor);

        if (state != NULL)
        {
            w = GetStringWidth(FONT_SMALL_NARROWER, state, 0);
            FillWindowPixelRect(win, stateColor, x0 + CARD_W - 6 - w, y0 + 17, w + 3, 8);
            Px(win, x0 + CARD_W - 6 - w, y0 + 17, C_CARD); Px(win, x0 + CARD_W - 4, y0 + 17, C_CARD);
            Px(win, x0 + CARD_W - 6 - w, y0 + 24, C_CARD); Px(win, x0 + CARD_W - 4, y0 + 24, C_CARD);
            Print(win, FONT_SMALL_NARROWER, x0 + CARD_W - 4 - w, y0 + 14, stateColor == C_RED_D ? C_WHITE : C_DARK, 0, state);
        }
        else if (gender == MON_MALE)
            Print(win, FONT_SMALL, x0 + CARD_W - 10, y0 + 15, C_ACCENT, 0, gText_MaleSymbol);
        else if (gender == MON_FEMALE)
            Print(win, FONT_SMALL, x0 + CARD_W - 10, y0 + 15, C_RED, 0, gText_FemaleSymbol);
    }

    // Second row: HP in numbers. The bar runs along the foot of the card, its label at the left; the part of it
    // that crosses the icon is a sprite (MakeHpSprite), the rest is drawn here.
    {
        u32 hp = GetMonData(mon, MON_DATA_HP), maxHp = GetMonData(mon, MON_DATA_MAX_HP);
        u32 fill, color, edge;
        u8 *end;

        end = ConvertIntToDecimalStringN(text, hp, STR_CONV_MODE_LEFT_ALIGN, 3);
        *end++ = CHAR_SLASH;
        ConvertIntToDecimalStringN(end, maxHp, STR_CONV_MODE_LEFT_ALIGN, 3);
        w = GetStringWidth(FONT_SMALL_NARROWER, text, 0);
        Print(win, FONT_SMALL_NARROWER, x0 + CARD_W - 3 - w, y0 + 23, C_WHITE, 0, text);

        fill = HpFill(mon, &color, &edge);
        if (hp != 0)    // a fainted one shows no bar at all
            FillWindowPixelRect(win, C_DARK, x0 + HP_SPRITE_X + 32, y0 + HP_BAR_Y, HP_BAR_W - HP_BAR_IN_SPRITE, 3);
        if (fill > HP_BAR_IN_SPRITE)
        {
            FillWindowPixelRect(win, edge, x0 + HP_SPRITE_X + 32, y0 + HP_BAR_Y, fill - HP_BAR_IN_SPRITE, 3);
            FillWindowPixelRect(win, color, x0 + HP_SPRITE_X + 32, y0 + HP_BAR_Y + 1, fill - HP_BAR_IN_SPRITE, 1);
        }
    }
    (void)species;
}

static void DrawTeam(void)
{
    u16 headPalette[16];
    u16 *map;
    u32 i, count = CalculatePlayerPartyCount();
    s32 x, y;

    for (i = 0; i < 16; i++)
        headPalette[i] = 0;
    headPalette[H_WHITE] = sBodyPalette[C_WHITE];
    headPalette[H_GOLD] = RGB(31, 27, 11);
    headPalette[H_EDGE] = sBodyPalette[C_EDGE];

    LoadSpritePaletteWithTag(sBodyPalette, TAG_HP);
    FillWindowPixelBuffer(sPause->teamWindow, PIXEL_FILL(0));
    for (i = 0; i < count && i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
        u32 species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);
        u32 personality = GetMonData(mon, MON_DATA_PERSONALITY);

        DrawCard(i, mon, headPalette);
        LoadMonIconPalettePersonality(species, personality);
        sPause->monSpecies[i] = species;
        sPause->monSprites[i] = CreateMonIcon(species, SpriteCB_MonIcon,
                                              TEAM_LEFT * 8 + TEAM_X0 + (i % TEAM_COLS) * CARD_PITCH_X + 18,
                                              TEAM_TOP * 8 + (i / TEAM_COLS) * CARD_PITCH_Y + 25, 1, personality);
        if (sPause->monSprites[i] != MAX_SPRITES)
            gSprites[sPause->monSprites[i]].oam.priority = 0;
        if (!GetMonData(mon, MON_DATA_IS_EGG))
        {
            if (GetMonData(mon, MON_DATA_HP) != 0)
                MakeHpSprite(i, mon);
            MakeTextSprite(i);
        }
    }
    LoadPalette(headPalette, BG_PLTT_ID(PAL_HEAD), PLTT_SIZE_4BPP);

    PutWindowTilemap(sPause->teamWindow);
    // The headers' rows are drawn with the header's palette.
    map = GetBgTilemapBuffer(0);
    for (i = 0; i < 2; i++)
    {
        for (y = 0; y < 2; y++)
        {
            for (x = 0; x < sTeamWindow.width; x++)
            {
                u16 *entry = &map[(TEAM_TOP + i * (CARD_PITCH_Y / 8) + y) * 32 + TEAM_LEFT + x];
                *entry = (*entry & 0x0FFF) | (PAL_HEAD << 12);
            }
        }
    }
    CopyWindowToVram(sPause->teamWindow, COPYWIN_FULL);
}

static void DrawKey(u32 win, s32 *x, const u8 *key, const u8 *label)
{
    s32 w = GetStringWidth(FONT_SMALL_NARROW, key, 0);

    FillWindowPixelRect(win, C_KEY, *x, 4, w + 5, 9);
    Px(win, *x, 4, C_DARK); Px(win, *x + w + 4, 4, C_DARK); Px(win, *x, 12, C_DARK); Px(win, *x + w + 4, 12, C_DARK);
    Print(win, FONT_SMALL_NARROW, *x + 3, 1, C_WHITE, 0, key);
    *x += w + 7;
    Print(win, FONT_SMALL_NARROW, *x, 1, C_SOFT, 0, label);
    *x += GetStringWidth(FONT_SMALL_NARROW, label, 0) + 5;
}

static void DrawBar(void)
{
    u32 win = sPause->barWindow;
    u8 text[32];
    s32 x;

    FillWindowPixelBuffer(win, PIXEL_FILL(C_DARK));
    FillWindowPixelRect(win, C_ACCENT, 0, 0, 240, 1);
    GetMapName(text, gMapHeader.regionMapSectionId, 0);
    Print(win, FONT_NARROW, 6, 0, C_WHITE, 0, text);
    x = 236 - (GetStringWidth(FONT_SMALL_NARROW, sText_Sel, 0) + GetStringWidth(FONT_SMALL_NARROW, sText_L, 0) + GetStringWidth(FONT_SMALL_NARROW, sText_B, 0)
             + GetStringWidth(FONT_SMALL_NARROW, sText_Save, 0) + GetStringWidth(FONT_SMALL_NARROW, sText_Opt, 0) + GetStringWidth(FONT_SMALL_NARROW, sText_Close, 0)
             + 3 * 7 + 2 * 5);
    DrawKey(win, &x, sText_Sel, sText_Save);
    DrawKey(win, &x, sText_L, sText_Opt);
    DrawKey(win, &x, sText_B, sText_Close);
    PutWindowTilemap(win);
    CopyWindowToVram(win, COPYWIN_FULL);
}

static const u8 *OptionName(u32 option)
{
    return option == KPAUSE_PLAYER ? gSaveBlock2Ptr->playerName : sOptionNames[option];
}

// A line about the chosen option; empty for those with nothing to say.
static void OptionInfo(u32 option, u8 *dest)
{
    u32 i, n = 0;

    dest[0] = EOS;
    switch (option)
    {
    case KPAUSE_POKEDEX:
        dest = StringCopy(dest, sText_Seen);
        ConvertIntToDecimalStringN(dest, IsNationalPokedexEnabled() ? GetNationalPokedexCount(FLAG_GET_SEEN) : GetHoennPokedexCount(FLAG_GET_SEEN), STR_CONV_MODE_LEFT_ALIGN, 4);
        break;
    case KPAUSE_POKEMON:
        dest = ConvertIntToDecimalStringN(dest, CalculatePlayerPartyCount(), STR_CONV_MODE_LEFT_ALIGN, 1);
        StringCopy(dest, sText_InTeam);
        break;
    case KPAUSE_BAG:
        for (i = 0; i < POCKETS_COUNT; i++)
        {
            u32 j;
            for (j = 0; j < gBagPockets[i].capacity; j++)
            {
                if (GetBagItemId(i, j) != ITEM_NONE)
                    n++;
            }
        }
        dest = ConvertIntToDecimalStringN(dest, n, STR_CONV_MODE_LEFT_ALIGN, 3);
        StringCopy(dest, sText_Items);
        break;
    case KPAUSE_PLAYER:
        for (i = 0; i < NUM_BADGES; i++)
        {
            if (FlagGet(FLAG_BADGE01_GET + i))
                n++;
        }
        dest = ConvertIntToDecimalStringN(dest, n, STR_CONV_MODE_LEFT_ALIGN, 1);
        StringCopy(dest, sText_Badges);
        break;
    }
}

static u32 OptionAt(s32 index)
{
    s32 n = sPause->count;

    return sPause->options[((index % n) + n) % n];
}

// How far option `i` is from the middle, in cards (8.8), by the shorter way round.
static s32 OffsetOf(u32 i)
{
    s32 n8 = sPause->count << 8;
    s32 o = (s32)(i << 8) - sPause->pos;

    return ((o % n8) + n8 + n8 / 2) % n8 - n8 / 2;
}

// The card of an option that far from the middle: where it is in the carousel's window and how big.
static void CardAt(s32 o, s32 *x, s32 *y, s32 *w, s32 *h)
{
    s32 a = o < 0 ? -o : o;

    if (a > 0x100)
        a = 0x100;
    *w = CARO_W_CHOSEN - (((CARO_W_CHOSEN - CARO_W_SIDE) * a) >> 8);
    *h = CARO_H_CHOSEN - (((CARO_H_CHOSEN - CARO_H_SIDE) * a) >> 8);
    *x = 120 + ((o * CARO_PITCH) >> 8) - *w / 2;
    *y = 20 - *h / 2;
}

static void HLine(u32 win, s32 x0, s32 x1, s32 y, u32 color)
{
    if (x0 < 0)
        x0 = 0;
    if (x1 > 239)
        x1 = 239;
    if (x1 >= x0)
        FillWindowPixelRect(win, color, x0, y, x1 - x0 + 1, 1);
}

static void DrawOptionCard(u32 win, u32 option, s32 o)
{
    bool32 chosen = (o < 0 ? -o : o) < 0x80;
    u32 fill = chosen ? K_LIT : K_CARD, edge = chosen ? K_LIT_EDGE : K_EDGE;
    s32 x, y, w, h, row, tx;
    u8 text[32];

    CardAt(o, &x, &y, &w, &h);
    if (x > 239 || x + w < 0)
        return;
    // A card with its upper right corner cut off; the left edge is the one that cuts the icon.
    for (row = 0; row < h; row++)
    {
        s32 right = x + w - 1 - (row < 8 ? 8 - row : 0);

        if (row == 0 || row == h - 1)
            HLine(win, x, right, y + row, edge);
        else
        {
            HLine(win, x, right, y + row, chosen && row < 10 ? K_BAND : fill);
            Px(win, x, y + row, edge);
            Px(win, right, y + row, edge);
            if (row < 8)
                Px(win, right - 1, y + row, edge);
        }
    }
    if (chosen)
    {
        tx = x + 48;
        if (tx >= 0 && tx < 200)
        {
            Print(win, FONT_NARROW, tx, y + 3, K_WHITE, K_SHADOW, OptionName(option));
            OptionInfo(option, text);
            Print(win, FONT_SMALL_NARROW, tx, y + 18, K_INFO, K_SHADOW, text);
        }
    }
    else
    {
        tx = x + 38;
        if (tx >= 0 && tx < 200)
            Print(win, FONT_SMALL_NARROW, tx, y + h / 2 - 8, K_SOFT, 0, OptionName(option));
    }
}

static void DrawCarousel(void)
{
    u32 win = sPause->caroWindow;
    u32 i, pass;

    FillWindowPixelBuffer(win, PIXEL_FILL(0));
    for (pass = 0; pass < 2; pass++)        // the chosen one last, over its neighbors
    {
        for (i = 0; i < sPause->count; i++)
        {
            s32 o = OffsetOf(i);
            bool32 chosen = (o < 0 ? -o : o) < 0x80;

            if (chosen == pass)
                DrawOptionCard(win, sPause->options[i], o);
        }
    }
    if (sPause->pos == sPause->target && sPause->count > 1)
    {
        // At rest: an arrow at each side of the chosen card.
        for (i = 0; i < 5; i++)
        {
            HLine(win, 55 - i, 55, 20 - (4 - i), K_LIT_EDGE); HLine(win, 55 - i, 55, 20 + (4 - i), K_LIT_EDGE);
            HLine(win, 185, 185 + i, 20 - (4 - i), K_LIT_EDGE); HLine(win, 185, 185 + i, 20 + (4 - i), K_LIT_EDGE);
        }
    }
    CopyWindowToVram(win, COPYWIN_GFX);
}

// ---------------------------------------------------------------------------------------------------------------
// The options' icons
// ---------------------------------------------------------------------------------------------------------------

// Each icon stands at its card's left edge, a quarter bigger on the chosen card.
static void PlaceWheel(void)
{
    u32 i;

    for (i = 0; i < sPause->count; i++)
    {
        struct Sprite *sprite;
        s32 o, far, near, scale, matrix, x, y, w, h;

        if (sPause->sprites[i] == MAX_SPRITES)
            continue;
        sprite = &gSprites[sPause->sprites[i]];
        o = OffsetOf(i);
        far = o < 0 ? -o : o;
        CardAt(o, &x, &y, &w, &h);
        if (x > 240 || x < -48)
        {
            sprite->invisible = TRUE;
            continue;
        }
        sprite->invisible = FALSE;
        near = far > 0x100 ? 0x100 : far;
        scale = 0x140 - ((0x40 * near) >> 8);
        sprite->x = x + ((16 * scale) >> 8);
        sprite->y = CARO_TOP + y + h / 2;
        matrix = 0x10000 / scale;
        SetOamMatrix(sprite->oam.matrixNum, matrix, 0, 0, matrix);
        if (far < 0x80)
        {
            sprite->oam.tileNum = sprite->data[0] + 16;
            sprite->oam.paletteNum = sPause->palettes[1];
            sprite->oam.objMode = ST_OAM_OBJ_NORMAL;
        }
        else
        {
            sprite->oam.tileNum = sprite->data[0];
            sprite->oam.paletteNum = sPause->palettes[0];
            sprite->oam.objMode = sPause->blending ? ST_OAM_OBJ_BLEND : ST_OAM_OBJ_NORMAL;
        }
    }
}

static void MakeWheel(void)
{
    struct SpriteTemplate template =
    {
        .paletteTag = TAG_WHEEL,
        .oam = &sWheelOam,
        .anims = gDummySpriteAnimTable,
        .images = NULL,
        .affineAnims = gDummySpriteAffineAnimTable,
        .callback = SpriteCallbackDummy,
    };
    struct SpritePalette palette;
    u32 i;

    palette.data = sIconPal_Plain;
    palette.tag = TAG_WHEEL;
    sPause->palettes[0] = LoadSpritePalette(&palette);
    palette.data = sIconPal_Chosen;
    palette.tag = TAG_WHEEL + 1;
    sPause->palettes[1] = LoadSpritePalette(&palette);

    for (i = 0; i < sPause->count; i++)
    {
        struct SpriteSheet sheet = { (const u8 *)sIconGfx[sPause->options[i]], 32 * 64 / 2, TAG_WHEEL + sPause->options[i] };
        u32 id;

        sPause->sprites[i] = MAX_SPRITES;
        if (LoadSpriteSheet(&sheet) == 0)
            continue;
        template.tileTag = sheet.tag;
        id = CreateSprite(&template, -64, CARO_TOP + 20, 0);
        if (id == MAX_SPRITES)
            continue;
        sPause->sprites[i] = id;
        gSprites[id].data[0] = gSprites[id].oam.tileNum;
    }
    PlaceWheel();
}

// ---------------------------------------------------------------------------------------------------------------
// The map's light
// ---------------------------------------------------------------------------------------------------------------

// Every palette at `all` sixteenths of what it was; the map's at `map` sixteenths of that.
static void ApplyLevels(u32 map, u32 all)
{
    u32 pal, i;

    for (pal = 0; pal < 32; pal++)
    {
        u32 level = (sPause->dimMask & (1 << pal)) ? (map * all) >> 4 : all;
        const u16 *src = &sSaved[pal * 16];
        u16 *dst = &gPlttBufferFaded[pal * 16];

        if (level >= 16)
        {
            for (i = 0; i < 16; i++)
                dst[i] = src[i];
            continue;
        }
        for (i = 0; i < 16; i++)
        {
            u32 c = src[i];
            dst[i] = RGB(GET_R(c) * level >> 4, GET_G(c) * level >> 4, GET_B(c) * level >> 4);
        }
    }
}

static bool32 KeepPalettes(void)
{
    u32 i;

    if (sSaved != NULL)
        return TRUE;
    sSaved = Alloc(PLTT_SIZE);
    if (sSaved == NULL)
        return FALSE;
    CpuCopy16(gPlttBufferFaded, sSaved, PLTT_SIZE);
    // The map's palettes: the backgrounds' but the menu's own, and the sprites' but the menu's own.
    sPause->dimMask = 0x1FFF;       // the tilesets' thirteen
    for (i = 0; i < 16; i++)
    {
        u32 tag = GetSpritePaletteTagByPaletteNum(i);

        if (tag != TAG_WHEEL && tag != TAG_WHEEL + 1 && tag != TAG_HP && !(tag >= POKE_ICON_BASE_PAL_TAG && tag < POKE_ICON_BASE_PAL_TAG + 6))
            sPause->dimMask |= 1 << (16 + i);
    }
    return TRUE;
}

static void Task_KuroniaPause(u8 taskId)
{
    s32 d;

    if (sPause == NULL || !sPause->open)
    {
        DestroyTask(taskId);
        return;
    }
    // The map goes dark once nothing else is fading it.
    if (sPause->fadeStep == 0 && sPause->dimStep < DIM_STEPS && !gPaletteFade.active
     && gWeatherPtr->palProcessingState == WEATHER_PAL_STATE_IDLE && KeepPalettes())
    {
        sPause->dimStep++;
        sPause->dimmed = TRUE;
        ApplyLevels(16 - (16 - DIM_LEVEL) * sPause->dimStep / DIM_STEPS, 16);
    }
    // The carousel slides toward the chosen option, slowing as it arrives.
    d = sPause->target - sPause->pos;
    if (d != 0)
    {
        s32 step = d / 3;

        if (step == 0)
            step = d > 0 ? (d > 8 ? 8 : d) : (d < -8 ? -8 : d);
        sPause->pos += step;
    }
    PlaceWheel();
    if (d != 0 || sPause->moving)
    {
        sPause->moving = d != 0 && sPause->pos != sPause->target;
        DrawCarousel();
    }
}

// ---------------------------------------------------------------------------------------------------------------
// Opening, closing, input
// ---------------------------------------------------------------------------------------------------------------

void KuroniaPause_Open(const u8 *options, u32 count)
{
    u32 i;

    if (sPause != NULL && sPause->open)
        return;
    if (sPause == NULL)
        sPause = AllocZeroed(sizeof(*sPause));
    if (sPause == NULL || count == 0)
        return;
    memset(sPause, 0, sizeof(*sPause));
    if (count > KPAUSE_OPTION_COUNT)
        count = KPAUSE_OPTION_COUNT;
    sPause->count = count;
    for (i = 0; i < count; i++)
        sPause->options[i] = options[i];
    for (i = 0; i < PARTY_SIZE; i++)
        sPause->monSprites[i] = sPause->hpSprites[i] = sPause->textSprites[i] = MAX_SPRITES;
    if (sRemembered >= count)
        sRemembered = 0;
    sPause->pos = sPause->target = sRemembered << 8;
    sPause->open = TRUE;
    gKuroniaLightHidden = TRUE;
    // With a clear sky the map's blend is only its shadows', so its weights can be borrowed to show the neighbors
    // half seen through.
    if ((GetCurrentWeather() == WEATHER_NONE || GetCurrentWeather() == WEATHER_SUNNY)
     && (GetGpuReg(REG_OFFSET_BLDCNT) & BLDCNT_EFFECT_DARKEN) == BLDCNT_EFFECT_BLEND)
    {
        sPause->blending = TRUE;
        sPause->bldAlpha = GetGpuReg(REG_OFFSET_BLDALPHA);
        SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(12, 4));
    }

    LoadPalette(sBodyPalette, BG_PLTT_ID(PAL_BODY), PLTT_SIZE_4BPP);
    LoadPalette(sCaroPalette, BG_PLTT_ID(PAL_CARO), PLTT_SIZE_4BPP);
    sPause->teamWindow = AddWindow(&sTeamWindow);
    sPause->caroWindow = AddWindow(&sCaroWindow);
    sPause->barWindow = AddWindow(&sBarWindow);
    MakeWheel();
    DrawTeam();
    PutWindowTilemap(sPause->caroWindow);
    DrawCarousel();
    CopyWindowToVram(sPause->caroWindow, COPYWIN_FULL);
    DrawBar();
    sPause->taskId = CreateTask(Task_KuroniaPause, 0x51);
}

static void Release(void)
{
    if (sPause != NULL && sPause->blending)
        SetGpuReg(REG_OFFSET_BLDALPHA, sPause->bldAlpha);
    if (sSaved != NULL)
    {
        Free(sSaved);
        sSaved = NULL;
    }
    if (sPause != NULL)
    {
        Free(sPause);
        sPause = NULL;
    }
    gKuroniaLightHidden = FALSE;
}

void KuroniaPause_Close(void)
{
    u32 i;

    if (sPause == NULL || !sPause->open)
        return;
    sRemembered = (((sPause->target >> 8) % sPause->count) + sPause->count) % sPause->count;
    for (i = 0; i < sPause->count; i++)
    {
        if (sPause->sprites[i] != MAX_SPRITES)
        {
            FreeSpriteOamMatrix(&gSprites[sPause->sprites[i]]);
            DestroySprite(&gSprites[sPause->sprites[i]]);
        }
        FreeSpriteTilesByTag(TAG_WHEEL + sPause->options[i]);
    }
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (sPause->monSprites[i] != MAX_SPRITES)
        {
            FreeAndDestroyMonIconSprite(&gSprites[sPause->monSprites[i]]);
            SafeFreeMonIconPalette(sPause->monSpecies[i]);
        }
        if (sPause->hpSprites[i] != MAX_SPRITES)
            DestroySprite(&gSprites[sPause->hpSprites[i]]);
        if (sPause->textSprites[i] != MAX_SPRITES)
            DestroySprite(&gSprites[sPause->textSprites[i]]);
        FreeSpriteTilesByTag(TAG_HP + i);
        FreeSpriteTilesByTag(TAG_HP + 8 + i);
    }
    if (sPause->dimmed)
        ApplyLevels(16, 16);
    FreeSpritePaletteByTag(TAG_WHEEL);
    FreeSpritePaletteByTag(TAG_WHEEL + 1);
    FreeSpritePaletteByTag(TAG_HP);

    ClearWindowTilemap(sPause->teamWindow);
    ClearWindowTilemap(sPause->caroWindow);
    ClearWindowTilemap(sPause->barWindow);
    RemoveWindow(sPause->barWindow);
    RemoveWindow(sPause->caroWindow);
    RemoveWindow(sPause->teamWindow);
    ScheduleBgCopyTilemapToVram(0);
    LoadMessageBoxAndBorderGfx();
    if (FuncIsActiveTask(Task_KuroniaPause))
        DestroyTask(sPause->taskId);
    Release();
}

u32 KuroniaPause_Input(void)
{
    if (sPause == NULL || !sPause->open)
        return KPAUSE_INPUT_CLOSE;
    if (JOY_NEW(DPAD_LEFT | DPAD_UP))
    {
        PlaySE(SE_SELECT);
        sPause->target -= 0x100;
    }
    else if (JOY_NEW(DPAD_RIGHT | DPAD_DOWN))
    {
        PlaySE(SE_SELECT);
        sPause->target += 0x100;
    }
    if (JOY_NEW(L_BUTTON))
        return KPAUSE_INPUT_OPTIONS;
    if (JOY_NEW(A_BUTTON))
        return KPAUSE_INPUT_CHOSE;
    if (JOY_NEW(SELECT_BUTTON))
        return KPAUSE_INPUT_SAVE;
    if (JOY_NEW(B_BUTTON | START_BUTTON))
        return KPAUSE_INPUT_CLOSE;
    return KPAUSE_INPUT_NONE;
}

u32 KuroniaPause_Chosen(void)
{
    if (sPause == NULL)
        return KPAUSE_BAG;
    return OptionAt(sPause->target >> 8);
}

// Everything goes to black, the menu with it; the screen that follows sets up its own. The windows' buffers are
// freed by that screen's way out of the map, and the sprites by its start.
bool32 KuroniaPause_FadeOut(void)
{
    if (sPause == NULL || !sPause->open)
        return TRUE;
    if (!KeepPalettes())
        sPause->fadeStep = FADE_STEPS;
    else
    {
        sPause->fadeStep++;
        ApplyLevels(sPause->dimmed ? 16 - (16 - DIM_LEVEL) * sPause->dimStep / DIM_STEPS : 16, 16 - 16 * sPause->fadeStep / FADE_STEPS);
    }
    if (sPause->fadeStep < FADE_STEPS)
        return FALSE;
    CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
    sRemembered = (((sPause->target >> 8) % sPause->count) + sPause->count) % sPause->count;
    if (FuncIsActiveTask(Task_KuroniaPause))
        DestroyTask(sPause->taskId);
    Release();
    return TRUE;
}
