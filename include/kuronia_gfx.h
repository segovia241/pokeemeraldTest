#ifndef GUARD_KURONIA_GFX_H
#define GUARD_KURONIA_GFX_H

// Fills a rectangle of a window with one of its palette's colors, as FillWindowPixelRect does but a tile row at a
// time instead of a pixel at a time: about fifty times faster on a wide rectangle. The screens that draw their
// own panels (pause menu, save screen, bag) froze for many frames with the game's own.
void KuroniaFillRect(u8 windowId, u32 color, s32 x, s32 y, s32 width, s32 height);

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

extern const u8 gKKeyText_A[], gKKeyText_B[], gKKeyText_Start[], gKKeyText_Select[];
extern const u8 gKKeyText_Back[], gKKeyText_Move[], gKKeyText_Mode[], gKKeyText_Party[], gKKeyText_Stats[], gKKeyText_Effects[], gKKeyText_PC[];
extern const u8 gKKeyText_Choose[], gKKeyText_Swap[], gKKeyText_Forget[];

// Draws one with the brackets' top at (x, y), 12 rows tall; gives where the next begins.
s32 KuroniaKey(u8 windowId, s32 x, s32 y, const struct KuroniaKeyColors *colors, const u8 *key, const u8 *what);
// The same, ending at `right`; gives where the one at its left ends.
s32 KuroniaKeyRight(u8 windowId, s32 right, s32 y, const struct KuroniaKeyColors *colors, const u8 *key, const u8 *what);
void KuroniaBar(u8 windowId, u32 back, u32 line);
s32 KuroniaKeyWidth(const u8 *key, const u8 *what);

#endif // GUARD_KURONIA_GFX_H
