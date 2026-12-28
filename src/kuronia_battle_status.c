#include "global.h"
#include "battle.h"
#include "battle_controllers.h"
#include "battle_interface.h"
#include "bg.h"
#include "gpu_regs.h"
#include "item.h"
#include "kuronia_battle_status.h"
#include "kuronia_gfx.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "text.h"
#include "type_icons.h"
#include "window.h"
#include "constants/battle.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "data/kuronia_status.h"

// Tessera's battle status menu (addons/tessera_pokebw2/battle/scene/status_menu.tscn), fitted to this screen.
// It is drawn over the battle on the text layer's third page (the move menu's; that menu redraws itself whenever
// it opens), while the scene behind is darkened: a dark panel with a white line above and below, a head (icon,
// name, gender, level, type labels, HP, status mark), and under it either the stages of the seven stats as six
// marks each with the ability and the held item, or the active effects. The band shows the keys.
//
// Three windows are made while it is open and removed when it closes. Their tiles are the move menu's.
#define PAGE_ROW        40                  // the page's first tile row on the text layer
#define PAGE_Y          320
#define PANEL_PAL       10
#define EDGE_TILE       0x3F0               // four tiles: the panel's upper line, the panel, the bar's line and the bar

#define HEAD_TOP        8                   // the head's window: tile rows 1 to 5
#define BODY_TOP        56                  // the body's window: tile rows 7 to 15
#define ROWS_TOP        57                  // the five rows of 14 pixels start here

enum { C_NONE, C_WHITE, C_INK, C_PANEL, C_ROW, C_YELLOW, C_GREY, C_RED, C_BLUE, C_HP, C_HP_EMPTY, C_TYPE1, C_TYPE1_DARK, C_TYPE2, C_TYPE2_DARK, C_STATUS };

static const struct WindowTemplate sHeadWindow = {.bg = 0, .tilemapLeft = 0, .tilemapTop = PAGE_ROW + 1, .width = 30, .height = 5, .paletteNum = PANEL_PAL, .baseBlock = 0x10C};
static const struct WindowTemplate sBodyWindow = {.bg = 0, .tilemapLeft = 0, .tilemapTop = PAGE_ROW + 7, .width = 30, .height = 9, .paletteNum = PANEL_PAL, .baseBlock = 0x23C};
static const struct WindowTemplate sKeysWindow = {.bg = 0, .tilemapLeft = 2, .tilemapTop = PAGE_ROW + 18, .width = 28, .height = 2, .paletteNum = PANEL_PAL, .baseBlock = 0x34A};

static const u8 sWhite[] = {0, C_WHITE, C_INK};
static const u8 sYellow[] = {0, C_YELLOW, C_INK};

EWRAM_DATA bool8 gKuroniaStatusOpen = FALSE;
EWRAM_DATA u8 gKuroniaStatusIconSprite = 0;
static EWRAM_DATA u8 sHead = 0;
static EWRAM_DATA u8 sBody = 0;
static EWRAM_DATA u8 sKeys = 0;
static EWRAM_DATA u8 sBattlers[MAX_BATTLERS_COUNT] = {0};
static EWRAM_DATA u8 sCount = 0;
static EWRAM_DATA u8 sIndex = 0;
static EWRAM_DATA bool8 sEffects = FALSE;
static EWRAM_DATA u16 sIconSpecies = 0;
static EWRAM_DATA u8 sAbilityShown[NUM_BATTLE_SIDES] = {0};     // by place in the party

void KuroniaStatus_BattleStart(void)
{
    sAbilityShown[0] = sAbilityShown[1] = 0;
    gKuroniaStatusOpen = FALSE;
    gKuroniaStatusIconSprite = MAX_SPRITES;
}

void KuroniaStatus_NoteAbilityShown(enum BattlerId battler)
{
    if (battler < MAX_BATTLERS_COUNT)
        sAbilityShown[GetBattlerSide(battler)] |= 1u << gBattlerPartyIndexes[battler];
}

// A pixel of a window's own picture.
static void Put(u32 window, s32 x, s32 y, u32 color)
{
    u32 width = GetWindowAttribute(window, WINDOW_WIDTH), height = GetWindowAttribute(window, WINDOW_HEIGHT);
    u8 *byte;

    if (x < 0 || y < 0 || x >= (s32)width * 8 || y >= (s32)height * 8)
        return;
    byte = (u8 *)GetWindowAttribute(window, WINDOW_TILE_DATA) + ((y >> 3) * width + (x >> 3)) * 32 + (y & 7) * 4 + ((x & 7) >> 1);
    if (x & 1)
        *byte = (*byte & 0x0F) | (color << 4);
    else
        *byte = (*byte & 0xF0) | color;
}

// A small picture of palette numbers; `remap` changes one number for another (a type label's colors).
static void Picture(u32 window, const u8 *pixels, u32 w, u32 h, s32 x, s32 y, u32 from1, u32 to1, u32 from2, u32 to2)
{
    u32 i, j;

    for (j = 0; j < h; j++)
    {
        for (i = 0; i < w; i++)
        {
            u32 v = pixels[j * w + i];
            if (v == 0)
                continue;
            if (v == from1)
                v = to1;
            else if (v == from2)
                v = to2;
            Put(window, x + i, y + j, v);
        }
    }
}

static u32 Print(u32 window, u32 fontId, s32 x, s32 y, const u8 *colors, const u8 *text)
{
    AddTextPrinterParameterized4(window, fontId, x, y, 0, 0, colors, TEXT_SKIP_DRAW, text);
    return GetStringWidth(fontId, text, 0);
}

// A stat's stage as six marks: a triangle pointing up for each stage gained, one pointing down for each lost, a
// dot for the rest.
static void Marks(s32 x, s32 y, s32 value)
{
    s32 i, row, count = value < 0 ? -value : value;

    for (i = 0; i < 6; i++)
    {
        s32 center = x + 9 * i + 4;
        if (i >= count)
        {
            FillWindowPixelRect(sBody, C_WHITE, center - 1, y + 3, 2, 2);
            continue;
        }
        for (row = 0; row < 4; row++)
        {
            s32 half = value > 0 ? row : 3 - row;
            FillWindowPixelRect(sBody, value > 0 ? C_RED : C_BLUE, center - half - 1, y + 2 + row, half * 2 + 2, 1);
        }
    }
}

static const u8 *StatusShortName(u32 mark)
{
    static const u8 *const sNames[] = {COMPOUND_STRING("BRN"), COMPOUND_STRING("FRZ"), COMPOUND_STRING("PAR"), COMPOUND_STRING("PSN"),
                                       COMPOUND_STRING("SLP"), COMPOUND_STRING("TOX"), COMPOUND_STRING("FNT")};
    return sNames[mark];
}

// A status' mark (see sKuroniaStatusMarks), or -1.
static s32 MarkOfStatus(u32 status)
{
    if (status & STATUS1_BURN)
        return 0;
    if (status & (STATUS1_FREEZE | STATUS1_FROSTBITE))
        return 1;
    if (status & STATUS1_PARALYSIS)
        return 2;
    if (status & STATUS1_TOXIC_POISON)
        return 5;
    if (status & STATUS1_POISON)
        return 3;
    if (status & STATUS1_SLEEP)
        return 4;
    return -1;
}

static s32 StatusMarkOf(enum BattlerId battler)
{
    return gBattleMons[battler].hp == 0 ? 6 : MarkOfStatus(gBattleMons[battler].status1);
}

// For the HP boxes: the picture of a status' mark (32 pixels a row, of which 1 to 19 of the first six rows are the
// mark), or NULL without a status. A box has a single color to spare for it: `color`, for all but the letters, which
// are the pixels of value `letter`.
const u8 *KuroniaStatus_Mark(u32 status, u16 *color, u32 *letter)
{
    static const u16 sPlateColors[] = {RGB(25, 5, 3), RGB(1, 14, 25), RGB(25, 16, 0), RGB(21, 6, 21), RGB(14, 14, 14), RGB(14, 2, 18)};
    s32 mark = MarkOfStatus(status);

    if (mark < 0)
        return NULL;
    *color = sPlateColors[mark];
    *letter = mark == 5 ? 15 : 1;       // the bad poison's letters are not white in Tessera's
    return sKuroniaStatusMarks[mark];
}

static void DestroyIcon(void)
{
    if (gKuroniaStatusIconSprite < MAX_SPRITES)
    {
        FreeAndDestroyMonIconSprite(&gSprites[gKuroniaStatusIconSprite]);
        FreeMonIconPalette(sIconSpecies);
    }
    gKuroniaStatusIconSprite = MAX_SPRITES;
}

static void DrawKeys(void)
{
    static const struct KuroniaKeyColors sColors = {C_GREY, C_WHITE, TEXT_COLOR_TRANSPARENT};
    s32 right = KBAR_RIGHT - 16;        // the window begins at x 16

    KuroniaBar(sKeys, C_INK, C_BLUE);
    right = KuroniaKeyRight(sKeys, right, KBAR_KEY_Y, &sColors, gKKeyText_B, gKKeyText_Back);
    KuroniaKeyRight(sKeys, right, KBAR_KEY_Y, &sColors, gKKeyText_A, sEffects ? gKKeyText_Stats : gKKeyText_Effects);
    CopyWindowToVram(sKeys, COPYWIN_FULL);
}

static void DrawBattler(void)
{
    static const u8 *const sStats[] = {COMPOUND_STRING("Attack"), COMPOUND_STRING("Defense"), COMPOUND_STRING("Sp. Atk"), COMPOUND_STRING("Sp. Def"),
                                       COMPOUND_STRING("Speed"), COMPOUND_STRING("Accuracy"), COMPOUND_STRING("Evasion")};
    static const u8 sStages[] = {STAT_ATK, STAT_DEF, STAT_SPATK, STAT_SPDEF, STAT_SPEED, STAT_ACC, STAT_EVASION};
    enum BattlerId battler = sBattlers[sIndex];
    bool32 own = IsOnPlayerSide(battler);
    struct Pokemon *mon = GetBattlerMon(battler), *illusion = GetIllusionMonPtr(battler);
    enum Species species;
    enum Type types[2];
    u16 colors[16] = {0};
    u8 text[32], *end;
    u32 i, gender, hp = gBattleMons[battler].hp, maxHp = max(gBattleMons[battler].maxHP, 1), count, fill;
    s32 x, mark = StatusMarkOf(battler);

    if (illusion != NULL)
        mon = illusion;
    species = GetMonData(mon, MON_DATA_SPECIES);
    gender = GetMonGender(mon);
    types[0] = GetMonPublicType(battler, 0);
    types[1] = GetMonPublicType(battler, 1);
    count = (types[1] != types[0] && types[1] < NUMBER_OF_MON_TYPES && sKuroniaTypeLabelColors[types[1]][0] != 0) ? 2 : 1;
    if (types[0] >= NUMBER_OF_MON_TYPES)
        types[0] = TYPE_NORMAL;

    // the palette
    colors[C_WHITE] = RGB(31, 31, 31);
    colors[C_INK] = KBAR_BACK;
    colors[C_PANEL] = RGB(2, 2, 3);
    colors[C_ROW] = RGB(4, 4, 5);
    colors[C_YELLOW] = RGB(31, 29, 6);
    colors[C_GREY] = KBAR_GREY;
    colors[C_RED] = RGB(29, 6, 14);
    colors[C_BLUE] = KBAR_LINE;
    colors[C_HP] = hp * 2 > maxHp ? RGB(0, 31, 9) : hp * 5 > maxHp ? RGB(30, 22, 0) : RGB(31, 6, 8);
    colors[C_HP_EMPTY] = RGB(5, 5, 5);
    colors[C_TYPE1] = sKuroniaTypeLabelColors[types[0]][0];
    colors[C_TYPE1_DARK] = sKuroniaTypeLabelColors[types[0]][1];
    if (count == 2)
    {
        colors[C_TYPE2] = sKuroniaTypeLabelColors[types[1]][0];
        colors[C_TYPE2_DARK] = sKuroniaTypeLabelColors[types[1]][1];
    }
    if (mark >= 0)
        colors[C_STATUS] = sKuroniaStatusMarkColors[mark];
    LoadPalette(colors, BG_PLTT_ID(PANEL_PAL), sizeof(colors));

    // the head
    FillWindowPixelBuffer(sHead, PIXEL_FILL(C_PANEL));
    GetMonData(mon, MON_DATA_NICKNAME, text);
    StringGet_Nickname(text);
    x = 42;
    x += Print(sHead, GetFontIdToFit(text, FONT_NORMAL, 0, 60), x, 0, sWhite, text) + 3;
    if (gender == MON_MALE || gender == MON_FEMALE)
    {
        Picture(sHead, sKuroniaStatusGender[gender == MON_FEMALE], 8, 10, x, 3, 0, 0, 0, 0);
        x += 10;
    }
    x += 4;
    x += Print(sHead, FONT_SMALL, x, 3, sYellow, COMPOUND_STRING("Lv.")) + 2;
    ConvertIntToDecimalStringN(text, gBattleMons[battler].level, STR_CONV_MODE_LEFT_ALIGN, 3);
    Print(sHead, FONT_NORMAL, x, 0, sWhite, text);
    x = 236 - 33 * count;
    Picture(sHead, sKuroniaTypeLabels[types[0]], 32, 12, x, 2, 2, C_TYPE1, 3, C_TYPE1_DARK);
    if (count == 2)
        Picture(sHead, sKuroniaTypeLabels[types[1]], 32, 12, x + 33, 2, 2, C_TYPE2, 3, C_TYPE2_DARK);

    Print(sHead, FONT_SMALL, 42, 18, sYellow, COMPOUND_STRING("HP"));
    Picture(sHead, sKuroniaStatusGauge, 50, 5, 58, 22, 0, 0, 0, 0);
    fill = hp * 48 / maxHp;
    if (fill == 0 && hp != 0)
        fill = 1;
    FillWindowPixelRect(sHead, C_HP_EMPTY, 59, 23, 48, 3);
    FillWindowPixelRect(sHead, C_HP, 59, 23, fill, 3);
    if (own)
    {
        end = ConvertIntToDecimalStringN(text, hp, STR_CONV_MODE_LEFT_ALIGN, 4);
        *end++ = CHAR_SLASH;
        ConvertIntToDecimalStringN(end, maxHp, STR_CONV_MODE_LEFT_ALIGN, 4);
        Print(sHead, FONT_NORMAL, 112, 15, sWhite, text);
    }
    if (mark >= 0)
        Picture(sHead, sKuroniaStatusMarks[mark], 32, 8, 176, 19, 0, 0, 0, 0);

    // the body
    FillWindowPixelBuffer(sBody, PIXEL_FILL(C_PANEL));
    if (!sEffects)
    {
        for (i = 0; i < 5; i++)
        {
            s32 top = ROWS_TOP - BODY_TOP + i * 14;
            if ((i & 1) == 0)
                FillWindowPixelRect(sBody, C_ROW, 0, top, 240, 14);
            Print(sBody, FONT_NORMAL, 6, top - 1, sWhite, sStats[i]);
            Marks(62, top + 2, gBattleMons[battler].statStages[sStages[i]] - DEFAULT_STAT_STAGE);
        }
        for (i = 0; i < 2; i++)
        {
            s32 top = ROWS_TOP - BODY_TOP + i * 14;
            Print(sBody, FONT_NORMAL, 124, top - 1, sWhite, sStats[5 + i]);
            Marks(182, top + 2, gBattleMons[battler].statStages[sStages[5 + i]] - DEFAULT_STAT_STAGE);
        }
        // the ability and the held item: the player's own; a foe's ability once the battle has shown it
        if (own || (sAbilityShown[GetBattlerSide(battler)] & (1u << gBattlerPartyIndexes[battler])))
            StringCopy(text, gAbilitiesInfo[gBattleMons[battler].ability].name);
        else
            StringCopy(text, COMPOUND_STRING("???"));
        Print(sBody, GetFontIdToFit(text, FONT_NORMAL, 0, 110), 124, ROWS_TOP - BODY_TOP + 2 * 14 - 1, sWhite, text);
        if (!own)
            StringCopy(text, COMPOUND_STRING("???"));
        else if (gBattleMons[battler].item == ITEM_NONE)
            StringCopy(text, COMPOUND_STRING("No item"));
        else
            StringCopy(text, GetItemName(gBattleMons[battler].item));
        Print(sBody, GetFontIdToFit(text, FONT_NORMAL, 0, 110), 124, ROWS_TOP - BODY_TOP + 3 * 14 - 1, sWhite, text);
    }
    else
    {
        static const u8 *const sTerrains[] =
        {
            [B_TERRAIN_GRASSY] = COMPOUND_STRING("Grassy Terrain"), [B_TERRAIN_MISTY] = COMPOUND_STRING("Misty Terrain"),
            [B_TERRAIN_ELECTRIC] = COMPOUND_STRING("Electric Terrain"), [B_TERRAIN_PSYCHIC] = COMPOUND_STRING("Psychic Terrain"),
        };
        const u8 *lines[5];
        u32 n = 0;
        s32 top = ROWS_TOP - BODY_TOP;

        FillWindowPixelRect(sBody, C_ROW, 0, top, 240, 14);
        Print(sBody, FONT_NORMAL, 6, top - 1, sYellow, COMPOUND_STRING("Active effects"));
        if (mark >= 0)
        {
            end = StringCopy(text, COMPOUND_STRING("Status: "));
            StringCopy(end, StatusShortName(mark));
            lines[n++] = text;
        }
        if (gBattleWeather & B_WEATHER_RAIN)
            lines[n++] = COMPOUND_STRING("Rain");
        else if (gBattleWeather & B_WEATHER_SUN)
            lines[n++] = COMPOUND_STRING("Harsh sunlight");
        else if (gBattleWeather & B_WEATHER_SANDSTORM)
            lines[n++] = COMPOUND_STRING("Sandstorm");
        else if (gBattleWeather & B_WEATHER_HAIL)
            lines[n++] = COMPOUND_STRING("Hail");
        else if (gBattleWeather & B_WEATHER_SNOW)
            lines[n++] = COMPOUND_STRING("Snow");
        else if (gBattleWeather & B_WEATHER_FOG)
            lines[n++] = COMPOUND_STRING("Fog");
        else if (gBattleWeather & B_WEATHER_STRONG_WINDS)
            lines[n++] = COMPOUND_STRING("Strong winds");
        if (gFieldTimers.terrain > B_TERRAIN_NONE && gFieldTimers.terrain < B_TERRAIN_COUNT)
            lines[n++] = sTerrains[gFieldTimers.terrain];
        if (gFieldStatuses & STATUS_FIELD_TRICK_ROOM)
            lines[n++] = COMPOUND_STRING("Trick Room");
        if (n == 0)
            lines[n++] = COMPOUND_STRING("None");
        for (i = 0; i < n && i < 4; i++)
            Print(sBody, FONT_NORMAL, 6, top + 14 + i * 14, sWhite, lines[i]);
    }
    CopyWindowToVram(sHead, COPYWIN_FULL);
    CopyWindowToVram(sBody, COPYWIN_FULL);

    // the icon: a sprite over the panel
    DestroyIcon();
    sIconSpecies = species;
    LoadMonIconPalette(species);
    gKuroniaStatusIconSprite = CreateMonIcon(species, SpriteCallbackDummy, 22, 28, 0, GetMonData(mon, MON_DATA_PERSONALITY));
    if (gKuroniaStatusIconSprite < MAX_SPRITES)
        gSprites[gKuroniaStatusIconSprite].oam.priority = 0;
    DrawKeys();
}

bool32 KuroniaStatus_Open(enum BattlerId battler)
{
    static const u32 sEdgeTiles[4][8] =
    {
        {0, 0, 0, 0, 0, 0, 0x11111111, 0x33333333},
        {0x33333333, 0x33333333, 0x33333333, 0x33333333, 0x33333333, 0x33333333, 0x33333333, 0x33333333},
        {0x88888888, 0x22222222, 0x22222222, 0x22222222, 0x22222222, 0x22222222, 0x22222222, 0x22222222},
        {0x22222222, 0x22222222, 0x22222222, 0x22222222, 0x22222222, 0x22222222, 0x22222222, 0x22222222},
    };
    enum BattlerId i;

    sCount = 0;
    sIndex = 0;
    for (i = 0; i < gBattlersCount && i < MAX_BATTLERS_COUNT; i++)
    {
        if ((gAbsentBattlerFlags & (1u << i)) || gBattleMons[i].species == SPECIES_NONE)
            continue;
        if (i == battler)
            sIndex = sCount;
        sBattlers[sCount++] = i;
    }
    if (sCount == 0 || GetBgTilemapBuffer(0) == NULL)
        return FALSE;

    KuroniaTypeTabs_Free();         // the tabs of the HP boxes, which the panel covers: their palettes are few, and the icon needs one
    sHead = AddWindow(&sHeadWindow);
    sBody = AddWindow(&sBodyWindow);
    sKeys = AddWindow(&sKeysWindow);
    if (sHead == WINDOW_NONE || sBody == WINDOW_NONE || sKeys == WINDOW_NONE)
    {
        if (sHead != WINDOW_NONE)
            RemoveWindow(sHead);
        if (sBody != WINDOW_NONE)
            RemoveWindow(sBody);
        if (sKeys != WINDOW_NONE)
            RemoveWindow(sKeys);
        return FALSE;
    }

    // the page: the panel's upper line, the panel, and the bar all the screens have (include/kuronia_gfx.h)
    FillBgTilemapBufferRect(0, 0, 0, PAGE_ROW, 30, 16, PANEL_PAL);
    LoadBgTiles(0, sEdgeTiles, sizeof(sEdgeTiles), EDGE_TILE);
    FillBgTilemapBufferRect(0, EDGE_TILE, 0, PAGE_ROW, 30, 1, PANEL_PAL);
    FillBgTilemapBufferRect(0, EDGE_TILE + 1, 0, PAGE_ROW + 1, 30, 17, PANEL_PAL);
    FillBgTilemapBufferRect(0, EDGE_TILE + 2, 0, PAGE_ROW + 18, 30, 1, PANEL_PAL);
    FillBgTilemapBufferRect(0, EDGE_TILE + 3, 0, PAGE_ROW + 19, 30, 1, PANEL_PAL);
    PutWindowTilemap(sHead);
    PutWindowTilemap(sBody);
    PutWindowTilemap(sKeys);

    sEffects = FALSE;
    gKuroniaStatusIconSprite = MAX_SPRITES;
    gKuroniaStatusOpen = TRUE;
    DrawBattler();
    CopyBgTilemapBufferToVram(0);
    gBattle_BG0_X = 0;
    gBattle_BG0_Y = PAGE_Y;
    return TRUE;
}

static void Close(void)
{
    u16 *map = GetBgTilemapBuffer(0);
    u32 i;

    DestroyIcon();
    ClearWindowTilemap(sHead);
    ClearWindowTilemap(sBody);
    ClearWindowTilemap(sKeys);
    RemoveWindow(sHead);
    RemoveWindow(sBody);
    RemoveWindow(sKeys);
    FillBgTilemapBufferRect(0, 0, 0, PAGE_ROW, 30, 16, PANEL_PAL);
    for (i = 0; i < 4 * 32; i++)            // the move menu's band, as on the message page
        map[(PAGE_ROW + 16) * 32 + i] = map[16 * 32 + i];
    CopyBgTilemapBufferToVram(0);
    gKuroniaStatusOpen = FALSE;
}

// The battler whose data are shown (or were, when the menu was closed).
enum BattlerId KuroniaStatus_Battler(void)
{
    return sBattlers[sIndex];
}

bool32 KuroniaStatus_HandleInput(void)
{
    if (JOY_NEW(B_BUTTON) || JOY_NEW(R_BUTTON))
    {
        PlaySE(SE_SELECT);
        Close();
        return TRUE;
    }
    if (JOY_NEW(A_BUTTON))
    {
        PlaySE(SE_SELECT);
        sEffects = !sEffects;
        DrawBattler();
    }
    else if (sCount > 1 && JOY_NEW(DPAD_LEFT | DPAD_RIGHT))
    {
        PlaySE(SE_SELECT);
        sIndex = (sIndex + (JOY_NEW(DPAD_LEFT) ? sCount - 1 : 1)) % sCount;
        DrawBattler();
    }
    return FALSE;
}
