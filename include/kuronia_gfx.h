#ifndef GUARD_KURONIA_GFX_H
#define GUARD_KURONIA_GFX_H

// Fills a rectangle of a window with one of its palette's colors, as FillWindowPixelRect does but a tile row at a
// time instead of a pixel at a time: about fifty times faster on a wide rectangle. The screens that draw their
// own panels (pause menu, save screen, bag) froze for many frames with the game's own.
void KuroniaFillRect(u8 windowId, u32 color, s32 x, s32 y, s32 width, s32 height);

// The summary's plate, with cut corners: a head of `headHeight` rows in the head's color, the rest dark, an edge all around.
void KuroniaCard(u8 windowId, s32 x, s32 y, s32 width, s32 height, s32 headHeight, u32 head, u32 dark, u32 edge);

// How every screen announces a button: the key's name between square brackets, in grey, and what it does beside it in
// white with the game's normal letter. Only B, and the shortcuts that nothing else on the screen gives away, are
// announced; B is always "Back". No screen draws its own: it calls this with its palette's colors.
//
// They stand at the right of a bar that is the same everywhere: the screen's last two rows of tiles (y 144 to 159), a line
// of KBAR_LINE over KBAR_BACK, the keys at KBAR_KEY_Y inside it, ending at KBAR_RIGHT with B the last. Its left is for what
// the screen has to tell (a place, a pocket, a message).
#define KBAR_BACK       RGB(1, 1, 2)
#define KBAR_LINE       RGB(7, 18, 28)
#define KBAR_GREY       RGB(17, 19, 22)
#define KBAR_KEY_Y      3
#define KBAR_RIGHT      234

struct KuroniaKeyColors
{
    u8 grey, white, shadow;
};

extern const u8 gKKeyText_A[], gKKeyText_B[], gKKeyText_Start[], gKKeyText_Select[], gKKeyText_R[];
extern const u8 gKKeyText_Back[], gKKeyText_Move[], gKKeyText_Mode[], gKKeyText_Party[], gKKeyText_Stats[], gKKeyText_Effects[], gKKeyText_PC[], gKKeyText_View[];
extern const u8 gKKeyText_Choose[], gKKeyText_Swap[], gKKeyText_Forget[];

// Draws one with the brackets' top at (x, y), 12 rows tall; gives where the next begins.
s32 KuroniaKey(u8 windowId, s32 x, s32 y, const struct KuroniaKeyColors *colors, const u8 *key, const u8 *what);
// The same, ending at `right`; gives where the one at its left ends.
s32 KuroniaKeyRight(u8 windowId, s32 right, s32 y, const struct KuroniaKeyColors *colors, const u8 *key, const u8 *what);
void KuroniaBar(u8 windowId, u32 back, u32 line);
s32 KuroniaKeyWidth(const u8 *key, const u8 *what);

// Black 2 and White 2's buttons, for every menu of actions and every yes or no: one per choice, with pointed ends and no box
// around them, the chosen one blue with an edge that pulses (tessera_pokebw2's party_menu_button.tscn). src/menu.c puts them on
// whatever window a menu is begun in, over the words already printed there with the standard text colors: a caller does nothing.
// They take four places of the window's palette, and two more if its letters are not white already (2) with a dark shadow (3).
// It has to be one of text, with its red, green and blue in 4, 6 and 8: a menu in any other palette stays with the arrow.
enum { KBTN_FILL = 10, KBTN_WHITE, KBTN_DARK, KBTN_EDGE, KBTN_FILL_ON, KBTN_GLOW };

// The first cell's corner, a cell's size, how many and in how many columns. FALSE if the window's palette is another.
bool32 KuroniaButtons_Begin(u8 windowId, s32 x, s32 y, s32 width, s32 height, u32 columns, u32 count, u32 chosen);
void KuroniaButtons_Choose(u32 chosen);
void KuroniaButtons_Update(void);       // every frame that the menu is open: the pulse
bool32 KuroniaButtons_On(u8 windowId);
void KuroniaButtons_End(void);

// One such button without letters, in the colors of any window.
void KuroniaButton(u8 windowId, s32 x, s32 y, s32 width, s32 height, u32 outer, u32 line, u32 fill);

// The buttons' four colors into these places of a background palette, `frame` frames into the pulse.
void KuroniaButtons_Colors(u32 paletteNum, u32 fill, u32 edge, u32 fillOn, u32 glow, u32 frame);

// All between two lines of the screen darker by half, behind an open menu. `targets` are the backgrounds and sprites that darken
// (BLDCNT_TGT1_*): not the menu's own background. It uses window 0; what BLDCNT had comes back when it is taken off.
void KuroniaDim(u32 targets, u32 top, u32 bottom);
void KuroniaDim_Off(void);

// Black 2 and White 2's menu (tessera_pokebw2's party_menu.tscn): a new window with one button for each choice, down to the bar
// and against the screen's right side. Up to five are 20 pixels tall; more share the 112 there are over the bar. The input is
// menu.c's, as for any other menu. `colors` has the letters' three colors for each choice, or is NULL.
u8 KuroniaButtonMenu(u32 bg, u32 paletteNum, u32 baseBlock, const u8 *const *texts, const u8 *const *colors, u32 count, bool32 muteAPress);

#endif // GUARD_KURONIA_GFX_H
