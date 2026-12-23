#ifndef GUARD_KURONIA_GFX_H
#define GUARD_KURONIA_GFX_H

// Fills a rectangle of a window with one of its palette's colors, as FillWindowPixelRect does but a tile row at a
// time instead of a pixel at a time: about fifty times faster on a wide rectangle. The screens that draw their
// own panels (pause menu, save screen, bag) froze for many frames with the game's own.
void KuroniaFillRect(u8 windowId, u32 color, s32 x, s32 y, s32 width, s32 height);

#endif // GUARD_KURONIA_GFX_H
