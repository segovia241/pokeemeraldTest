#ifndef GUARD_KURONIA_PARTY_H
#define GUARD_KURONIA_PARTY_H

// The party menu's look (src/kuronia_party.c). What the menu does is still src/party_menu.c; this only draws.
// Pictures and geometry: tools/kuronia/party_screen.py.
//
// A strip at the head has the six icons and nothing else. Under it, down to a foot with the message and Cancel,
// the screen is cut by parallel lines x + 2y = t into one region per Pokemon: the first of the party has the upper
// left corner and the last the lower right one, both triangles, and those between them are bands. Each region has
// its Pokemon's first type's color and its front picture, cut by the region. The chosen one's region is wider; its
// picture is whole, and a plate beside it has the name, level, state, types and HP.
//
// Backgrounds: 0 the plate (scrolled to where it goes), 1 the regions, 2 the game's own boxes, 3 strip and foot.
// The regions are not a bitmap: a row is the row above moved two pixels, so a tile's content only depends on
// column + 2 * row, and 58 tiles drawn anew make the whole field (two sets of them, to swap without a tear).

#define KPARTY_BG_PLATE     0
#define KPARTY_BG_FIELD     1
#define KPARTY_BG_TEXT      2
#define KPARTY_BAND_TILE    0x58    // the message band's eleven tiles, after the nine of the boxes' frame at 0x4F
#define KPARTY_BG_BASE      3

enum
{
    KPARTY_WIN_PLATE,       // the chosen Pokemon's data
    KPARTY_WIN_SCRATCH,     // where the others' data is drawn, never shown
    KPARTY_WIN_STRIP,
    KPARTY_WIN_FOOT,
};

#define KPARTY_PAL_STRIP    5       // background palettes; 0 to 4 are the regions'
#define KPARTY_PAL_PLATE    6
#define KPARTY_PAL_SCRATCH  7
#define KPARTY_PAL_FOOT     8

#define KPARTY_PLATE_W      12      // the plate's window, in tiles
#define KPARTY_PLATE_H      7
#define KPARTY_GAUGE_X      24      // the gauge's fill, in the window
#define KPARTY_GAUGE_Y      36
#define KPARTY_GAUGE_W      64

#define KPARTY_NONE         0xFF

enum
{
    KPARTY_LOOK_NORMAL,
    KPARTY_LOOK_FAINTED,
    KPARTY_LOOK_MARKED,     // picked to switch places, or to be acted on
};

void KParty_Init(u16 *fieldTilemap);    // after the windows and the sprites' reset: tiles, palettes, sprites
void KParty_SetMon(u8 slot, enum Species species, u32 personality, bool32 isShiny, bool32 isEgg);   // slow: it unpacks a picture
void KParty_ClearMon(u8 slot);
bool32 KParty_HasMon(u8 slot, enum Species species, u32 personality, bool32 isEgg);
void KParty_SwapMons(u8 slot1, u8 slot2);
void KParty_SetLook(u8 slot, u8 look);
void KParty_Choose(u8 slot, bool32 atOnce);     // KPARTY_NONE for none
void KParty_ShowPlate(bool32 show);
void KParty_Dim(bool32 on);              // all between the strip and the bar but the boxes, darker by half: a menu is open
void KParty_Update(void);               // every frame
void KParty_VBlank(void);
void KParty_GetIconPos(u8 slot, u8 *x, u8 *y);

// The plate's window
void KParty_PlateLook(u8 windowId, u8 slot);    // the colors by the Pokemon's type
void KParty_BlitPlate(u8 windowId, u8 x, u8 y, u8 width, u8 height);    // in tiles; 0x0 means all of it
void KParty_DrawHp(u8 windowId, u16 hp, u16 maxHp);     // label, gauge and its fill
void KParty_DrawHpNumbers(u8 windowId, u16 hp, u16 maxHp);
void KParty_DrawHead(u8 windowId, const u8 *name, bool32 isShiny, u8 level);    // level 0 for none (an egg)
void KParty_DrawGender(u8 windowId, u8 gender);
void KParty_DrawState(u8 windowId, u8 ailment);

// The foot
#define KPARTY_BAR_LINE 14      // in the text palettes: the bar's line, over the short messages

void KParty_DrawFoot(bool32 cancel, bool32 confirm, const u8 *confirmText);
void KParty_LightButton(bool32 confirm, bool32 on);

void KParty_LoadBoxes(u8 bg, u16 frameTile, u8 framePalette, u8 textPalette1, u8 textPalette2);  // the game's own boxes, dark

#endif // GUARD_KURONIA_PARTY_H
