#include "global.h"
#include "kuronia_gfx.h"
#include "menu.h"
#include "text.h"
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

const u8 gKKeyText_A[] = _("A");
const u8 gKKeyText_B[] = _("B");
const u8 gKKeyText_Start[] = _("START");
const u8 gKKeyText_Select[] = _("SELECT");
const u8 gKKeyText_Back[] = _("Back");
const u8 gKKeyText_Move[] = _("Move");
const u8 gKKeyText_Choose[] = _("Choose");
const u8 gKKeyText_Swap[] = _("Swap");
const u8 gKKeyText_Forget[] = _("Forget");
const u8 gKKeyText_Mode[] = _("Mode");
const u8 gKKeyText_Party[] = _("Party");
const u8 gKKeyText_Stats[] = _("Stats");
const u8 gKKeyText_Effects[] = _("Effects");
const u8 gKKeyText_PC[] = _("PC");

#define KEY_GAP     4       // from the bracket to the word
#define KEY_APART   12      // from one to the next

s32 KuroniaKeyWidth(const u8 *key, const u8 *what)
{
    return GetStringWidth(FONT_SMALL, key, 0) + 6 + KEY_GAP + GetStringWidth(FONT_NORMAL, what, 0);
}

s32 KuroniaKey(u8 windowId, s32 x, s32 y, const struct KuroniaKeyColors *colors, const u8 *key, const u8 *what)
{
    u8 letters[3] = {TEXT_COLOR_TRANSPARENT, colors->grey, TEXT_COLOR_TRANSPARENT}, word[3] = {TEXT_COLOR_TRANSPARENT, colors->white, colors->shadow};
    s32 width = GetStringWidth(FONT_SMALL, key, 0) + 6, i;

    for (i = 0; i < 2; i++)
    {
        KuroniaFillRect(windowId, colors->grey, x + i * (width - 1), y, 1, 12);
        KuroniaFillRect(windowId, colors->grey, x + i * (width - 3), y, 3, 1);
        KuroniaFillRect(windowId, colors->grey, x + i * (width - 3), y + 11, 3, 1);
    }
    AddTextPrinterParameterized4(windowId, FONT_SMALL, x + 3, y - 1, 0, 0, letters, TEXT_SKIP_DRAW, key);
    AddTextPrinterParameterized4(windowId, FONT_NORMAL, x + width + KEY_GAP, y - 2, 0, 0, word, TEXT_SKIP_DRAW, what);
    return x + KuroniaKeyWidth(key, what) + KEY_APART;
}

s32 KuroniaKeyRight(u8 windowId, s32 right, s32 y, const struct KuroniaKeyColors *colors, const u8 *key, const u8 *what)
{
    s32 x = right - KuroniaKeyWidth(key, what);

    KuroniaKey(windowId, x, y, colors, key, what);
    return x - KEY_APART;
}

// The bar's ground, on a window of 30x2 tiles.
void KuroniaBar(u8 windowId, u32 back, u32 line)
{
    KuroniaFillRect(windowId, back, 0, 1, 240, 15);
    KuroniaFillRect(windowId, line, 0, 0, 240, 1);
}
