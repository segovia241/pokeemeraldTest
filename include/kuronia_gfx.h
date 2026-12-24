#ifndef GUARD_KURONIA_GFX_H
#define GUARD_KURONIA_GFX_H

// Fills a rectangle of a window with one of its palette's colors, as FillWindowPixelRect does but a tile row at a
// time instead of a pixel at a time: about fifty times faster on a wide rectangle. The screens that draw their
// own panels (pause menu, save screen, bag) froze for many frames with the game's own.
void KuroniaFillRect(u8 windowId, u32 color, s32 x, s32 y, s32 width, s32 height);

// How every screen announces a button: the key's name between square brackets, in grey, and what it does beside it in
// white with the game's normal letter. Only B, and the shortcuts that nothing else on the screen gives away, are
// announced; B is always "Back". No screen draws its own: it calls this with its palette's colors.
struct KuroniaKeyColors
{
    u8 grey, white, shadow;
};

extern const u8 gKKeyText_A[], gKKeyText_B[], gKKeyText_Start[], gKKeyText_Select[];
extern const u8 gKKeyText_Back[], gKKeyText_Move[], gKKeyText_Mode[], gKKeyText_Party[], gKKeyText_Stats[], gKKeyText_Effects[], gKKeyText_PC[];

// Draws one with the brackets' top at (x, y), 12 rows tall; gives where the next begins.
s32 KuroniaKey(u8 windowId, s32 x, s32 y, const struct KuroniaKeyColors *colors, const u8 *key, const u8 *what);
s32 KuroniaKeyWidth(const u8 *key, const u8 *what);

#endif // GUARD_KURONIA_GFX_H
