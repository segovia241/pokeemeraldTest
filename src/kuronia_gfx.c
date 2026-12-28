#include "global.h"
#include "kuronia_gfx.h"
#include "bg.h"
#include "gpu_regs.h"
#include "menu.h"
#include "palette.h"
#include "text.h"
#include "trig.h"
#include "window.h"
#include "constants/rgb.h"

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

void KuroniaCard(u8 windowId, s32 x, s32 y, s32 width, s32 height, s32 headHeight, u32 head, u32 dark, u32 edge)
{
    s32 row, cut = 4;

    for (row = 0; row < height; row++)
    {
        s32 inset = 0;

        if (row < cut)
            inset = cut - row;
        else if (row >= height - cut)
            inset = cut - (height - 1 - row);
        KuroniaFillRect(windowId, row < headHeight ? head : dark, x + inset, y + row, width - 2 * inset, 1);
        if (row == 0 || row == height - 1)
        {
            KuroniaFillRect(windowId, edge, x + inset, y + row, width - 2 * inset, 1);
        }
        else
        {
            KuroniaFillRect(windowId, edge, x + inset, y + row, 1, 1);
            KuroniaFillRect(windowId, edge, x + width - 1 - inset, y + row, 1, 1);
        }
    }
    if (headHeight > 0 && headHeight < height)
        KuroniaFillRect(windowId, edge, x + 1, y + headHeight, width - 2, 1);
}

const u8 gKKeyText_A[] = _("A");
const u8 gKKeyText_B[] = _("B");
const u8 gKKeyText_Start[] = _("START");
const u8 gKKeyText_Select[] = _("SELECT");
const u8 gKKeyText_R[] = _("R");
const u8 gKKeyText_Back[] = _("Back");
const u8 gKKeyText_Move[] = _("Move");
const u8 gKKeyText_Choose[] = _("Choose");
const u8 gKKeyText_Swap[] = _("Swap");
const u8 gKKeyText_Forget[] = _("Forget");
const u8 gKKeyText_Mode[] = _("Mode");
const u8 gKKeyText_Party[] = _("Party");
const u8 gKKeyText_Stats[] = _("Stats");
const u8 gKKeyText_Effects[] = _("Effects");
const u8 gKKeyText_View[] = _("View");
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

// --- Black 2 and White 2's buttons ----------------------------------------------------------------------------------

#define KBTN_PULSE  64      // frames

static EWRAM_DATA bool8 sNoBox = FALSE;      // the window has none around it to take away
static EWRAM_DATA struct
{
    bool8 on;
    u8 windowId;
    u8 columns, count, chosen;
    u8 width, height;
    s16 x, y;
    u8 around;              // what is left between the buttons: nothing, or the inside of the box they are in
    u8 white, dark;         // their places
    u8 timer;
} sButtons = {0};

static void SetColor(u32 index, u16 color)
{
    gPlttBufferUnfaded[index] = color;
    if (!gPaletteFade.active)
        gPlttBufferFaded[index] = color;
}

void KuroniaButtons_Colors(u32 paletteNum, u32 fill, u32 edge, u32 fillOn, u32 glow, u32 frame)
{
    u32 index = BG_PLTT_ID(paletteNum);
    s32 lit = 128 + (gSineTable[(frame * 256 / KBTN_PULSE + 64) & 0xFF] / 2);        // 0 to 256

    SetColor(index + fill, RGB(7, 7, 10));
    SetColor(index + edge, RGB(18, 18, 20));
    SetColor(index + fillOn, RGB(1, 11, 17));
    SetColor(index + glow, RGB(12 * lit / 256, 7 + 18 * lit / 256, 11 + 20 * lit / 256));
}

static void SetButtonColors(void)
{
    u32 paletteNum = GetWindowAttribute(sButtons.windowId, WINDOW_PALETTE_NUM);

    KuroniaButtons_Colors(paletteNum, KBTN_FILL, KBTN_EDGE, KBTN_FILL_ON, KBTN_GLOW, sButtons.timer);
    if (sButtons.white == KBTN_WHITE)
    {
        SetColor(BG_PLTT_ID(paletteNum) + KBTN_WHITE, RGB(31, 31, 31));
        SetColor(BG_PLTT_ID(paletteNum) + KBTN_DARK, RGB(3, 3, 4));
    }
}

// The button goes under what is printed in its cell: of the cell's pixels, those of the letters are kept.
static void DrawButton(u32 which)
{
    struct Window *win = &gWindows[sButtons.windowId];
    s32 x0 = sButtons.x + (which % sButtons.columns) * sButtons.width, y0 = sButtons.y + (which / sButtons.columns) * sButtons.height;
    bool32 on = (which == sButtons.chosen);
    s32 cut = min(6, sButtons.height / 2 - 1), row, column;
    u8 colors[16], outer = on ? KBTN_GLOW : sButtons.dark, line = on ? sButtons.white : KBTN_EDGE;

    for (row = 0; row < 16; row++)
        colors[row] = row;
    colors[0] = colors[1] = colors[KBTN_FILL] = colors[KBTN_FILL_ON] = on ? KBTN_FILL_ON : KBTN_FILL;
    colors[2] = sButtons.white;
    colors[3] = sButtons.dark;
    for (row = 0; row < sButtons.height; row++)
    {
        s32 y = y0 + row, edge = min(row, sButtons.height - 1 - row), inset = max(0, cut - edge);

        if (y < 0 || y >= win->window.height * 8)
            continue;
        for (column = 0; column < sButtons.width; column++)
        {
            s32 x = x0 + column, depth = min(column, sButtons.width - 1 - column) - inset;
            u8 *p;
            u32 shift, color;

            if (x < 0 || x >= win->window.width * 8)
                continue;
            p = win->tileData + ((y >> 3) * win->window.width + (x >> 3)) * 32 + (y & 7) * 4 + ((x & 7) >> 1);
            shift = (x & 1) * 4;
            if (depth < 0)
                color = sButtons.around;
            else if (depth == 0 || edge == 0)
                color = outer;
            else if (depth == 1 || edge == 1)
                color = line;
            else
                color = colors[(*p >> shift) & 0xF];
            *p = (*p & (0xF0 >> shift)) | color << shift;
        }
    }
}

bool32 KuroniaButtons_On(u8 windowId)
{
    return sButtons.on && sButtons.windowId == windowId;
}

void KuroniaButtons_End(void)
{
    sButtons.on = FALSE;
}

bool32 KuroniaButtons_Begin(u8 windowId, s32 x, s32 y, s32 width, s32 height, u32 columns, u32 count, u32 chosen)
{
    const struct WindowTemplate *window = &gWindows[windowId].window;
    u32 rows = (count + columns - 1) / columns, i;
    s32 end = y + rows * height;
    const u16 *palette = &gPlttBufferUnfaded[BG_PLTT_ID(window->paletteNum)];
    bool32 light = ((palette[2] >> 5) & 31) >= 24;

    sButtons.on = FALSE;
    if (count == 0 || height < 12 || gWindows[windowId].tileData == NULL)
        return FALSE;
    for (i = 0; i < 3; i++)
    {
        u32 color = palette[4 + i * 2], parts[3] = {color & 31, (color >> 5) & 31, (color >> 10) & 31};

        if (parts[i] <= parts[(i + 1) % 3] || parts[i] <= parts[(i + 2) % 3])
            return FALSE;
    }
    sButtons.on = TRUE;
    sButtons.windowId = windowId;
    sButtons.x = x;
    sButtons.y = y;
    sButtons.width = width;
    sButtons.height = height;
    sButtons.columns = columns;
    sButtons.count = count;
    sButtons.chosen = chosen;
    sButtons.timer = 0;
    sButtons.around = 1;
    sButtons.white = light ? 2 : KBTN_WHITE;
    sButtons.dark = light ? 3 : KBTN_DARK;
    if (y < 8 && end + 8 > window->height * 8 && x < 8 && x + (s32)columns * width + 8 > window->width * 8)
    {
        // They are all there is in the window: its box goes
        sButtons.around = 0;
        KuroniaFillRect(windowId, 0, 0, 0, window->width * 8, y);
        KuroniaFillRect(windowId, 0, 0, end, window->width * 8, window->height * 8 - end);
        if (x > 0)
            KuroniaFillRect(windowId, 0, 0, 0, x, window->height * 8);
        KuroniaFillRect(windowId, 0, x + (s32)columns * width, 0, window->width * 8, window->height * 8);
        if (!sNoBox && window->tilemapLeft > 0 && window->tilemapTop > 0)
        {
            FillBgTilemapBufferRect_Palette0(window->bg, 0, window->tilemapLeft - 1, window->tilemapTop - 1, window->width + 2, 1);
            FillBgTilemapBufferRect_Palette0(window->bg, 0, window->tilemapLeft - 1, window->tilemapTop + window->height, window->width + 2, 1);
            FillBgTilemapBufferRect_Palette0(window->bg, 0, window->tilemapLeft - 1, window->tilemapTop, 1, window->height);
            FillBgTilemapBufferRect_Palette0(window->bg, 0, window->tilemapLeft + window->width, window->tilemapTop, 1, window->height);
        }
    }
    SetButtonColors();
    for (i = 0; i < count; i++)
        DrawButton(i);
    CopyWindowToVram(windowId, COPYWIN_FULL);
    return TRUE;
}

void KuroniaButtons_Choose(u32 chosen)
{
    u32 old = sButtons.chosen;

    sButtons.chosen = chosen;
    if (old != chosen)
        DrawButton(old);
    DrawButton(chosen);
    sButtons.timer = 0;
    CopyWindowToVram(sButtons.windowId, COPYWIN_GFX);
}

void KuroniaButtons_Update(void)
{
    if (!sButtons.on)
        return;
    if (++sButtons.timer >= KBTN_PULSE)
        sButtons.timer = 0;
    SetButtonColors();
}

void KuroniaButton(u8 windowId, s32 x, s32 y, s32 width, s32 height, u32 outer, u32 line, u32 fill)
{
    s32 cut = min(6, height / 2 - 1), row;

    for (row = 0; row < height; row++)
    {
        s32 edge = min(row, height - 1 - row), inset = max(0, cut - edge);

        KuroniaFillRect(windowId, outer, x + inset, y + row, width - 2 * inset, 1);
        if (edge >= 1)
            KuroniaFillRect(windowId, line, x + inset + 1, y + row, width - 2 * inset - 2, 1);
        if (edge >= 2)
            KuroniaFillRect(windowId, fill, x + inset + 2, y + row, width - 2 * inset - 4, 1);
    }
}

static EWRAM_DATA bool8 sDimmed = FALSE;
static EWRAM_DATA u16 sDimBefore = 0;

void KuroniaDim(u32 targets, u32 top, u32 bottom)
{
    if (!sDimmed)
        sDimBefore = GetGpuReg(REG_OFFSET_BLDCNT);
    sDimmed = TRUE;
    SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(0, DISPLAY_WIDTH));
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(top, bottom));
    SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG_ALL | WININ_WIN0_OBJ | WININ_WIN0_CLR);
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ);
    SetGpuReg(REG_OFFSET_BLDY, 8);
    SetGpuReg(REG_OFFSET_BLDCNT, (sDimBefore & 0x3F00) | targets | BLDCNT_EFFECT_DARKEN);
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
}

void KuroniaDim_Off(void)
{
    if (!sDimmed)
        return;
    sDimmed = FALSE;
    ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
    SetGpuReg(REG_OFFSET_BLDCNT, sDimBefore);
}

u8 KuroniaButtonMenu(u32 bg, u32 paletteNum, u32 baseBlock, const u8 *const *texts, const u8 *const *colors, u32 count, bool32 muteAPress)
{
    static const u8 sPlain[3] = {TEXT_COLOR_WHITE, TEXT_COLOR_DARK_GRAY, TEXT_COLOR_LIGHT_GRAY};
    struct WindowTemplate window;
    s32 height = (count <= 5) ? 20 : 112 / count, tilesDown = (count * height + 7) / 8, tilesAcross = 9, i;
    s32 top = tilesDown * 8 - count * height, font = (height >= 16) ? FONT_NORMAL : FONT_SMALL;
    u8 windowId;

    for (i = 0; i < count; i++)
        tilesAcross = max(tilesAcross, (GetStringWidth(font, texts[i], 0) + 16 + 7) / 8);
    tilesAcross = min(tilesAcross, 14);
    SetWindowTemplateFields(&window, bg, 30 - tilesAcross, 18 - tilesDown, tilesAcross, tilesDown, paletteNum, baseBlock);
    windowId = AddWindow(&window);
    FillWindowPixelBuffer(windowId, PIXEL_FILL(1));
    PutWindowTilemap(windowId);
    for (i = 0; i < count; i++)
        AddTextPrinterParameterized4(windowId, GetFontIdToFit(texts[i], font, 0, tilesAcross * 8 - 14), 8, top + i * height + (height - 16) / 2, 0, 0, colors != NULL ? colors[i] : sPlain, TEXT_SKIP_DRAW, texts[i]);
    sNoBox = TRUE;
    if (muteAPress)
        InitMenuMuted(windowId, FONT_NORMAL, 0, top + 1, height, count, 0);
    else
        InitMenuNormal(windowId, FONT_NORMAL, 0, top + 1, height, count, 0);
    sNoBox = FALSE;
    ScheduleBgCopyTilemapToVram(bg);
    return windowId;
}
