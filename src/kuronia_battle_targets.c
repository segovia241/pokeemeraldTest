#include "global.h"
#include "battle.h"
#include "battle_controllers.h"
#include "battle_interface.h"
#include "battle_main.h"
#include "bg.h"
#include "kuronia_battle_status.h"
#include "kuronia_battle_targets.h"
#include "main.h"
#include "menu.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "sprite.h"
#include "string_util.h"
#include "text.h"
#include "window.h"
#include "constants/battle.h"
#include "constants/rgb.h"
#include "data/kuronia_battle_targets.h"

// Tessera's target menu (addons/tessera_pokebw2/battle/scene/target_menu.tscn), fitted to this screen.
// The cards stand where the move plates stood, on the message page of the text layer (its rows above the band are
// empty), and are those plates: the plate's tiles in the map, and over the part that holds words a window that
// begins as a copy of the plate there. Each card has a palette of its own (the plates' four), so lighting a card
// is a change of colors and nothing is drawn again.
//
// A card's place is its Pokémon's on the field: the foes above; left and right as they are seen.
// What a card says, on the plate's own 116x48 (its frame leaves rows 6 to 41 free, and less at the slanted ends):
// the icon at (10, 2), a sprite; the name at (44, 5) with the gender's sign; the HP line at (45, 25), 30 long; the
// level, ending at 101; how well the move works, at (44, 29); and the status' mark of the HP boxes at (19, 34).
//
// The same cards serve the R Button at the commands (KuroniaTargets_OpenInfo): then all of them can be chosen, the
// cursor is the cards' own, and a card says nothing in the line of how well a move works (Noom: no stat changes
// there; those are in the status menu the card opens).
//
// The tiles are the move names' (0x300 on) and a free stretch (0x23C on): the move menu prints its names again
// when the cards go (KuroniaMoves_Redraw).

enum { CARD_NONE, CARD_FAINT, CARD_QUIET, CARD_LIT };
enum { C_WORD = 8, C_INK, C_YELLOW, C_HP, C_LINE, C_GENDER, C_EFFECT, C_STATUS };       // 1 to 7 are the plate's

#define CARD_PAL(slot)  (12 + (slot))
#define CELL_COLUMN(slot) (((slot) & 1) ? 15 : 0)       // a plate's cell of tiles (see DrawKuroniaPlate)
#define CELL_ROW(slot)    ((slot) < 2 ? 1 : 8)
#define CELL_ROWS(slot)   ((slot) < 2 ? 7 : 6)
#define PLATE_X(slot)     (((slot) & 1) ? 120 : 4)
#define PLATE_Y(slot)     ((slot) < 2 ? 14 : 64)
#define WORDS_COLUMN(slot) (((slot) & 1) ? 20 : 6)      // the window of words: 9x6 tiles
#define WORDS_ROW(slot)    ((slot) < 2 ? 2 : 8)
#define MARK_COLUMN(slot)  (((slot) & 1) ? 16 : 2)      // the status' mark: 4x2 tiles, not a window
#define MARK_ROW(slot)     ((slot) < 2 ? 6 : 12)

static const u16 sWordsTiles[4] = {0x300, 0x336, 0x36C, 0x23C};
static const u16 sMarkTiles[4] = {0x3A2, 0x3AA, 0x3B2, 0x272};

const u8 gKBattle_EffSuper[] = _("Super effective");
const u8 gKBattle_EffNormal[] = _("Effective");
const u8 gKBattle_EffNotVery[] = _("Not very eff.");
const u8 gKBattle_EffNone[] = _("No effect");
const u8 gKBattle_Lv[] = _("Lv");

EWRAM_DATA bool8 gKuroniaTargetsOpen = FALSE;
static EWRAM_DATA u8 sWindow[4] = {0};
static EWRAM_DATA u8 sIcon[4] = {0};
static EWRAM_DATA u16 sIconSpecies[4] = {0};
static EWRAM_DATA u8 sBattlerAt[4] = {0};           // the battler of each card, or MAX_BATTLERS_COUNT
static EWRAM_DATA u8 sState[4] = {0};
static EWRAM_DATA u16 sColors[4][16] = {0};         // each card's colors when lit or quiet
static EWRAM_DATA u8 sMarkPixels[4][8 * 32] = {0};
static EWRAM_DATA u8 sValid = 0;
static EWRAM_DATA u8 sBoxesHidden = 0;
static EWRAM_DATA bool8 sInfo = FALSE;              // the cards are up to choose whose battle data to see, not a target
static EWRAM_DATA u8 sCursor = 0;                   // the battler chosen then

static u32 SlotOf(enum BattlerId battler)
{
    switch (GetBattlerPosition(battler))
    {
    case B_POSITION_OPPONENT_RIGHT: return 0;
    case B_POSITION_OPPONENT_LEFT:  return 1;
    case B_POSITION_PLAYER_LEFT:    return 2;
    default:                        return 3;
    }
}

static void SetState(u32 slot, u32 state)
{
    u16 colors[16];
    u32 i;

    sState[slot] = state;
    memcpy(colors, sColors[slot], sizeof(colors));
    // quiet, the plate of no type; lit, the Normal type's lit plate, whose frame is white
    memcpy(&colors[1], KuroniaPlate_Colors(state == CARD_LIT ? TYPE_NORMAL : TYPE_NONE, state == CARD_LIT), 7 * sizeof(u16));
    if (state == CARD_FAINT)
    {
        for (i = 1; i < 16; i++)
        {
            u32 n = i <= 7 ? 6 : 7;
            if (i != C_INK)
                colors[i] = RGB(GET_R(colors[i]) * n / 16, GET_G(colors[i]) * n / 16, GET_B(colors[i]) * n / 16);
        }
    }
    LoadPalette(colors, BG_PLTT_ID(CARD_PAL(slot)), sizeof(colors));
    if (sIcon[slot] < MAX_SPRITES)      // a faint card's icon is darkened with the scene; the others are kept out of it
        gSprites[sIcon[slot]].oam.objMode = state == CARD_FAINT ? ST_OAM_OBJ_NORMAL : ST_OAM_OBJ_BLEND;
}

static void Print(u32 window, u32 fontId, s32 x, s32 y, u32 color, const u8 *text)
{
    u8 colors[3] = {0, color, C_INK};
    AddTextPrinterParameterized4(window, fontId, x, y, 0, 0, colors, TEXT_SKIP_DRAW, text);
}

static void MarkPut(u32 slot, s32 x, s32 y, u32 color)
{
    u8 *byte;

    if (x < 0 || y < 0 || x >= 32 || y >= 16)
        return;
    byte = &sMarkPixels[slot][((y >> 3) * 4 + (x >> 3)) * 32 + (y & 7) * 4 + ((x & 7) >> 1)];
    if (x & 1)
        *byte = (*byte & 0x0F) | (color << 4);
    else
        *byte = (*byte & 0xF0) | color;
}

static void DrawCard(u32 slot, enum BattlerId attacker, bool32 saysEffect)       // attacker: MAX_BATTLERS_COUNT for the data cards
{
    enum BattlerId battler = sBattlerAt[slot];
    struct Pokemon *mon = GetBattlerMon(battler), *illusion = GetIllusionMonPtr(battler);
    u32 window = sWindow[slot], gender, row, column, i, j, length, hp = gBattleMons[battler].hp, maxHp = max(gBattleMons[battler].maxHP, 1), fill, letter;
    s32 x0 = WORDS_COLUMN(slot) * 8 - PLATE_X(slot), y0 = WORDS_ROW(slot) * 8 - PLATE_Y(slot);      // the window's corner on the plate
    s32 x, width;
    u8 *pixels = (u8 *)GetWindowAttribute(window, WINDOW_TILE_DATA), text[POKEMON_NAME_LENGTH + 4];
    u16 *colors = sColors[slot], statusColor = 0, map[8];
    const u8 *mark;
    const u8 *effect = NULL;

    if (illusion != NULL)
        mon = illusion;
    gender = GetMonGender(mon);
    memset(colors, 0, sizeof(sColors[slot]));
    colors[C_WORD] = RGB(31, 31, 31);
    colors[C_INK] = RGB(2, 2, 2);
    colors[C_YELLOW] = RGB(31, 29, 6);
    colors[C_HP] = hp * 2 > maxHp ? RGB(0, 31, 9) : hp * 5 > maxHp ? RGB(30, 22, 0) : RGB(31, 6, 8);
    colors[C_LINE] = RGB(19, 18, 19);
    colors[C_GENDER] = gender == MON_FEMALE ? RGB(31, 6, 8) : RGB(0, 23, 30);

    // the plate under the words
    for (row = 0; row < 6; row++)
    {
        for (column = 0; column < 9; column++)
            CpuCopy32(KuroniaPlate_Tile(slot, WORDS_COLUMN(slot) + column - CELL_COLUMN(slot), WORDS_ROW(slot) + row - CELL_ROW(slot)), pixels + (row * 9 + column) * 32, 32);
    }

    GetMonData(mon, MON_DATA_NICKNAME, text);
    StringGet_Nickname(text);
    x = 44 - x0;
    i = GetFontIdToFit(text, FONT_NORMAL, 0, 56);
    Print(window, i, x, 5 - y0, C_WORD, text);
    x += GetStringWidth(i, text, 0) + 2;
    if (gender == MON_MALE || gender == MON_FEMALE)
    {
        for (j = 0; j < 10; j++)
        {
            for (i = 0; i < 8; i++)
            {
                u32 v = sTargetGender[gender == MON_FEMALE][j * 8 + i];
                if (v != 0)
                    FillWindowPixelRect(window, v == 1 ? C_GENDER : C_INK, x + i, 8 - y0 + j, 1, 1);
            }
        }
    }

    // the HP line: grey when empty, between two dark rows
    length = gBattleMons[battler].level >= 100 ? 27 : 30;       // three digits of level need the room
    FillWindowPixelRect(window, C_INK, 45 - x0, 25 - y0, length, 3);
    FillWindowPixelRect(window, C_LINE, 45 - x0, 26 - y0, length, 1);
    fill = hp * length / maxHp;
    if (fill == 0 && hp != 0)
        fill = 1;
    FillWindowPixelRect(window, C_HP, 45 - x0, 26 - y0, fill, 2);

    ConvertIntToDecimalStringN(text, gBattleMons[battler].level, STR_CONV_MODE_LEFT_ALIGN, 3);
    width = GetStringWidth(FONT_SMALL, text, 0);
    Print(window, FONT_SMALL, 101 - width - x0, 17 - y0, C_WORD, text);
    Print(window, FONT_SMALL, 101 - width - 2 - GetStringWidth(FONT_SMALL, gKBattle_Lv, 0) - x0, 17 - y0, C_YELLOW, gKBattle_Lv);

    if (saysEffect && !sInfo)
    {
        switch (KuroniaMoveEffectOn(attacker, battler))
        {
        case K_EFFECT_SUPER:
            effect = gKBattle_EffSuper;
            colors[C_EFFECT] = RGB(15, 28, 16);
            break;
        case K_EFFECT_NORMAL:
            effect = gKBattle_EffNormal;
            colors[C_EFFECT] = RGB(31, 31, 31);
            break;
        case K_EFFECT_NOT_VERY:
            effect = gKBattle_EffNotVery;
            colors[C_EFFECT] = RGB(31, 22, 12);
            break;
        case K_EFFECT_NONE:
            effect = gKBattle_EffNone;
            colors[C_EFFECT] = RGB(21, 22, 24);
            break;
        default:
            break;
        }
        if (effect != NULL)
            Print(window, GetFontIdToFit(effect, FONT_NORMAL, 0, 54), 44 - x0, 29 - y0, C_EFFECT, effect);     // the frame slants in below
    }
    PutWindowTilemap(window);
    CopyWindowToVram(window, COPYWIN_FULL);

    // the status' mark, on tiles of its own that begin as the plate's there
    x0 = MARK_COLUMN(slot) * 8 - PLATE_X(slot);
    y0 = MARK_ROW(slot) * 8 - PLATE_Y(slot);
    for (i = 0; i < 8; i++)
    {
        CpuCopy32(KuroniaPlate_Tile(slot, MARK_COLUMN(slot) + (i & 3) - CELL_COLUMN(slot), MARK_ROW(slot) + (i >> 2) - CELL_ROW(slot)), &sMarkPixels[slot][i * 32], 32);
        map[i] = sMarkTiles[slot] + i;
    }
    mark = KuroniaStatus_Mark(gBattleMons[battler].status1, &statusColor, &letter);
    if (mark != NULL)
    {
        colors[C_STATUS] = statusColor;
        for (j = 0; j < 6; j++)
        {
            for (i = 1; i <= 19; i++)
            {
                u32 v = mark[j * 32 + i];
                if (v != 0)
                    MarkPut(slot, 18 + i - x0, 34 + j - y0, v == letter ? C_WORD : C_STATUS);
            }
        }
    }
    LoadBgTiles(0, sMarkPixels[slot], sizeof(sMarkPixels[slot]), sMarkTiles[slot]);
    CopyToBgTilemapBufferRect_ChangePalette(0, map, MARK_COLUMN(slot), MARK_ROW(slot), 4, 2, CARD_PAL(slot));
}

static u32 ShownAsTargets(void)
{
    u32 slot, shown = 0;

    if (sInfo)
        return 1u << sCursor;
    for (slot = 0; slot < 4; slot++)
    {
        if (sBattlerAt[slot] < MAX_BATTLERS_COUNT && IsSpriteShownAsMoveTarget(&gSprites[gBattlerSpriteIds[sBattlerAt[slot]]]))
            shown |= 1u << sBattlerAt[slot];
    }
    return shown;
}

static bool32 OpenCards(enum BattlerId attacker, u32 valid)
{
    static const struct WindowTemplate sTemplate = {.bg = 0, .width = 9, .height = 6};
    enum BattlerId battler;
    u32 slot, shown;

    if (gKuroniaTargetsOpen || GetBgTilemapBuffer(0) == NULL)
        return FALSE;

    for (slot = 0; slot < 4; slot++)
    {
        sBattlerAt[slot] = MAX_BATTLERS_COUNT;
        sWindow[slot] = WINDOW_NONE;
        sIcon[slot] = MAX_SPRITES;
        sState[slot] = CARD_NONE;
    }
    for (battler = 0; battler < gBattlersCount && battler < MAX_BATTLERS_COUNT; battler++)
    {
        if (!(gAbsentBattlerFlags & (1u << battler)) && gBattleMons[battler].species != SPECIES_NONE && gBattleMons[battler].hp != 0)
            sBattlerAt[SlotOf(battler)] = battler;
    }
    for (slot = 0; slot < 4; slot++)
    {
        struct WindowTemplate template = sTemplate;

        if (sBattlerAt[slot] == MAX_BATTLERS_COUNT)
            continue;
        template.tilemapLeft = WORDS_COLUMN(slot);
        template.tilemapTop = WORDS_ROW(slot);
        template.paletteNum = CARD_PAL(slot);
        template.baseBlock = sWordsTiles[slot];
        sWindow[slot] = AddWindow(&template);
        if (sWindow[slot] == WINDOW_NONE)       // no window to be had: no cards, and the targets are chosen as before
        {
            while (slot-- > 0)
            {
                if (sWindow[slot] != WINDOW_NONE)
                    RemoveWindow(sWindow[slot]);
            }
            return FALSE;
        }
    }

    // the HP boxes and their type tabs give way: the cards say the same, and the tabs' palettes are the icons'
    sBoxesHidden = 0;
    for (battler = 0; battler < gBattlersCount && battler < MAX_BATTLERS_COUNT; battler++)
    {
        if (!gSprites[gHealthboxSpriteIds[battler]].invisible)
        {
            sBoxesHidden |= 1u << battler;
            SetHealthboxSpriteInvisible(gHealthboxSpriteIds[battler]);
        }
    }
    gKuroniaTargetsOpen = TRUE;
    KuroniaTypeTabs_Free();

    if (sInfo)
    {
        for (slot = 0; slot < 4; slot++)
        {
            if (sBattlerAt[slot] != MAX_BATTLERS_COUNT)
                valid |= 1u << sBattlerAt[slot];
        }
        if (!(valid & (1u << sCursor)))
            sCursor = sBattlerAt[2] != MAX_BATTLERS_COUNT ? sBattlerAt[2] : sBattlerAt[3];
    }
    sValid = valid;
    shown = ShownAsTargets();
    KuroniaPlate_LoadTiles();
    for (slot = 0; slot < 4; slot++)
    {
        struct Pokemon *mon, *illusion;

        battler = sBattlerAt[slot];
        KuroniaPlate_Put(slot, 0, battler != MAX_BATTLERS_COUNT);
        if (battler == MAX_BATTLERS_COUNT)
            continue;
        DrawCard(slot, attacker, ((valid | shown) & (1u << battler)) != 0);
        mon = GetBattlerMon(battler);
        illusion = GetIllusionMonPtr(battler);
        if (illusion != NULL)
            mon = illusion;
        sIconSpecies[slot] = GetMonData(mon, MON_DATA_SPECIES);
        LoadMonIconPalette(sIconSpecies[slot]);
        sIcon[slot] = CreateMonIcon(sIconSpecies[slot], SpriteCallbackDummy, PLATE_X(slot) + 26, PLATE_Y(slot) + 18, 0, GetMonData(mon, MON_DATA_PERSONALITY));
        if (sIcon[slot] < MAX_SPRITES)
            gSprites[sIcon[slot]].oam.priority = 0;
    }
    CopyBgTilemapBufferToVram(0);
    KuroniaTargets_Update();
    return TRUE;
}

bool32 KuroniaTargets_Open(enum BattlerId attacker, u32 valid)
{
    if (!IsDoubleBattle())
        return FALSE;
    sInfo = FALSE;
    return OpenCards(attacker, valid);
}

// The cards to choose whose battle data to see, with the cursor on `first`. Also in a single battle: the foe's card
// above at the right, the player's below at the left, as they stand.
bool32 KuroniaTargets_OpenInfo(enum BattlerId first)
{
    if (gKuroniaTargetsOpen)
        return FALSE;
    sInfo = TRUE;
    sCursor = first;
    if (OpenCards(MAX_BATTLERS_COUNT, 0))
        return TRUE;
    sInfo = FALSE;
    return FALSE;
}

enum BattlerId KuroniaTargets_Cursor(void)
{
    return sCursor;
}

void KuroniaTargets_Update(void)
{
    u32 slot, shown;

    if (!gKuroniaTargetsOpen)
        return;
    shown = ShownAsTargets();
    for (slot = 0; slot < 4; slot++)
    {
        u32 bit = 1u << sBattlerAt[slot], state;

        if (sBattlerAt[slot] == MAX_BATTLERS_COUNT)
            continue;
        state = (shown & bit) ? CARD_LIT : (sValid & bit) ? CARD_QUIET : CARD_FAINT;
        if (state != sState[slot])
            SetState(slot, state);
    }
}

void KuroniaTargets_Close(void)
{
    enum BattlerId battler;
    u32 slot;

    if (!gKuroniaTargetsOpen)
        return;
    for (slot = 0; slot < 4; slot++)
    {
        if (sIcon[slot] < MAX_SPRITES)
        {
            FreeAndDestroyMonIconSprite(&gSprites[sIcon[slot]]);
            FreeMonIconPalette(sIconSpecies[slot]);
        }
        if (sWindow[slot] != WINDOW_NONE)
        {
            ClearWindowTilemap(sWindow[slot]);
            RemoveWindow(sWindow[slot]);
        }
        sIcon[slot] = MAX_SPRITES;
        sWindow[slot] = WINDOW_NONE;
    }
    FillBgTilemapBufferRect(0, 0, 0, 1, 30, 13, 0);
    CopyBgTilemapBufferToVram(0);
    for (battler = 0; battler < gBattlersCount && battler < MAX_BATTLERS_COUNT; battler++)
    {
        if (sBoxesHidden & (1u << battler))
            SetHealthboxSpriteVisible(gHealthboxSpriteIds[battler]);
    }
    sBoxesHidden = 0;
    sInfo = FALSE;
    gKuroniaTargetsOpen = FALSE;        // the type tabs come back by themselves (KuroniaUpdateTypeTabs)
}

// Left and right change the column; up and down the row. Each goes to the card straight that way or else to the
// other one of that column or row (so that in a single battle any of them goes from one card to the other).
enum BattlerId KuroniaTargets_Step(enum BattlerId from, u32 keys)
{
    u32 slot = SlotOf(from), tries[2], i;

    if (!gKuroniaTargetsOpen)
        return from;
    if (keys & (DPAD_LEFT | DPAD_RIGHT))
    {
        if (((keys & DPAD_LEFT) != 0) != ((slot & 1) != 0))
            return from;
        tries[0] = slot ^ 1;
    }
    else if (keys & (DPAD_UP | DPAD_DOWN))
    {
        if (((keys & DPAD_UP) != 0) != (slot >= 2))
            return from;
        tries[0] = slot ^ 2;
    }
    else
    {
        return from;
    }
    tries[1] = slot ^ 3;
    for (i = 0; i < 2; i++)
    {
        if (sBattlerAt[tries[i]] < MAX_BATTLERS_COUNT && (sValid & (1u << sBattlerAt[tries[i]])))
        {
            if (sInfo)
                sCursor = sBattlerAt[tries[i]];
            return sBattlerAt[tries[i]];
        }
    }
    return from;
}
