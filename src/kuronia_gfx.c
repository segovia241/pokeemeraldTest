#include "global.h"
#include "kuronia_gfx.h"
#include "window.h"

// See kuronia_gfx.h. A window's pixels are tiles of 8x8 at 4 bits a pixel, one after another by rows of tiles; a
// row of 8 pixels of a tile is one 32-bit word whose lowest 4 bits are the leftmost pixel.
void KuroniaFillRect(u8 windowId, u32 color, s32 x, s32 y, s32 width, s32 height)
{
    struct Window *win = &gWindows[windowId];
    s32 tilesAcross = win->window.width;
    s32 x1 = x + width, y1 = y + height;       // one past the last
    u32 word = (color & 0xF) * 0x11111111;
    u32 first, last;
    s32 firstTile, lastTile, row;

    if (x < 0)
        x = 0;
    if (y < 0)
        y = 0;
    if (x1 > tilesAcross * 8)
        x1 = tilesAcross * 8;
    if (y1 > win->window.height * 8)
        y1 = win->window.height * 8;
    if (x >= x1 || y >= y1)
        return;

    firstTile = x >> 3;
    lastTile = (x1 - 1) >> 3;
    first = 0xFFFFFFFF << ((x & 7) * 4);                    // the pixels of the first tile that are inside
    last = 0xFFFFFFFF >> ((7 - ((x1 - 1) & 7)) * 4);        // and of the last
    for (row = y; row < y1; row++)
    {
        u32 *p = (u32 *)(win->tileData + ((row >> 3) * tilesAcross + firstTile) * 32 + (row & 7) * 4);
        s32 tile;

        if (firstTile == lastTile)
        {
            u32 mask = first & last;

            *p = (*p & ~mask) | (word & mask);
            continue;
        }
        *p = (*p & ~first) | (word & first);
        p += 8;
        for (tile = firstTile + 1; tile < lastTile; tile++, p += 8)
            *p = word;
        *p = (*p & ~last) | (word & last);
    }
}
