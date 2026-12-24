#include "global.h"
#include "kuronia_bag.h"
#include "kuronia_gfx.h"
#include "bg.h"
#include "item.h"
#include "menu.h"
#include "money.h"
#include "palette.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"

// See kuronia_bag.h.

#include "data/kuronia_bag_backdrop.h"

#define TAG_POCKET  0xD7A0
#define PAL_UI      1

// The places of the palette everything but the backdrop is drawn with (the same as in tools/kuronia/bag_screen.py).
enum { C_NONE, C_WHITE, C_INK, C_SOFT, C_GOLD, C_LIT, C_BAND, C_EDGE_ON, C_EDGE, C_ROW, C_DARK, C_SLANT, C_SHADOW, C_TINT1, C_TINT2, C_BOX };

static const u16 sUiPal[] = INCBIN_U16("graphics/kuronia/bag/ui.gbapal");
static const u8 sCardsGfx[] = INCBIN_U8("graphics/kuronia/bag/cards.4bpp");
static const u8 sBitsGfx[] = INCBIN_U8("graphics/kuronia/bag/bits.4bpp");
static const u8 sFrameStdGfx[] = INCBIN_U8("graphics/kuronia/bag/frame_std.4bpp");
static const u8 sFrameMsgGfx[] = INCBIN_U8("graphics/kuronia/bag/frame_msg.4bpp");
static const u32 sPocketsGfx[] = INCBIN_U32("graphics/kuronia/bag/pockets.4bpp");
static const u16 sPocketPals[][16] =
{
    INCBIN_U16("graphics/kuronia/bag/pocket_0.gbapal"),
    INCBIN_U16("graphics/kuronia/bag/pocket_1.gbapal"),
    INCBIN_U16("graphics/kuronia/bag/pocket_2.gbapal"),
    INCBIN_U16("graphics/kuronia/bag/pocket_3.gbapal"),
    INCBIN_U16("graphics/kuronia/bag/pocket_4.gbapal"),
};

// Global so that the translations' tables can name them (translations/*.txt).
const u8 gKBagText_Title[] = _("Bag");
const u8 gKBagText_Items[] = _("Items");
const u8 gKBagText_Balls[] = _("Poké Balls");
const u8 gKBagText_TmHm[] = _("TMs & HMs");
const u8 gKBagText_Berries[] = _("Berries");
const u8 gKBagText_KeyItems[] = _("Key Items");
const u8 gKBagText_Close[] = _("Close bag");
const u8 gKBagText_Use[] = _("Use");
const u8 gKBagText_Give[] = _("Give");
const u8 gKBagText_Toss[] = _("Toss");
const u8 gKBagText_Register[] = _("Register");
const u8 gKBagText_Deselect[] = _("Deselect");
const u8 gKBagText_Cancel[] = _("Cancel");
const u8 gKBagText_Check[] = _("Check");
const u8 gKBagText_Walk[] = _("Walk");
const u8 gKBagText_CheckTag[] = _("Check tag");
const u8 gKBagText_Confirm[] = _("Confirm");
const u8 gKBagText_Show[] = _("Show");
const u8 gKBagText_ByName[] = _("Name");
const u8 gKBagText_ByType[] = _("Type");
const u8 gKBagText_ByAmount[] = _("Amount");
const u8 gKBagText_ByIndex[] = _("Index");
const u8 gKBagText_Hm[] = _("HM{STR_VAR_1}{CLEAR 3}{STR_VAR_2}");
static const u8 sText_Times[] = _("x");

static const u8 *const sPocketNames[POCKETS_COUNT] =
{
    [POCKET_ITEMS] = gKBagText_Items,
    [POCKET_POKE_BALLS] = gKBagText_Balls,
    [POCKET_TM_HM] = gKBagText_TmHm,
    [POCKET_BERRIES] = gKBagText_Berries,
    [POCKET_KEY_ITEMS] = gKBagText_KeyItems,
};

static const struct OamData sPocketOam = { .shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 0 };
static const union AnimCmd sPocketAnim0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sPocketAnim1[] = { ANIMCMD_FRAME(16, 1), ANIMCMD_END };
static const union AnimCmd sPocketAnim2[] = { ANIMCMD_FRAME(32, 1), ANIMCMD_END };
static const union AnimCmd sPocketAnim3[] = { ANIMCMD_FRAME(48, 1), ANIMCMD_END };
static const union AnimCmd sPocketAnim4[] = { ANIMCMD_FRAME(64, 1), ANIMCMD_END };
static const union AnimCmd *const sPocketAnims[] = { sPocketAnim0, sPocketAnim1, sPocketAnim2, sPocketAnim3, sPocketAnim4 };
static const struct SpriteTemplate sPocketTemplate =
{
    .tileTag = TAG_POCKET,
    .paletteTag = TAG_POCKET,
    .oam = &sPocketOam,
    .anims = sPocketAnims,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static EWRAM_DATA u8 sPocketSprite = 0;

static void Print(u8 windowId, u8 font, u8 x, u8 y, u8 color, const u8 *text)
{
    u8 colors[3] = { C_NONE, color, C_NONE };      // no fill and no shadow: only the letters are drawn

    AddTextPrinterParameterized4(windowId, font, x, y, 0, 0, colors, TEXT_SKIP_DRAW, text);
}

static void Rect(u8 windowId, u8 color, s32 x, s32 y, s32 width, s32 height)
{
    if (width > 0 && height > 0)
        KuroniaFillRect(windowId, color, x, y, width, height);
}

// A piece of the sheet of small pictures (cells of 16x16, tools/kuronia/bag_screen.py).
static void Bit(u8 windowId, u8 cell, u8 x, u8 y, u8 width, u8 height)
{
    BlitBitmapRectToWindow(windowId, sBitsGfx, cell * 16, 0, 128, 16, x, y, width, height);
}

enum { BIT_COIN, BIT_BOX, BIT_TICKED, BIT_LEFT, BIT_RIGHT, BIT_CURSOR, BIT_KEY };

void KBag_LoadBackdrop(u8 *tilemapBuffer)
{
    u32 i;

    LoadBgTiles(2, sBackdropTiles, sizeof(sBackdropTiles), 0);
    CpuCopy16(sBackdropMap, tilemapBuffer, sizeof(sBackdropMap));
    for (i = 0; i < ARRAY_COUNT(sBackdropPalSlots); i++)
        LoadPalette(sBackdropPals[i], BG_PLTT_ID(sBackdropPalSlots[i]), PLTT_SIZE_4BPP);
    LoadPalette(sUiPal, BG_PLTT_ID(PAL_UI), PLTT_SIZE_4BPP);
}

// The boxes the game draws by itself (how many, yes or no, messages) take their frame from tiles 1 and 10 with
// palettes 14 and 13, and their inside and letters from palette 15: all three are made dark here.
void KBag_LoadFrames(void)
{
    static const u16 sBoxColors[] = { RGB(1, 2, 3), RGB(29, 30, 31), RGB(6, 8, 12) };       // inside, letters, their shadow

    LoadBgTiles(0, sFrameStdGfx, sizeof(sFrameStdGfx), 1);
    LoadBgTiles(0, sFrameMsgGfx, sizeof(sFrameMsgGfx), 10);
    LoadPalette(sUiPal, BG_PLTT_ID(13), PLTT_SIZE_4BPP);
    LoadPalette(sUiPal, BG_PLTT_ID(14), PLTT_SIZE_4BPP);
    LoadPalette(gStandardMenuPalette, BG_PLTT_ID(15), PLTT_SIZE_4BPP);
    LoadPalette(sBoxColors, BG_PLTT_ID(15) + 1, sizeof(sBoxColors));
}

void KBag_LoadSprites(void)
{
    struct SpriteSheet sheet = { (const u8 *)sPocketsGfx, sizeof(sPocketsGfx), TAG_POCKET };
    struct SpritePalette palette = { sPocketPals[0], TAG_POCKET };

    LoadSpriteSheet(&sheet);
    LoadSpritePalette(&palette);
    sPocketSprite = SPRITE_NONE;
}

// The open pocket's icon in its colors, over its card.
static void MovePocketSprite(u8 pocket)
{
    u32 index = IndexOfSpritePaletteTag(TAG_POCKET);

    if (sPocketSprite == SPRITE_NONE || index == 0xFF)
        return;
    LoadPalette(sPocketPals[pocket], OBJ_PLTT_ID(index), PLTT_SIZE_4BPP);
    StartSpriteAnim(&gSprites[sPocketSprite], pocket);
    gSprites[sPocketSprite].x = 100 + pocket * 27 + 16;
    gSprites[sPocketSprite].y = 2 + 16;
}

void KBag_CreatePocketSprite(u8 pocket)
{
    sPocketSprite = CreateSprite(&sPocketTemplate, 0, 0, 0);
    if (sPocketSprite == MAX_SPRITES)
        sPocketSprite = SPRITE_NONE;
    MovePocketSprite(pocket);
}

// A window of 8x3 tiles at tile (4, 0).
void KBag_DrawTitle(u8 windowId)
{
    FillWindowPixelBuffer(windowId, PIXEL_FILL(C_NONE));
    Print(windowId, FONT_NORMAL, 4, 5, C_INK, gKBagText_Title);
    PutWindowTilemap(windowId);
    CopyWindowToVram(windowId, COPYWIN_FULL);
}

// A window of 18x4 tiles at tile (12, 0).
void KBag_DrawPockets(u8 windowId, u8 open)
{
    u32 i;

    FillWindowPixelBuffer(windowId, PIXEL_FILL(C_NONE));
    for (i = 0; i < POCKETS_COUNT; i++)
        BlitBitmapRectToWindow(windowId, sCardsGfx, (i * 2 + (i == open)) * 32, 0, 320, 32, 3 + i * 27, 0, 27, 28);
    PutWindowTilemap(windowId);
    CopyWindowToVram(windowId, COPYWIN_FULL);
    MovePocketSprite(open);
}

// A window of 30x2 tiles at tile (0, 18): the open pocket's name between arrows, what SELECT does, the money.
void KBag_DrawFoot(u8 windowId, u8 pocket, bool8 canMove)
{
    const u8 *name = sPocketNames[pocket];
    s32 width = GetStringWidth(FONT_NORMAL, name, 0);
    s32 x = 54 - width / 2;
    u8 *money = gStringVar4;

    FillWindowPixelBuffer(windowId, PIXEL_FILL(C_NONE));
    Print(windowId, FONT_NORMAL, x, 1, C_INK, name);
    Bit(windowId, BIT_LEFT, x - 13, 5, 9, 9);
    Bit(windowId, BIT_RIGHT, x + width + 4, 5, 9, 9);
    if (canMove)
    {
        static const struct KuroniaKeyColors sColors = {C_SOFT, C_WHITE, C_NONE};

        KuroniaKeyRight(windowId, KBAR_RIGHT, KBAR_KEY_Y, &sColors, gKKeyText_Select, gKKeyText_Move);
    }
    ConvertIntToDecimalStringN(money, GetMoney(&gSaveBlock1Ptr->money), STR_CONV_MODE_LEFT_ALIGN, MAX_MONEY_DIGITS);
    x = KBAR_RIGHT - KuroniaKeyWidth(gKKeyText_Select, gKKeyText_Move) - 10 - GetStringWidth(FONT_SMALL, money, 0);     // it stays there without the key too
    Print(windowId, FONT_SMALL, x, 2, C_INK, money);
    Bit(windowId, BIT_COIN, x - 11, 5, 9, 9);
    PutWindowTilemap(windowId);
    CopyWindowToVram(windowId, COPYWIN_FULL);
}

// The list: a window of 18x14 tiles at tile (12, 4), so (96, 32) on the screen.
#define LIST_X      96
#define LIST_Y      32
#define ROW_RIGHT   (226 - LIST_X)

void KBag_ListBegin(u8 windowId)
{
    FillWindowPixelBuffer(windowId, PIXEL_FILL(C_NONE));
}

void KBag_ListRow(u8 windowId, u8 row, const u8 *name, u32 flags, u16 count)
{
    static const u8 sInset[12] = { 5, 4, 3, 2, 1, 0, 0, 1, 2, 3, 4, 5 };       // the pointed ends
    s32 left = ((flags & KBAG_ROW_INDENT) ? 109 : 99) - LIST_X;
    s32 y = KBAG_LIST_TOP - LIST_Y + row * KBAG_ROW_PITCH;
    bool32 chosen = (flags & KBAG_ROW_CHOSEN) != 0;
    u32 fill = chosen ? C_LIT : C_ROW;
    u32 edge = (flags & KBAG_ROW_MOVING) ? C_GOLD : chosen ? C_EDGE_ON : C_ROW;
    u32 i;

    Rect(windowId, C_NONE, 0, y, 229 - LIST_X, 12);     // what the row had before
    for (i = 0; i < 12; i++)
    {
        s32 x0 = left + sInset[i], x1 = ROW_RIGHT - sInset[i];

        Rect(windowId, (i == 0 || i == 11) ? edge : fill, x0, y + i, x1 - x0 + 1, 1);
        Rect(windowId, edge, x0, y + i, 1, 1);
        Rect(windowId, edge, x1, y + i, 1, 1);
    }
    if (chosen)
    {
        Rect(windowId, C_BAND, left + 5, y + 1, ROW_RIGHT - left - 9, 2);
        Bit(windowId, BIT_CURSOR, left + 6, y + 3, 5, 6);
    }
    if (flags & KBAG_ROW_BOX)
        Bit(windowId, (flags & KBAG_ROW_TICKED) ? BIT_TICKED : BIT_BOX, 99 - LIST_X, y + 2, 8, 8);
    Print(windowId, FONT_SMALL, left + 14, y - 2, chosen ? C_WHITE : (flags & KBAG_ROW_CLOSE) ? C_SOFT : C_INK, name);
    if (flags & KBAG_ROW_COUNT)     // in two columns, as the original has it: the sign, then the number against the right
    {
        u8 text[8];

        ConvertIntToDecimalStringN(text, count, STR_CONV_MODE_LEFT_ALIGN, MAX_ITEM_DIGITS);
        Print(windowId, FONT_SMALL, 219 - LIST_X - GetStringWidth(FONT_SMALL, text, 0), y - 2, chosen ? C_WHITE : C_INK, text);
        Print(windowId, FONT_SMALL, 200 - LIST_X, y - 2, chosen ? C_EDGE_ON : C_SOFT, sText_Times);
    }
}

// After the list has scrolled its window by a row: what the scroll left above the first row and under the last.
void KBag_ListScrolled(u8 windowId)
{
    Rect(windowId, C_NONE, 0, 0, 144, KBAG_LIST_TOP - LIST_Y);
    Rect(windowId, C_NONE, 0, KBAG_LIST_TOP - LIST_Y + KBAG_ROWS_SHOWN * KBAG_ROW_PITCH, 144, 8);
}

// The bar at the right says where in the list one is.
void KBag_ListEnd(u8 windowId, u16 shown, u16 total, u16 scroll)
{
    s32 height = 100, top = 0;

    if (total > KBAG_ROWS_SHOWN)
    {
        height = 100 * KBAG_ROWS_SHOWN / total;
        top = (100 - height) * scroll / (total - KBAG_ROWS_SHOWN);
    }
    Rect(windowId, C_DARK, 229 - LIST_X, 36 - LIST_Y, 3, 101);
    Rect(windowId, C_SLANT, 229 - LIST_X, 36 - LIST_Y + top, 3, height + 1);
    CopyWindowToVram(windowId, COPYWIN_GFX);
}

// The chosen item's count and name: a window of 12x6 tiles at tile (0, 4), so (0, 32) on the screen. Its picture
// is a sprite (src/item_menu_icons.c) on the stand the backdrop has.
void KBag_DrawItem(u8 windowId, const u8 *name, u16 count)
{
    FillWindowPixelBuffer(windowId, PIXEL_FILL(C_NONE));
    if (count != 0)
    {
        u8 text[8];
        u8 *end = StringCopy(text, sText_Times);

        ConvertIntToDecimalStringN(end, count, STR_CONV_MODE_LEFT_ALIGN, MAX_ITEM_DIGITS);
        Print(windowId, FONT_NARROW, 86 - GetStringWidth(FONT_NARROW, text, 0), 8, C_WHITE, text);
    }
    Print(windowId, GetFontIdToFit(name, FONT_NORMAL, 0, 76), 11, 31, C_WHITE, name);
    PutWindowTilemap(windowId);
    CopyWindowToVram(windowId, COPYWIN_FULL);
}

// What the item does, or what the bag asks: a window of 12x8 tiles at tile (0, 10), so (0, 80) on the screen.
// The texts were written for a wider box, so the widest of the small fonts in which every line fits is used.
void KBag_PrintDescription(u8 windowId, const u8 *text, bool8 bright)
{
    static const u8 sFonts[] = { FONT_SMALL, FONT_SMALL_NARROW, FONT_SMALL_NARROWER };
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sFonts) - 1; i++)
    {
        if (GetStringWidth(sFonts[i], text, 0) <= 78)
            break;
    }
    FillWindowPixelBuffer(windowId, PIXEL_FILL(C_NONE));
    Print(windowId, sFonts[i], 11, 0, bright ? C_INK : C_SOFT, text);
    CopyWindowToVram(windowId, COPYWIN_GFX);
}

// What to do with the picked item: cards one under another in a box at the lower right, over the list. The
// window is 11 tiles wide at tile 18, its foot at tile row 17; KBag_ActionsHeight says how tall.
#define ACTION_PITCH    15

u8 KBag_ActionsHeight(u8 count)
{
    return (count * ACTION_PITCH + 6 + 6 + 7) / 8;
}

void KBag_DrawActions(u8 windowId, const u8 *const *texts, u8 count, u8 chosen)
{
    s32 foot = KBag_ActionsHeight(count) * 8 - 7;       // the box's last line (137 on the screen)
    s32 top = foot - count * ACTION_PITCH;              // the first card's
    s32 x0 = 6, x1 = 86, y0 = top - 4;
    u32 i, j;

    FillWindowPixelBuffer(windowId, PIXEL_FILL(C_NONE));
    Rect(windowId, C_SHADOW, x0 + 3, y0 + 1, x1 - x0 - 3, foot - y0 + 1);
    Rect(windowId, C_SHADOW, x0 + 1, y0 + 3, x1 - x0 + 1, foot - y0 - 3);
    Rect(windowId, C_BOX, x0 + 2, y0, x1 - x0 - 3, foot - y0 + 1);
    Rect(windowId, C_BOX, x0, y0 + 2, x1 - x0 + 1, foot - y0 - 3);
    Rect(windowId, C_BOX, x0 + 1, y0 + 1, x1 - x0 - 1, foot - y0 - 1);
    Rect(windowId, C_SLANT, x0 + 2, y0, x1 - x0 - 3, 1);
    Rect(windowId, C_SLANT, x0 + 2, foot, x1 - x0 - 3, 1);
    Rect(windowId, C_SLANT, x0, y0 + 2, 1, foot - y0 - 3);
    Rect(windowId, C_SLANT, x1, y0 + 2, 1, foot - y0 - 3);
    Rect(windowId, C_SLANT, x0 + 1, y0 + 1, 1, 1);
    Rect(windowId, C_SLANT, x1 - 1, y0 + 1, 1, 1);
    Rect(windowId, C_SLANT, x0 + 1, foot - 1, 1, 1);
    Rect(windowId, C_SLANT, x1 - 1, foot - 1, 1, 1);
    for (i = 0; i < count; i++)
    {
        s32 x = 10, y = top + i * ACTION_PITCH, width = 72;
        bool32 on = (i == chosen);
        u32 edge = on ? C_EDGE_ON : C_EDGE;

        for (j = 0; j <= 12; j++)       // a card with its upper right corner cut
        {
            s32 cut = (j < 4) ? 4 - j : 0;

            Rect(windowId, C_SHADOW, x + 1, y + j + 1, width - cut + 1, 1);
        }
        for (j = 0; j <= 12; j++)
        {
            s32 cut = (j < 4) ? 4 - j : 0;

            Rect(windowId, (j == 0 || j == 12) ? edge : (on && j <= 4) ? C_BAND : on ? C_LIT : C_ROW, x, y + j, width - cut + 1, 1);
            Rect(windowId, edge, x, y + j, 1, 1);
            Rect(windowId, edge, x + width - cut, y + j, 1, 1);
        }
        Print(windowId, FONT_SMALL, x + 6, y - 1, on ? C_WHITE : C_SOFT, texts[i]);
    }
    CopyWindowToVram(windowId, COPYWIN_GFX);
}
