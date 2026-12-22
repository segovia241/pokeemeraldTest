#include "global.h"
#include "kuronia_save.h"
#include "bg.h"
#include "event_data.h"
#include "main.h"
#include "load_save.h"
#include "new_game.h"
#include "menu.h"
#include "overworld.h"
#include "palette.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "region_map.h"
#include "rtc.h"
#include "save.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// See kuronia_save.h. The backdrop is one picture the size of the screen (tools/kuronia/save_screen.py) copied
// into a window that covers everything; the rest is drawn over it with the same palette.

extern bool8 gKuroniaLightHidden;

#define TAG_ICON    0xD7B0
#define TAG_SLOT    0xD7B1
#define PAL_SCREEN  13

// The palette's places (the same as in tools/kuronia/save_screen.py).
enum { C_NONE, C_BACK, C_BOX, C_BACK2, C_SLANT, C_MARK_A, C_MARK_B, C_PANEL, C_BAND, C_EDGE, C_WHITE, C_SOFT, C_LIT, C_LIT_BAND, C_LIT_EDGE, C_SHADOW };

static const u32 sBackdropGfx[] = INCBIN_U32("graphics/kuronia/save/backdrop.4bpp");
static const u16 sBackdropPal[] = INCBIN_U16("graphics/kuronia/save/backdrop.gbapal");
static const u32 sSlotGfx[] = INCBIN_U32("graphics/kuronia/save/slot.4bpp");
static const u16 sSlotPal[] = INCBIN_U16("graphics/kuronia/save/slot.gbapal");
static const u32 sIconGfx[] = INCBIN_U32("graphics/kuronia/pause/save.4bpp");          // its second half is the lit one
static const u16 sIconPal[] = INCBIN_U16("graphics/kuronia/pause/pause_chosen.gbapal");

// Global so that the translations' tables can name them (translations/*.txt).
const u8 gKSaveText_Title[] = _("Save");
const u8 gKSaveText_Location[] = _("Location");
const u8 gKSaveText_PlayTime[] = _("Play time");
const u8 gKSaveText_LastSaved[] = _("Last saved");
const u8 gKSaveText_Badges[] = _("Badges");
const u8 gKSaveText_Pokedex[] = _("Pokédex");
const u8 gKSaveText_Never[] = _("-");
const u8 gKSaveText_Ask[] = _("Save your adventure so far?");
const u8 gKSaveText_Yes[] = _("Save your progress");
const u8 gKSaveText_No[] = _("Back to your adventure");
const u8 gKSaveText_Different[] = _("Another adventure is saved. Save over it?");
const u8 gKSaveText_DifferentYes[] = _("Save over it");
const u8 gKSaveText_DifferentNo[] = _("Keep the old save");
const u8 gKSaveText_Saving[] = _("Saving… Don't turn off the power.");
const u8 gKSaveText_Saved[] = _("{PLAYER} saved the adventure!");
const u8 gKSaveText_Failed[] = _("The adventure could not be saved.");

static const struct WindowTemplate sWindow = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = PAL_SCREEN, .baseBlock = 1 };

static const struct OamData sIconOam = { .shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 0 };
static const struct OamData sSlotOam = { .shape = SPRITE_SHAPE(32x16), .size = SPRITE_SIZE(32x16), .priority = 0 };

struct KuroniaSave
{
    bool8 open;
    u8 window;
    u8 iconSprite;
    u8 slotSprites[PARTY_SIZE];
    u8 monSprites[PARTY_SIZE];
    u16 monSpecies[PARTY_SIZE];
    const u8 *message;
    const u8 *cards[2];
    u8 chosen;
};

static EWRAM_DATA struct KuroniaSave sSave = {0};
static EWRAM_DATA bool8 sLastValid = FALSE;
static EWRAM_DATA u8 sLastMinutes = 0;
static EWRAM_DATA u16 sLastHours = 0;

void KuroniaSave_NoteSaved(void)
{
    sLastValid = TRUE;
    sLastHours = gSaveBlock2Ptr->playTimeHours;
    sLastMinutes = gSaveBlock2Ptr->playTimeMinutes;
}

static void Print(u32 font, s32 x, s32 y, u32 fg, const u8 *str)
{
    u8 colors[3] = { 0, fg, C_SHADOW };

    AddTextPrinterParameterized3(sSave.window, font, x, y, colors, TEXT_SKIP_DRAW, str);
}

static void Px(s32 x, s32 y, u32 color)
{
    FillWindowPixelRect(sSave.window, color, x, y, 1, 1);
}

// A filled box with an edge and its four corners taken off.
static void Box(s32 x, s32 y, s32 w, s32 h, u32 fill, u32 edge, u32 corner)
{
    u32 win = sSave.window;

    FillWindowPixelRect(win, edge, x, y, w, h);
    FillWindowPixelRect(win, fill, x + 1, y + 1, w - 2, h - 2);
    Px(x, y, corner); Px(x + w - 1, y, corner); Px(x, y + h - 1, corner); Px(x + w - 1, y + h - 1, corner);
    Px(x + 1, y + 1, edge); Px(x + w - 2, y + 1, edge); Px(x + 1, y + h - 2, edge); Px(x + w - 2, y + h - 2, edge);
}

// Hours and minutes as H:MM.
static u8 *Clock(u8 *dest, u32 hours, u32 minutes)
{
    dest = ConvertIntToDecimalStringN(dest, hours, STR_CONV_MODE_LEFT_ALIGN, 3);
    *dest++ = CHAR_COLON;
    return ConvertIntToDecimalStringN(dest, minutes, STR_CONV_MODE_LEADING_ZEROS, 2);
}

static void Row(s32 x, s32 valueX, s32 y, const u8 *caption, const u8 *value)
{
    Print(FONT_SMALL, x, y, C_SOFT, caption);
    Print(FONT_SMALL, valueX, y, C_WHITE, value);
}

// One of the two choices: a card with its upper right corner cut off, lit when it is the chosen one.
static void Card(u32 index, const u8 *text)
{
    u32 win = sSave.window;
    bool32 chosen = index == sSave.chosen;
    s32 x = 4 + index * 118, y = 138, w = 114, h = 19, row;
    u32 fill = chosen ? C_LIT : C_BOX, edge = chosen ? C_LIT_EDGE : C_EDGE;

    for (row = 0; row < h; row++)
    {
        s32 right = x + w - 1 - (row < 6 ? 6 - row : 0);

        if (row == 0 || row == h - 1)
            FillWindowPixelRect(win, edge, x, y + row, right - x + 1, 1);
        else
        {
            FillWindowPixelRect(win, chosen && row < 6 ? C_LIT_BAND : fill, x, y + row, right - x + 1, 1);
            Px(x, y + row, edge);
            Px(right, y + row, edge);
            if (row < 6)
                Px(right - 1, y + row, edge);
        }
    }
    Print(FONT_SMALL_NARROW, x + (w - GetStringWidth(FONT_SMALL_NARROW, text, 0)) / 2, y + 2, chosen ? C_WHITE : C_SOFT, text);
}

static void Draw(void)
{
    u32 win = sSave.window;
    u8 text[40];
    u32 i, n;

    CpuCopy32(sBackdropGfx, gWindows[win].tileData, 30 * 20 * 32);

    // Title, and the game's own clock at the right (its count of days means nothing to the player).
    Print(FONT_NARROW, 36, 3, C_WHITE, gKSaveText_Title);
    RtcCalcLocalTime();
    Clock(text, gLocalTime.hours, gLocalTime.minutes);
    Print(FONT_SMALL, 234 - GetStringWidth(FONT_SMALL, text, 0), 5, C_SOFT, text);

    // The message.
    Box(5, 27, 230, 20, C_BOX, C_SLANT, C_BACK);
    if (sSave.message != NULL)
    {
        u32 font = GetStringWidth(FONT_NARROW, sSave.message, 0) <= 216 ? FONT_NARROW : FONT_SMALL_NARROW;

        Print(font, 12, font == FONT_NARROW ? 28 : 30, C_WHITE, sSave.message);
    }

    // The report: a band for the party (icons and stands are sprites), then captions beside values.
    Box(5, 50, 230, 85, C_PANEL, C_EDGE, C_BACK);
    FillWindowPixelRect(win, C_BAND, 6, 54, 228, 35);
    GetMapName(text, gMapHeader.regionMapSectionId, 0);
    Row(12, 74, 89, gKSaveText_Location, text);
    Clock(text, gSaveBlock2Ptr->playTimeHours, gSaveBlock2Ptr->playTimeMinutes);
    Row(12, 74, 103, gKSaveText_PlayTime, text);
    if (sLastValid && !gDifferentSaveFile)
    {
        Clock(text, sLastHours, sLastMinutes);
        Row(12, 74, 117, gKSaveText_LastSaved, text);
    }
    else
        Row(12, 74, 117, gKSaveText_LastSaved, gKSaveText_Never);
    for (i = 0, n = 0; i < NUM_BADGES; i++)
    {
        if (FlagGet(FLAG_BADGE01_GET + i))
            n++;
    }
    ConvertIntToDecimalStringN(text, n, STR_CONV_MODE_LEFT_ALIGN, 1);
    Row(138, 190, 103, gKSaveText_Badges, text);
    ConvertIntToDecimalStringN(text, IsNationalPokedexEnabled() ? GetNationalPokedexCount(FLAG_GET_CAUGHT) : GetHoennPokedexCount(FLAG_GET_CAUGHT), STR_CONV_MODE_LEFT_ALIGN, 4);
    Row(138, 190, 117, gKSaveText_Pokedex, text);

    // The choices.
    if (sSave.cards[0] != NULL)
    {
        Card(0, sSave.cards[0]);
        Card(1, sSave.cards[1]);
    }
    CopyWindowToVram(win, COPYWIN_FULL);
}

void KuroniaSave_Open(void)
{
    struct SpriteTemplate template =
    {
        .tileTag = TAG_ICON,
        .paletteTag = TAG_ICON,
        .oam = &sIconOam,
        .anims = gDummySpriteAnimTable,
        .images = NULL,
        .affineAnims = gDummySpriteAffineAnimTable,
        .callback = SpriteCallbackDummy,
    };
    struct SpriteSheet icon = { (const u8 *)sIconGfx + 32 * 32 / 2, 32 * 32 / 2, TAG_ICON };
    struct SpriteSheet slot = { (const u8 *)sSlotGfx, 32 * 16 / 2, TAG_SLOT };
    u32 i, count = CalculatePlayerPartyCount();

    if (sSave.open)
        return;
    memset(&sSave, 0, sizeof(sSave));
    sSave.open = TRUE;
    sSave.iconSprite = MAX_SPRITES;
    gKuroniaLightHidden = TRUE;

    LoadPalette(sBackdropPal, BG_PLTT_ID(PAL_SCREEN), PLTT_SIZE_4BPP);
    sSave.window = AddWindow(&sWindow);
    PutWindowTilemap(sSave.window);

    // The menu's own save icon at the upper left, its cut side against the screen's edge.
    LoadSpritePaletteWithTag(sIconPal, TAG_ICON);
    if (LoadSpriteSheet(&icon) != 0)
        sSave.iconSprite = CreateSprite(&template, 15, 13, 0);

    LoadSpritePaletteWithTag(sSlotPal, TAG_SLOT);
    LoadSpriteSheet(&slot);
    template.tileTag = TAG_SLOT;
    template.paletteTag = TAG_SLOT;
    template.oam = &sSlotOam;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        s32 x = 11 + i * 37 + 16;

        sSave.slotSprites[i] = sSave.monSprites[i] = MAX_SPRITES;
        if (i < count)
        {
            struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
            u32 species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);
            u32 personality = GetMonData(mon, MON_DATA_PERSONALITY);

            sSave.slotSprites[i] = CreateSprite(&template, x, 72 + 8, 1);
            LoadMonIconPalettePersonality(species, personality);
            sSave.monSpecies[i] = species;
            sSave.monSprites[i] = CreateMonIcon(species, SpriteCB_MonIcon, x, 52 + 16, 0, personality);
            if (sSave.monSprites[i] != MAX_SPRITES)
                gSprites[sSave.monSprites[i]].oam.priority = 0;
        }
    }
    Draw();
}

void KuroniaSave_Show(const u8 *message, const u8 *first, const u8 *second, u32 chosen)
{
    if (!sSave.open)
        return;
    sSave.message = message;
    sSave.cards[0] = first;
    sSave.cards[1] = second;
    sSave.chosen = chosen;
    Draw();
}

s32 KuroniaSave_Input(void)
{
    if (!sSave.open || sSave.cards[0] == NULL)
        return -1;
    if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT | DPAD_UP | DPAD_DOWN))
    {
        PlaySE(SE_SELECT);
        sSave.chosen ^= 1;
        Draw();
    }
    else if (JOY_NEW(A_BUTTON))
    {
        PlaySE(SE_SELECT);
        return sSave.chosen;
    }
    else if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        return 1;
    }
    return -1;
}

void KuroniaSave_Close(void)
{
    u32 i;

    if (!sSave.open)
        return;
    if (sSave.iconSprite != MAX_SPRITES)
        DestroySprite(&gSprites[sSave.iconSprite]);
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (sSave.slotSprites[i] != MAX_SPRITES)
            DestroySprite(&gSprites[sSave.slotSprites[i]]);
        if (sSave.monSprites[i] != MAX_SPRITES)
        {
            FreeAndDestroyMonIconSprite(&gSprites[sSave.monSprites[i]]);
            SafeFreeMonIconPalette(sSave.monSpecies[i]);
        }
    }
    FreeSpriteTilesByTag(TAG_ICON);
    FreeSpriteTilesByTag(TAG_SLOT);
    FreeSpritePaletteByTag(TAG_ICON);
    FreeSpritePaletteByTag(TAG_SLOT);
    ClearWindowTilemap(sSave.window);
    RemoveWindow(sSave.window);
    ScheduleBgCopyTilemapToVram(0);
    LoadMessageBoxAndBorderGfx();       // the window used the frames' tiles
    gKuroniaLightHidden = FALSE;
    sSave.open = FALSE;
}
