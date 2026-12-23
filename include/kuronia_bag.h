#ifndef GUARD_KURONIA_BAG_H
#define GUARD_KURONIA_BAG_H

// The bag's look (src/kuronia_bag.c): the save screen's backdrop, the pockets as a strip of cards, the chosen
// item's picture, name and description at the left, the list at the right with rows of pointed ends, what to do
// with an item as cards one under another, and a foot with the open pocket's name and the money.
// What the bag does is still src/item_menu.c; this only draws. Pictures: tools/kuronia/bag_screen.py.

#define KBAG_ROW_CHOSEN   (1 << 0)  // the row the cursor is on
#define KBAG_ROW_CLOSE    (1 << 1)  // the row that closes the bag
#define KBAG_ROW_INDENT   (1 << 2)  // leaves room for the box at the left (key items)
#define KBAG_ROW_BOX      (1 << 3)  // with the box that says whether SELECT uses the item
#define KBAG_ROW_TICKED   (1 << 4)  // and that box ticked
#define KBAG_ROW_MOVING   (1 << 5)  // the item being moved to another place
#define KBAG_ROW_COUNT    (1 << 6)  // shows how many there are

#define KBAG_ROWS_SHOWN   8
#define KBAG_ROW_PITCH    13
#define KBAG_LIST_TOP     35        // on the screen, of the first row

#define KBAG_ACTIONS_MAX  6

extern const u8 gKBagText_Title[];
extern const u8 gKBagText_Close[];
extern const u8 gKBagText_Use[];
extern const u8 gKBagText_Give[];
extern const u8 gKBagText_Toss[];
extern const u8 gKBagText_Register[];
extern const u8 gKBagText_Deselect[];
extern const u8 gKBagText_Cancel[];
extern const u8 gKBagText_Check[];
extern const u8 gKBagText_Walk[];
extern const u8 gKBagText_CheckTag[];
extern const u8 gKBagText_Confirm[];
extern const u8 gKBagText_Show[];
extern const u8 gKBagText_ByName[];
extern const u8 gKBagText_ByType[];
extern const u8 gKBagText_ByAmount[];
extern const u8 gKBagText_ByIndex[];
extern const u8 gKBagText_Hm[];

void KBag_LoadBackdrop(u8 *tilemapBuffer);      // tiles, map and palettes of BG 2, and the palettes of the text
void KBag_LoadFrames(void);                     // the frames of the game's own boxes, and their palette
void KBag_LoadSprites(void);
void KBag_CreatePocketSprite(u8 pocket);
void KBag_DrawTitle(u8 windowId);
void KBag_DrawPockets(u8 windowId, u8 open);
void KBag_DrawFoot(u8 windowId, u8 pocket, bool8 canMove);
void KBag_ListBegin(u8 windowId);
void KBag_ListRow(u8 windowId, u8 row, const u8 *name, u32 flags, u16 count);
void KBag_ListScrolled(u8 windowId);
void KBag_ListEnd(u8 windowId, u16 shown, u16 total, u16 scroll);
void KBag_DrawItem(u8 windowId, const u8 *name, u16 count);     // count 0: none shown
void KBag_PrintDescription(u8 windowId, const u8 *text, bool8 bright);
u8 KBag_ActionsHeight(u8 count);                // in tiles, of the window KBag_DrawActions needs
void KBag_DrawActions(u8 windowId, const u8 *const *texts, u8 count, u8 chosen);

#endif // GUARD_KURONIA_BAG_H
