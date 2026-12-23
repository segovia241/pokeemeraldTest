#ifndef GUARD_KURONIA_PARTY_H
#define GUARD_KURONIA_PARTY_H

// The party menu's look (src/kuronia_party.c), after Black 2's: six plates with cut corners in two columns, the
// right one a row of tiles lower, over the save screen's backdrop; Tessera Kuronia's HP label, gauge and digits.
// What the menu does is still src/party_menu.c; this only draws. Pictures: tools/kuronia/party_screen.py.
//
// Each place of the party is a window of 15x5 tiles with a palette of its own; its plate is at (2, 1) of it.

#define KPARTY_WINDOW_W     15      // in tiles
#define KPARTY_WINDOW_H     5
#define KPARTY_GAUGE_X      60      // the gauge's fill, in the window
#define KPARTY_GAUGE_Y      20
#define KPARTY_GAUGE_W      48

enum
{
    KPARTY_LOOK_NORMAL,
    KPARTY_LOOK_CHOSEN,
    KPARTY_LOOK_FAINTED,
    KPARTY_LOOK_FAINTED_CHOSEN,
    KPARTY_LOOK_MARKED,             // picked to switch places, or to be acted on
    KPARTY_LOOK_MARKED_CHOSEN,
    KPARTY_LOOK_PARTNER,            // a multi battle partner's
    KPARTY_LOOK_PARTNER_CHOSEN,
    KPARTY_LOOK_EMPTY,
};

enum { KPARTY_PLATE_LEADER, KPARTY_PLATE_OTHER, KPARTY_PLATE_EMPTY };

void KParty_LoadBackdrop(u8 bg, u8 *tilemapBuffer);     // tiles, map and palettes 0 to 2 of the backdrop's background
void KParty_LoadSlotPalette(u8 paletteNum);             // a plate's palette, plain
void KParty_LoadBoxes(u8 bg, u16 frameTile, u8 framePalette, u8 textPalette1, u8 textPalette2);  // the game's own boxes, dark
void KParty_SetLook(u8 paletteNum, u8 look);
void KParty_BlitPlate(u8 windowId, u8 plate, u8 x, u8 y, u8 width, u8 height);  // in tiles; 0x0 means all of it
void KParty_DrawHp(u8 windowId, u16 hp, u16 maxHp);     // label, gauge and its fill
void KParty_DrawHpNumbers(u8 windowId, u16 hp, u16 maxHp);
void KParty_DrawGender(u8 windowId, u8 gender);
void KParty_CopyCancelPlate(u16 *tilemap, u8 row);      // the Cancel plate's tiles again at another row (for Confirm)
void KParty_HideCancelPlate(u16 *tilemap);

#endif // GUARD_KURONIA_PARTY_H
