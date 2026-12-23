#include "global.h"
#include "kuronia_party.h"
#include "kuronia_gfx.h"
#include "kuronia_lang.h"
#include "bg.h"
#include "menu.h"
#include "palette.h"
#include "pokemon.h"
#include "window.h"
#include "constants/rgb.h"

// See kuronia_party.h.

#include "data/kuronia_party_backdrop.h"

// The places of a plate's palette (the same as in tools/kuronia/party_screen.py).
enum { C_NONE, C_BASE, C_BAND, C_EDGE, C_INNER, C_SHADOW, C_WHITE, C_DARK, C_GREY, C_GREEN, C_GREEN2, C_YELLOW, C_YELLOW2, C_RED, C_RED2, C_BLUE };

static const u16 sSlotPal[] = INCBIN_U16("graphics/kuronia/party/slot.gbapal");
static const u8 sPlatesGfx[] = INCBIN_U8("graphics/kuronia/party/plates.4bpp");
static const u8 sBitsGfx[] = INCBIN_U8("graphics/kuronia/party/bits.4bpp");
static const u8 sFrameGfx[] = INCBIN_U8("graphics/kuronia/bag/frame_std.4bpp");
static const u16 sFramePal[] = INCBIN_U16("graphics/kuronia/bag/ui.gbapal");

#define BITS_W  96
#define BITS_H  32

void KParty_LoadBackdrop(u8 bg, u8 *tilemapBuffer)
{
    LoadBgTiles(bg, sBackdropTiles, sizeof(sBackdropTiles), 0);
    CpuCopy16(sBackdropMap, tilemapBuffer, sizeof(sBackdropMap));
    LoadPalette(sBackdropPals, BG_PLTT_ID(0), sizeof(sBackdropPals));
}

void KParty_LoadSlotPalette(u8 paletteNum)
{
    LoadPalette(sSlotPal, BG_PLTT_ID(paletteNum), PLTT_SIZE_4BPP);
}

// The boxes the game draws by itself (messages, what to do with a Pokémon, yes or no) take their frame from
// `frameTile` with `framePalette`, and their inside and letters from the two text palettes: all made dark here.
void KParty_LoadBoxes(u8 bg, u16 frameTile, u8 framePalette, u8 textPalette1, u8 textPalette2)
{
    static const u16 sBoxColors[] = { RGB(1, 2, 3), RGB(29, 30, 31), RGB(6, 8, 12) };       // inside, letters, their shadow

    LoadBgTiles(bg, sFrameGfx, sizeof(sFrameGfx), frameTile);
    LoadPalette(sFramePal, BG_PLTT_ID(framePalette), PLTT_SIZE_4BPP);
    LoadPalette(gStandardMenuPalette, BG_PLTT_ID(textPalette1), PLTT_SIZE_4BPP);
    LoadPalette(sBoxColors, BG_PLTT_ID(textPalette1) + 1, sizeof(sBoxColors));
    LoadPalette(gStandardMenuPalette, BG_PLTT_ID(textPalette2), PLTT_SIZE_4BPP);
    LoadPalette(sBoxColors, BG_PLTT_ID(textPalette2) + 1, sizeof(sBoxColors));
}

void KParty_SetLook(u8 paletteNum, u8 look)
{
    LoadPalette(sLookColors[look], BG_PLTT_ID(paletteNum) + 1, sizeof(sLookColors[look]));
}

void KParty_BlitPlate(u8 windowId, u8 plate, u8 x, u8 y, u8 width, u8 height)
{
    if (width == 0 && height == 0)
    {
        x = y = 0;
        width = KPARTY_WINDOW_W;
        height = KPARTY_WINDOW_H;
    }
    if (x >= KPARTY_WINDOW_W || y >= KPARTY_WINDOW_H)
        return;
    if (x + width > KPARTY_WINDOW_W)
        width = KPARTY_WINDOW_W - x;
    if (y + height > KPARTY_WINDOW_H)
        height = KPARTY_WINDOW_H - y;
    // What was there goes first: the plate's own pixels are laid over, and where it has none the backdrop shows.
    KuroniaFillRect(windowId, C_NONE, x * 8, y * 8, width * 8, height * 8);
    BlitBitmapRectToWindow(windowId, sPlatesGfx, x * 8, plate * 40 + y * 8, 120, 120, x * 8, y * 8, width * 8, height * 8);
}

static void Bit(u8 windowId, u16 srcX, u16 srcY, u16 x, u16 y, u16 width, u16 height)
{
    BlitBitmapRectToWindow(windowId, sBitsGfx, srcX, srcY, BITS_W, BITS_H, x, y, width, height);
}

// Tessera Kuronia's HP: its slanted label ("PS" in Spanish), its gauge and the fill, green, yellow under half and
// red under a fifth, in two tones as in battle.
void KParty_DrawHp(u8 windowId, u16 hp, u16 maxHp)
{
    u32 fill = 0, bright = C_GREEN, deep = C_GREEN2;

    Bit(windowId, gKuroniaLanguage == KLANG_SPANISH ? 16 : 0, 0, 42, 18, 16, 7);
    Bit(windowId, 32, 0, KPARTY_GAUGE_X - 1, KPARTY_GAUGE_Y - 1, 50, 5);
    if (maxHp != 0 && hp != 0)
    {
        fill = (u32)hp * KPARTY_GAUGE_W / maxHp;
        if (fill == 0)
            fill = 1;
        if (fill > KPARTY_GAUGE_W)
            fill = KPARTY_GAUGE_W;
        if ((u32)hp * 5 <= maxHp)
            bright = C_RED, deep = C_RED2;
        else if ((u32)hp * 2 <= maxHp)
            bright = C_YELLOW, deep = C_YELLOW2;
        KuroniaFillRect(windowId, deep, KPARTY_GAUGE_X, KPARTY_GAUGE_Y, fill, 3);
        KuroniaFillRect(windowId, bright, KPARTY_GAUGE_X, KPARTY_GAUGE_Y + 1, fill, 1);
    }
}

// "181/231" in Kuronia's slanted digits, against the plate's right end.
void KParty_DrawHpNumbers(u8 windowId, u16 hp, u16 maxHp)
{
    u8 glyphs[10];
    u32 count = 0, i, value, div;
    s32 x;

    for (i = 0; i < 2; i++)
    {
        bool32 started = FALSE;

        value = (i == 0) ? hp : maxHp;
        for (div = 1000; div != 0; div /= 10)
        {
            u32 digit = value / div % 10;

            if (digit != 0 || started || div == 1)
            {
                glyphs[count++] = digit;
                started = TRUE;
            }
        }
        if (i == 0)
            glyphs[count++] = 10;       // the slash
    }
    x = 112;
    for (i = 0; i < count; i++)
        x -= (glyphs[i] == 10) ? 5 : 7;
    for (i = 0; i < count; i++)
    {
        Bit(windowId, glyphs[i] * 8, 8, x, 27, 8, 8);
        x += (glyphs[i] == 10) ? 5 : 7;
    }
}

void KParty_DrawGender(u8 windowId, u8 gender)
{
    if (gender == MON_MALE)
        Bit(windowId, 0, 16, 105, 5, 8, 10);
    else if (gender == MON_FEMALE)
        Bit(windowId, 8, 16, 105, 5, 8, 10);
}

// The Cancel plate is part of the backdrop, at tiles (23, 17) to (29, 18). When Confirm stands over it, both are
// that same plate, at rows 16 and 18.
void KParty_CopyCancelPlate(u16 *tilemap, u8 row)
{
    u32 x, y;

    for (y = 0; y < 2; y++)
    {
        for (x = 23; x < 30; x++)
            tilemap[(row + y) * 32 + x] = sBackdropMap[(17 + y) * 32 + x];
    }
}

void KParty_HideCancelPlate(u16 *tilemap)
{
    u32 x, y;

    for (y = 0; y < 2; y++)
    {
        for (x = 23; x < 30; x++)
            tilemap[(17 + y) * 32 + x] = sBackdropMap[(14 + y) * 32 + x];      // the backdrop three tiles up: its grid repeats every three
    }
}
