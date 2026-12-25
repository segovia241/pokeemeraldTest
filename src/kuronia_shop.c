#include "global.h"
#include "kuronia_shop.h"
#include "kuronia_bag.h"
#include "kuronia_gfx.h"
#include "bg.h"
#include "decompress.h"
#include "dma3.h"
#include "decoration.h"
#include "decoration_inventory.h"
#include "event_data.h"
#include "gpu_regs.h"
#include "graphics.h"
#include "item.h"
#include "item_icon.h"
#include "kuronia_dex.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "money.h"
#include "move.h"
#include "overworld.h"
#include "party_menu.h"
#include "palette.h"
#include "scanline_effect.h"
#include "shop.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "tv.h"
#include "window.h"
#include "constants/decorations.h"
#include "constants/items.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "data/kuronia_shop_pals.h"

// See kuronia_shop.h. Things stand on shelves, five to each, with their price under them (tools/title_mock/shop_shelf_mock.py; the
// pictures, tools/kuronia/shop_screen.py). Decorations, too large for a shelf, are a list like the bag's (ui_mocks.py's "tienda").

#define TAG_ICON    9110    // and those after it: one for each thing in sight (for the list, the picture that comes and the one that goes)
#define TAG_BEAM    9120
#define TAG_OUTLINE 9121

#define PER_SHELF   5
#define SHELVES     2
#define IN_SIGHT    (PER_SHELF * SHELVES)
#define SHELF_Y     24      // of WIN_LIST on the screen, when it has the shelves
#define PANEL_Y     104     // of WIN_DESCRIPTION
#define PAL_SHELF   2
#define PAL_AWNING  3
#define PAL_BAR     4

// The shelves' palette: shop_screen.py's.
enum { S_NONE, S_BOARD, S_LIGHT, S_RAIL_EDGE, S_RAIL, S_TAG, S_WHITE = 11, S_GOLD, S_RED, S_BLUE, S_INK };

// The bag's palette (src/kuronia_bag.c), with two places it only uses for the pockets' cards.
enum { C_NONE, C_WHITE, C_INK, C_SOFT, C_GOLD, C_LIT, C_BAND, C_EDGE_ON, C_EDGE, C_ROW, C_DARK, C_SLANT, C_SHADOW, C_RED, C_PANEL, C_BOX };
#define PAL_UI      1

enum { WIN_LIST, WIN_DESCRIPTION, WIN_FOOT, WIN_ITEM, WIN_TITLE };
// What the first ones are when there are shelves.
#define WIN_SHELF   WIN_LIST
#define WIN_PANEL   WIN_DESCRIPTION
#define WIN_MONEY   WIN_ITEM

enum { PANEL_ITEM, PANEL_AMOUNT, PANEL_CONFIRM };

#define LIST_X      96
#define LIST_Y      32

// Global so that the translations' tables can name them (translations/*.txt).
const u8 gKShopText_Title[] = _("Shop");
const u8 gKShopText_Have[] = _("You have");
const u8 gKShopText_Exit[] = _("Exit");
const u8 gKShopText_HowMany[] = _("How many?");
const u8 gKShopText_Total[] = _("Total");
const u8 gKShopText_SoldOut[] = _("Sold out");
const u8 gKShopText_NoMoney[] = _("You don't have enough money.");
const u8 gKShopText_IsSoldOut[] = _("That item is sold out.");
const u8 gKShopText_Left[] = _("Left");
const u8 gKShopText_Free[] = _("Free");
const u8 gKShopText_BuyIt[] = _("Will you buy it?");
const u8 gKShopText_Confirm[] = _("{STR_VAR_1} x{STR_VAR_2} for {STR_VAR_3}?");
const u8 gKShopText_Thanks[] = _("Thank you very much!");
const u8 gKShopText_NoRoom[] = _("There's no room in the Bag.");
const u8 gKShopText_Sent[] = _("It will be sent to your home PC.");
const u8 gKShopText_NoRoomDecor[] = _("There's no room for more of those.");
const u8 gKShopText_Gift[] = _("A gift: {STR_VAR_1} Premier Ball!");

struct KShop
{
    u16 backdropMap[BG_SCREEN_SIZE / 2], menuMap[BG_SCREEN_SIZE / 2];
    const u16 *items;
    u32 price;          // of one
    u16 count;          // of what is sold, without the row that leaves
    u16 cursor, scroll;
    s16 amount;
    u16 maxAmount;
    u16 gift;           // Premier Balls to be told of
    u8 iconIds[IN_SIGHT];
    s8 iconX[IN_SIGHT], iconY[IN_SIGHT];    // from the middle of the thing's foot to the sprite's
    u8 icon;
    u8 beam, outline;
    u8 top;             // the first shelf in sight
    bool8 dimmed;
    u32 outlineTiles[0x200 / 4];
    bool8 decorations;
};

static EWRAM_DATA struct KShop *sShop = NULL;

static const u32 sOneShelfGfx[] = INCBIN_U32("graphics/kuronia/shop/one.4bpp.smol");
static const u32 sTwoShelvesGfx[] = INCBIN_U32("graphics/kuronia/shop/two.4bpp.smol");
static const u32 sLongShelvesGfx[] = INCBIN_U32("graphics/kuronia/shop/long.4bpp.smol");
static const u8 sBeamGfx[] = INCBIN_U8("graphics/kuronia/shop/beam.4bpp");

static const struct OamData sBeamOam = { .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1 };
static const struct OamData sShortBeamOam = { .shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 1 };
static const struct OamData sOutlineOam = { .shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1 };

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 1 },
    { .bg = 1, .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 0 },
    { .bg = 2, .charBaseIndex = 2, .mapBaseIndex = 29, .priority = 2 },
};

static const struct WindowTemplate sWindows[] =
{
    [WIN_LIST] = { .bg = 0, .tilemapLeft = 12, .tilemapTop = 4, .width = 18, .height = 14, .paletteNum = PAL_UI, .baseBlock = 0x27 },
    [WIN_DESCRIPTION] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 10, .width = 12, .height = 8, .paletteNum = PAL_UI, .baseBlock = 0x123 },
    [WIN_FOOT] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = PAL_UI, .baseBlock = 0x183 },
    [WIN_ITEM] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 4, .width = 12, .height = 6, .paletteNum = PAL_UI, .baseBlock = 0x1BF },
    [WIN_TITLE] = { .bg = 0, .tilemapLeft = 4, .tilemapTop = 0, .width = 12, .height = 3, .paletteNum = PAL_UI, .baseBlock = 0x207 },
    DUMMY_WIN_TEMPLATE,
};

static const struct WindowTemplate sShelfWindows[] =
{
    [WIN_SHELF] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = SHELF_Y / 8, .width = 30, .height = 10, .paletteNum = PAL_SHELF, .baseBlock = 0x27 },
    [WIN_PANEL] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = PANEL_Y / 8, .width = 30, .height = 5, .paletteNum = PAL_UI, .baseBlock = 0x153 },
    [WIN_FOOT] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = PAL_UI, .baseBlock = 0x1E9 },
    [WIN_MONEY] = { .bg = 0, .tilemapLeft = 20, .tilemapTop = 0, .width = 10, .height = 3, .paletteNum = PAL_UI, .baseBlock = 0x225 },
    [WIN_TITLE] = { .bg = 0, .tilemapLeft = 4, .tilemapTop = 0, .width = 12, .height = 3, .paletteNum = PAL_UI, .baseBlock = 0x243 },
    DUMMY_WIN_TEMPLATE,
};

static const struct WindowTemplate sYesNoWindow = { .bg = 1, .tilemapLeft = 24, .tilemapTop = 14, .width = 5, .height = 4, .paletteNum = 15, .baseBlock = 0x398 };

static void Task_List(u8 taskId);
static void Task_Amount(u8 taskId);
static void Task_YesNo(u8 taskId);

static void Print(u8 windowId, u32 font, s32 x, s32 y, u32 color, const u8 *text)
{
    u8 colors[3] = {C_NONE, color, C_NONE};

    AddTextPrinterParameterized4(windowId, font, x, y, 0, 0, colors, TEXT_SKIP_DRAW, text);
}

static void PrintRight(u8 windowId, u32 font, s32 right, s32 y, u32 color, const u8 *text)
{
    Print(windowId, font, right - GetStringWidth(font, text, 0), y, color, text);
}

static const u8 *Number(u32 value)
{
    ConvertIntToDecimalStringN(gStringVar4, value, STR_CONV_MODE_LEFT_ALIGN, MAX_MONEY_DIGITS);
    return gStringVar4;
}

static bool32 OnExit(void)
{
    return sShop->decorations && sShop->cursor == sShop->count;     // the shelves are left with B
}

static u32 PriceOf(u32 item)
{
    return sShop->decorations ? gDecorations[item].price : GetItemPrice(item) >> IsPokeNewsActive(POKENEWS_SLATEPORT);
}

static bool32 IsSoldOut(u32 item)
{
    return !sShop->decorations && GetItemImportance(item) && (CheckBagHasItem(item, 1) || CheckPCHasItem(item, 1));
}

// A TM is told by its move too: its number says nothing.
static void CopyName(u8 *dest, u32 item)
{
    if (sShop->decorations)
    {
        StringCopy(dest, gDecorations[item].name);
        return;
    }
    dest = CopyItemName(item, dest);
    if (GetItemPocket(item) == POCKET_TM_HM)
    {
        *dest++ = CHAR_SPACE;
        StringCopy(dest, GetMoveName(ItemIdToBattleMoveId(item)));
    }
}

// --- the list of decorations --------------------------------------------------------------------------------------------------------

static void DrawRow(u32 index)
{
    u8 name[64];
    u32 row = index - sShop->scroll, item, y = KBAG_LIST_TOP - LIST_Y + row * KBAG_ROW_PITCH - 2;
    bool32 chosen = (index == sShop->cursor);

    if (index > sShop->count || row >= KBAG_ROWS_SHOWN)
        return;
    if (index == sShop->count)
    {
        KBag_ListRow(WIN_LIST, row, gKShopText_Exit, KBAG_ROW_CLOSE | (chosen ? KBAG_ROW_CHOSEN : 0), 0);
        return;
    }
    item = sShop->items[index];
    CopyName(name, item);
    KBag_ListRow(WIN_LIST, row, name, chosen ? KBAG_ROW_CHOSEN : 0, 0);
    PrintRight(WIN_LIST, FONT_SMALL, 219 - LIST_X, y, chosen ? C_WHITE : C_GOLD, Number(PriceOf(item)));
}

static void DrawList(void)
{
    u32 i;

    KBag_ListBegin(WIN_LIST);
    for (i = 0; i < KBAG_ROWS_SHOWN; i++)
        DrawRow(sShop->scroll + i);
    KBag_ListEnd(WIN_LIST, KBAG_ROWS_SHOWN, sShop->count + 1, sShop->scroll);
}

static void RemoveIcon(u32 which)
{
    if (sShop->iconIds[which] == SPRITE_NONE)
        return;
    FreeSpriteTilesByTag(TAG_ICON + which);
    FreeSpritePaletteByTag(TAG_ICON + which);
    DestroySprite(&gSprites[sShop->iconIds[which]]);
    sShop->iconIds[which] = SPRITE_NONE;
}

static void ShowDecoration(void)
{
    u32 which = sShop->icon ^= 1, item = OnExit() ? ITEM_LIST_END : sShop->items[sShop->cursor];
    u32 spriteId;

    RemoveIcon(which);
    if (!OnExit())
    {
        spriteId = AddDecorationIconObject(item, 23, 42, 1, TAG_ICON + which, TAG_ICON + which);
    }
    else
    {
        spriteId = AddItemIconSprite(TAG_ICON + which, TAG_ICON + which, item);
        if (spriteId != MAX_SPRITES)
        {
            gSprites[spriteId].x2 = 27;     // on the stand of the left panel, as in the bag
            gSprites[spriteId].y2 = 46;
            gSprites[spriteId].oam.priority = 1;
        }
    }
    if (spriteId != MAX_SPRITES)
        sShop->iconIds[which] = spriteId;
    RemoveIcon(which ^ 1);
}

static void DrawDecoration(void)
{
    u8 name[64];
    u32 item = OnExit() ? DECOR_NONE : sShop->items[sShop->cursor];

    if (OnExit())
        StringCopy(name, gKShopText_Exit);
    else
        CopyName(name, item);
    KBag_DrawItem(WIN_ITEM, name, 0);
    KBag_PrintDescription(WIN_DESCRIPTION, OnExit() ? gText_QuitShopping : gDecorations[item].description, FALSE);
    ShowDecoration();
}

// --- the shelves ----------------------------------------------------------------------------------------------------

static bool32 OneShelf(void)
{
    return sShop->count <= PER_SHELF;
}

static bool32 HasBar(void)
{
    return sShop->count > IN_SIGHT;
}

// The middle of the thing in that place, and the board it stands on.
static s32 PlaceX(u32 place)
{
    return HasBar() ? 29 + (place % PER_SHELF) * 44 : 30 + (place % PER_SHELF) * 45;
}

static s32 BoardY(u32 place)
{
    return OneShelf() ? 90 : 53 + (place / PER_SHELF) * 38;
}

static u32 CursorPlace(void)
{
    return sShop->cursor - sShop->top * PER_SHELF;
}

static void PrintTag(s32 middle, s32 y, u32 color, u32 shadow, const u8 *text)
{
    u8 colors[3] = {S_NONE, color, shadow};

    AddTextPrinterParameterized4(WIN_SHELF, FONT_SMALL, middle - (GetStringWidth(FONT_SMALL, text, 0) - 1) / 2, y, 0, 0, colors, TEXT_SKIP_DRAW, text);
}

// The board's edge and the rail under it with the prices: all of one shelf's, for a wide one can step on the next.
static void DrawRail(u32 shelf)
{
    s32 y = BoardY(shelf * PER_SHELF) - SHELF_Y, right = HasBar() ? 228 : 234, pass;
    u32 i, place;

    KuroniaFillRect(WIN_SHELF, S_BOARD, 5, y + 1, right - 4, 2);
    KuroniaFillRect(WIN_SHELF, S_RAIL_EDGE, 5, y + 3, right - 4, 1);
    KuroniaFillRect(WIN_SHELF, S_RAIL, 5, y + 4, right - 4, 8);
    KuroniaFillRect(WIN_SHELF, S_INK, 5, y + 12, right - 4, 1);
    for (pass = 0; pass < 2; pass++)
    {
        for (i = 0; i < PER_SHELF; i++)
        {
            u32 index = (sShop->top + shelf) * PER_SHELF + i, item, price;
            bool32 chosen = (index == sShop->cursor), red;
            const u8 *text;
            s32 x, width;

            if (index >= sShop->count || chosen != pass)
                continue;
            place = shelf * PER_SHELF + i;
            item = sShop->items[index];
            price = PriceOf(item);
            red = IsSoldOut(item) || price > GetMoney(&gSaveBlock1Ptr->money);
            text = IsSoldOut(item) ? gKShopText_SoldOut : price == 0 ? gKShopText_Free : Number(price);
            x = PlaceX(place);
            KuroniaFillRect(WIN_SHELF, S_RAIL_EDGE, x - 9, y, 19, 2);
            KuroniaFillRect(WIN_SHELF, S_RAIL_EDGE, x - 5, y + 2, 11, 1);
            width = GetStringWidth(FONT_SMALL, text, 0) + 6;
            x -= (width - 7) / 2 + 4;
            if (chosen)
                KuroniaFillRect(WIN_SHELF, S_WHITE, x, y + 2, width, 11);
            else
                KuroniaFillRect(WIN_SHELF, S_TAG, x, y + 4, width, 8);
            PrintTag(PlaceX(place), y, red ? S_RED : chosen ? S_BLUE : S_GOLD, chosen ? S_WHITE : S_INK, text);
        }
    }
}

// One thing's picture, 24x24, its colors' numbers one to a byte.
static void ReadPicture(u32 item, u8 *pixels)
{
    u8 *tiles = Alloc(0x120);
    u32 x, y;

    DecompressDataWithHeaderWram(GetItemIconPic(item), tiles);
    for (y = 0; y < 24; y++)
    {
        for (x = 0; x < 24; x++)
        {
            u32 two = tiles[(y / 8 * 3 + x / 8) * 32 + y % 8 * 4 + x % 8 / 2];

            pixels[y * 24 + x] = (x & 1) ? two >> 4 : two & 15;
        }
    }
    Free(tiles);
}

static void MovePicture(u32 place)
{
    struct Sprite *sprite;

    if (sShop->iconIds[place] == SPRITE_NONE)
        return;
    sprite = &gSprites[sShop->iconIds[place]];
    sprite->x = PlaceX(place) + sShop->iconX[place];
    sprite->y = BoardY(place) + sShop->iconY[place] - (place == CursorPlace() ? 2 : 0);
}

static void AddPicture(u32 place)
{
    u32 item = sShop->items[sShop->top * PER_SHELF + place], i;
    u32 left = 23, right = 0, bottom = 0;
    u8 *pixels = Alloc(24 * 24);
    u8 id;

    ReadPicture(item, pixels);
    for (i = 0; i < 24 * 24; i++)
    {
        if (pixels[i] != 0)
        {
            left = min(left, i % 24);
            right = max(right, i % 24);
            bottom = i / 24;
        }
    }
    Free(pixels);
    sShop->iconX[place] = 16 - left - (right + 1 - left) / 2;
    sShop->iconY[place] = 15 - bottom;
    id = AddItemIconSprite(TAG_ICON + place, TAG_ICON + place, item);
    if (id == MAX_SPRITES)
        return;
    sShop->iconIds[place] = id;
    gSprites[id].subpriority = 1;
    if (IsSoldOut(item))    // it is still there, dark
    {
        u32 offset = OBJ_PLTT_ID(gSprites[id].oam.paletteNum);

        for (i = 1; i < 16; i++)
        {
            u32 color = gPlttBufferUnfaded[offset + i];

            color = RGB(GET_R(color) * 2 / 5, GET_G(color) * 2 / 5, GET_B(color) * 2 / 5);
            gPlttBufferUnfaded[offset + i] = gPlttBufferFaded[offset + i] = color;
        }
    }
    MovePicture(place);
}

// The chosen thing's white edge, behind it: its shape one pixel to each side.
static void DrawOutline(void)
{
    u8 *pixels = Alloc(24 * 24), *tiles = (u8 *)sShop->outlineTiles;
    s32 x, y;

    ReadPicture(sShop->items[sShop->cursor], pixels);
    CpuFill32(0, tiles, sizeof(sShop->outlineTiles));
    #define SOLID(x, y) ((x) >= 0 && (x) < 24 && (y) >= 0 && (y) < 24 && pixels[(y) * 24 + (x)] != 0)
    for (y = -1; y < 25; y++)
        for (x = -1; x < 25; x++)
            if (SOLID(x - 1, y) || SOLID(x + 1, y) || SOLID(x, y - 1) || SOLID(x, y + 1))
                tiles[((y + 1) / 8 * 4 + (x + 1) / 8) * 32 + (y + 1) % 8 * 4 + (x + 1) % 8 / 2] |= ((x + 1) & 1) ? 0xF0 : 0x0F;
    #undef SOLID
    Free(pixels);
    RequestDma3Copy(tiles, (void *)(OBJ_VRAM0 + gSprites[sShop->outline].oam.tileNum * TILE_SIZE_4BPP), sizeof(sShop->outlineTiles), 1);
}

static void ShowChosen(void)
{
    u32 place = CursorPlace();
    struct Sprite *beam = &gSprites[sShop->beam], *outline = &gSprites[sShop->outline];

    MovePicture(place);
    beam->x = PlaceX(place);
    beam->y = BoardY(place) - (OneShelf() ? 32 : 16);
    outline->x = gSprites[sShop->iconIds[place]].x - 1;
    outline->y = gSprites[sShop->iconIds[place]].y - 1;
    DrawOutline();
}

static void DrawShelves(void)
{
    u32 i, rows = DIV_ROUND_UP(sShop->count, PER_SHELF);

    CopyToWindowPixelBuffer(WIN_SHELF, OneShelf() ? sOneShelfGfx : HasBar() ? sLongShelvesGfx : sTwoShelvesGfx, 0, 0);
    for (i = 0; i < IN_SIGHT; i++)
    {
        RemoveIcon(i);
        if (sShop->top * PER_SHELF + i < sShop->count)
        {
            KuroniaFillRect(WIN_SHELF, S_RAIL_EDGE, PlaceX(i) - 5, BoardY(i) - SHELF_Y - 1, 11, 1);     // what it stands on
            AddPicture(i);
        }
    }
    for (i = 0; i < (OneShelf() ? 1 : SHELVES); i++)
        DrawRail(i);
    if (HasBar())
    {
        s32 height = 71 * SHELVES / rows;

        KuroniaFillRect(WIN_SHELF, S_INK, 230, 30 - SHELF_Y, 3, 71);
        KuroniaFillRect(WIN_SHELF, S_BLUE, 230, 30 - SHELF_Y + (71 - height) * sShop->top / (rows - SHELVES), 3, height);
    }
    ShowChosen();
    CopyWindowToVram(WIN_SHELF, COPYWIN_GFX);
}

static void DrawMoney(void)
{
    s32 x = 234 - 160;

    FillWindowPixelBuffer(WIN_MONEY, PIXEL_FILL(C_NONE));
    PrintRight(WIN_MONEY, FONT_SMALL, x, 7, C_WHITE, Number(GetMoney(&gSaveBlock1Ptr->money)));
    KBag_DrawCoin(WIN_MONEY, x - GetStringWidth(FONT_SMALL, gStringVar4, 0) - 13, 9);
    CopyWindowToVram(WIN_MONEY, COPYWIN_GFX);
}

static const u8 *Times(u32 count, u32 digits)
{
    gStringVar4[0] = CHAR_x;
    ConvertIntToDecimalStringN(gStringVar4 + 1, count, digits != 0 ? STR_CONV_MODE_LEADING_ZEROS : STR_CONV_MODE_LEFT_ALIGN, digits != 0 ? digits : MAX_ITEM_DIGITS + 1);
    return gStringVar4;
}

// Under the shelves: what the chosen thing is; how many, with the sum and what would be left; or what is about to be bought.
static void DrawPanel(u32 what)
{
    static const u8 sInset[] = {4, 2, 1, 1};
    u8 name[64], text[32];
    u32 item = sShop->items[sShop->cursor], total = sShop->price * sShop->amount;
    s32 height = 38, row, i;

    FillWindowPixelBuffer(WIN_PANEL, PIXEL_FILL(C_NONE));
    KuroniaFillRect(WIN_PANEL, C_BOX, 3, 0, 234, 5);        // the bag's backdrop has its own panels there
    for (row = 0; row < height; row++)
    {
        s32 edge = min(row, height - 1 - row), inset = edge < (s32)ARRAY_COUNT(sInset) ? sInset[edge] : 0;

        KuroniaFillRect(WIN_PANEL, C_EDGE, 3 + inset, 1 + row, 234 - 2 * inset, 1);
        if (edge > 0)
            KuroniaFillRect(WIN_PANEL, C_PANEL, 4 + inset, 1 + row, 232 - 2 * inset, 1);
    }
    CopyName(name, item);
    StringCopy(text, gKShopText_Have);
    i = StringLength(text);
    text[i++] = CHAR_SPACE;
    StringCopy(text + i, Times(CountTotalItemQuantityInBag(item), 0));
    if (what == PANEL_ITEM)
    {
        s32 left = 229 - GetStringWidth(FONT_SMALL, text, 0);
        u8 colors[3] = {C_NONE, C_SOFT, C_NONE};
        u32 font;

        Print(WIN_PANEL, FONT_SMALL, left, 2, C_SOFT, text);
        Print(WIN_PANEL, GetFontIdToFit(name, FONT_NORMAL, 0, left - 17), 11, 1, C_WHITE, name);
        font = KuroniaFitText(gStringVar3, GetItemDescription(item), gKuroniaFontsSmall, 218, 22, 11);
        AddTextPrinterParameterized4(WIN_PANEL, font, 11, 14, 0, 11 - GetFontAttribute(font, FONTATTR_MAX_LETTER_HEIGHT), colors, TEXT_SKIP_DRAW, gStringVar3);
    }
    else if (what == PANEL_AMOUNT)
    {
        u32 digits = sShop->maxAmount > 99 ? 3 : 2;

        Print(WIN_PANEL, GetFontIdToFit(name, FONT_NORMAL, 0, 78), 11, 3, C_WHITE, name);
        Print(WIN_PANEL, FONT_SMALL, 11, 20, C_SOFT, text);
        KuroniaFillRect(WIN_PANEL, C_EDGE, 92, 7, 1, 26);
        KuroniaFillRect(WIN_PANEL, C_EDGE, 148, 7, 1, 26);
        for (i = 0; i < 6; i++)     // up and down
        {
            KuroniaFillRect(WIN_PANEL, C_EDGE_ON, 120 - i, 5 + i, 1 + 2 * i, 1);
            KuroniaFillRect(WIN_PANEL, C_EDGE_ON, 120 - i, 34 - i, 1 + 2 * i, 1);
        }
        Print(WIN_PANEL, FONT_NORMAL, 121 - (GetStringWidth(FONT_NORMAL, Times(sShop->amount, digits), 0) - 1) / 2, 11, C_WHITE, gStringVar4);
        Print(WIN_PANEL, FONT_SMALL, 156, 4, C_SOFT, gKShopText_Total);
        PrintRight(WIN_PANEL, FONT_SMALL, 230, 4, C_GOLD, Number(total));
        Print(WIN_PANEL, FONT_SMALL, 156, 20, C_SOFT, gKShopText_Left);
        PrintRight(WIN_PANEL, FONT_SMALL, 230, 20, C_WHITE, Number(GetMoney(&gSaveBlock1Ptr->money) - total));
    }
    else
    {
        Print(WIN_PANEL, GetFontIdToFit(name, FONT_NORMAL, 0, 130), 11, 3, C_WHITE, name);
        PrintRight(WIN_PANEL, FONT_NORMAL, 179, 4, C_WHITE, Times(sShop->amount, 0));
        Print(WIN_PANEL, FONT_SMALL, 11, 20, C_SOFT, gKShopText_Total);
        PrintRight(WIN_PANEL, FONT_SMALL, 179, 20, C_GOLD, total != 0 ? Number(total) : gKShopText_Free);
    }
    CopyWindowToVram(WIN_PANEL, COPYWIN_GFX);
}

// The shelves go dark and what is being bought stays lit: window 0 is its place, window 1 all of them.
static void DimShelves(bool32 dim)
{
    u32 place = CursorPlace();
    s32 x = PlaceX(place), y = BoardY(place);

    if (sShop->dimmed == dim)
        return;
    sShop->dimmed = dim;
    if (!dim)
    {
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_WIN1_ON);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        return;
    }
    SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(x - 19, x + 20));
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(OneShelf() ? 45 : y - 25, y + 13));
    SetGpuReg(REG_OFFSET_WIN1H, WIN_RANGE(0, DISPLAY_WIDTH));
    SetGpuReg(REG_OFFSET_WIN1V, WIN_RANGE(28, 104));
    SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG_ALL | WININ_WIN0_OBJ | WININ_WIN1_BG_ALL | WININ_WIN1_OBJ | WININ_WIN1_CLR);
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ);
    SetGpuReg(REG_OFFSET_BLDY, 8);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ | BLDCNT_EFFECT_DARKEN);
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_WIN1_ON);
}

// Everything on them: their pictures' own palettes, one each, and the beam's.
static void LoadShelves(void)
{
    struct SpriteTemplate template = { .tileTag = TAG_BEAM, .paletteTag = TAG_BEAM, .oam = OneShelf() ? &sBeamOam : &sShortBeamOam, .anims = gDummySpriteAnimTable, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy };
    struct SpriteSheet beam = { OneShelf() ? sBeamGfx + 0x400 : sBeamGfx, OneShelf() ? 0x800 : 0x400, TAG_BEAM };
    struct SpriteSheet outline = { sShop->outlineTiles, sizeof(sShop->outlineTiles), TAG_OUTLINE };
    struct SpritePalette palette = { sBeamPal, TAG_BEAM };

    LoadPalette(sShelfPal, BG_PLTT_ID(PAL_SHELF), PLTT_SIZE_4BPP);
    LoadPalette(sAwningPal, BG_PLTT_ID(PAL_AWNING), PLTT_SIZE_4BPP);
    LoadPalette(sBarPal, BG_PLTT_ID(PAL_BAR), PLTT_SIZE_4BPP);
    LoadPalette(sPanelColor, BG_PLTT_ID(PAL_UI) + C_PANEL, sizeof(sPanelColor));
    if (OneShelf())
        SetBgTilemapPalette(0, 0, SHELF_Y / 8, 30, 3, PAL_AWNING);
    if (HasBar())
        SetBgTilemapPalette(0, 28, SHELF_Y / 8, 2, 10, PAL_BAR);
    LoadSpriteSheet(&beam);
    LoadSpriteSheet(&outline);
    LoadSpritePalette(&palette);
    sShop->beam = CreateSprite(&template, 0, 0, 3);
    template.tileTag = TAG_OUTLINE;
    template.oam = &sOutlineOam;
    sShop->outline = CreateSprite(&template, 0, 0, 2);
    ChangeBgY(1, 4 << 8, BG_COORD_SET);     // yes and no, in the middle of the panel
}

static void DrawAll(void)
{
    if (sShop->decorations)
    {
        DrawList();
        DrawDecoration();
    }
    else
    {
        DrawShelves();
        DrawPanel(PANEL_ITEM);
        DrawMoney();
    }
}

// The bar: what the shop has to say, or else the money.
static void DrawFoot(const u8 *message, u32 color)
{
    static const struct KuroniaKeyColors sColors = {C_SOFT, C_WHITE, C_NONE};
    s32 x;

    FillWindowPixelBuffer(WIN_FOOT, PIXEL_FILL(C_NONE));
    x = KuroniaKeyRight(WIN_FOOT, KBAR_RIGHT, KBAR_KEY_Y, &sColors, gKKeyText_B, gKKeyText_Back);
    if (message != NULL)
    {
        Print(WIN_FOOT, GetFontIdToFit(message, FONT_NORMAL, 0, x - 8), 8, 1, color, message);
    }
    else if (sShop->decorations)    // over the shelves it is at the top, always in sight
    {
        PrintRight(WIN_FOOT, FONT_SMALL, x, 2, C_INK, Number(GetMoney(&gSaveBlock1Ptr->money)));
        KBag_DrawCoin(WIN_FOOT, x - GetStringWidth(FONT_SMALL, gStringVar4, 0) - 11, 5);
    }
    CopyWindowToVram(WIN_FOOT, COPYWIN_GFX);
}

// --- what is done ---------------------------------------------------------------------------------------------------

static void DimBehind(void)
{
    if (!sShop->decorations)
    {
        DimShelves(TRUE);
        return;
    }
    KuroniaDim(BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ, 0, 144);
}

static void DimOff(void)
{
    if (sShop->decorations)
        KuroniaDim_Off();
    else
        DimShelves(FALSE);
}

static void ToList(u8 taskId)
{
    DimOff();
    if (!sShop->decorations)
        DrawPanel(PANEL_ITEM);
    DrawFoot(NULL, C_WHITE);
    gTasks[taskId].func = Task_List;
}

static void Task_Close(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    if (!sShop->decorations)
        ShopMenu_FreeItems();
    FreeAllWindowBuffers();
    Free(sShop);
    sShop = NULL;
    DestroyTask(taskId);
    ShopMenu_LeaveBuying();
}

static void Task_Message(u8 taskId)
{
    if (!JOY_NEW(A_BUTTON | B_BUTTON))
        return;
    PlaySE(SE_SELECT);
    if (sShop->gift != 0)
    {
        ConvertIntToDecimalStringN(gStringVar1, sShop->gift, STR_CONV_MODE_LEFT_ALIGN, MAX_ITEM_DIGITS);
        StringExpandPlaceholders(gStringVar4, gKShopText_Gift);
        sShop->gift = 0;
        DrawFoot(gStringVar4, C_GOLD);
        return;
    }
    ToList(taskId);
}

static void Say(u8 taskId, const u8 *text, u32 color)
{
    DrawFoot(text, color);
    gTasks[taskId].func = Task_Message;
}

static void Ask(u8 taskId)
{
    if (!sShop->decorations)
    {
        DrawPanel(PANEL_CONFIRM);
        DrawFoot(gKShopText_BuyIt, C_WHITE);
    }
    else
    {
        CopyName(gStringVar1, sShop->items[sShop->cursor]);
        ConvertIntToDecimalStringN(gStringVar2, sShop->amount, STR_CONV_MODE_LEFT_ALIGN, MAX_ITEM_DIGITS);
        ConvertIntToDecimalStringN(gStringVar3, sShop->price * sShop->amount, STR_CONV_MODE_LEFT_ALIGN, MAX_MONEY_DIGITS);
        StringExpandPlaceholders(gStringVar4, gKShopText_Confirm);
        DrawFoot(gStringVar4, C_WHITE);
    }
    DimBehind();
    CreateYesNoMenu(&sYesNoWindow, 1, 13, 0);
    gTasks[taskId].func = Task_YesNo;
}

static void Buy(u8 taskId)
{
    u32 item = sShop->items[sShop->cursor];

    DimOff();
    if (sShop->decorations ? !DecorationAdd(item) : !AddBagItem(item, sShop->amount))
    {
        Say(taskId, sShop->decorations ? gKShopText_NoRoomDecor : gKShopText_NoRoom, C_RED);
        return;
    }
    IncrementGameStat(GAME_STAT_SHOPPED);
    RemoveMoney(&gSaveBlock1Ptr->money, sShop->price * sShop->amount);
    PlaySE(SE_SHOP);
    if (!sShop->decorations)
    {
        GetSetItemObtained(item, FLAG_SET_ITEM_OBTAINED);
        ShopMenu_RecordPurchase(item, sShop->amount);
        if ((I_PREMIER_BALL_BONUS <= GEN_7 && item == ITEM_POKE_BALL) || (I_PREMIER_BALL_BONUS >= GEN_8 && GetItemPocket(item) == POCKET_POKE_BALLS))
        {
            u32 room = GetFreeSpaceForItemInBag(ITEM_PREMIER_BALL);

            sShop->gift = min(sShop->amount / 10, room);
            if (sShop->gift != 0)
                AddBagItem(ITEM_PREMIER_BALL, sShop->gift);
        }
        DrawAll();      // what there is only one of is sold out now, and some may be too dear
    }
    Say(taskId, sShop->decorations ? gKShopText_Sent : gKShopText_Thanks, C_WHITE);
}

static void Task_YesNo(u8 taskId)
{
    switch (Menu_ProcessInputNoWrapClearOnChoose())
    {
    case 0:
        Buy(taskId);
        break;
    case 1:
    case MENU_B_PRESSED:
        PlaySE(SE_SELECT);
        ToList(taskId);
        break;
    }
}

static void Task_Amount(u8 taskId)
{
    if (AdjustQuantityAccordingToDPadInput(&sShop->amount, sShop->maxAmount))
    {
        DrawPanel(PANEL_AMOUNT);
    }
    else if (JOY_NEW(A_BUTTON | B_BUTTON))
    {
        PlaySE(SE_SELECT);
        if (JOY_NEW(A_BUTTON))
            Ask(taskId);
        else
            ToList(taskId);
    }
}

static void Choose(u8 taskId)
{
    u32 item = sShop->items[sShop->cursor], money = GetMoney(&gSaveBlock1Ptr->money);

    sShop->price = PriceOf(item);
    sShop->amount = 1;
    if (IsSoldOut(item))
    {
        Say(taskId, gKShopText_IsSoldOut, C_RED);
    }
    else if (money < sShop->price)
    {
        Say(taskId, gKShopText_NoMoney, C_RED);
    }
    else if (sShop->decorations || GetItemImportance(item))
    {
        Ask(taskId);
    }
    else
    {
        sShop->maxAmount = (sShop->price == 0) ? MAX_BAG_ITEM_CAPACITY : min(money / sShop->price, MAX_BAG_ITEM_CAPACITY);
        DrawPanel(PANEL_AMOUNT);
        DrawFoot(gKShopText_HowMany, C_WHITE);
        DimBehind();
        gTasks[taskId].func = Task_Amount;
    }
}

static void MoveCursor(s32 step)
{
    s32 last = sShop->count, old = sShop->cursor, to = old + step;
    u32 scroll = sShop->scroll;

    if (to < 0)
        to = 0;
    if (to > last)
        to = last;
    if (to == old)
        return;
    PlaySE(SE_SELECT);
    sShop->cursor = to;
    if (to < (s32)scroll)
        scroll = to;
    else if (to >= (s32)scroll + KBAG_ROWS_SHOWN)
        scroll = to - KBAG_ROWS_SHOWN + 1;
    if (scroll != sShop->scroll)
    {
        sShop->scroll = scroll;
        DrawList();
    }
    else
    {
        DrawRow(old);
        DrawRow(to);
        CopyWindowToVram(WIN_LIST, COPYWIN_GFX);
    }
    DrawDecoration();
}

static void MoveOnShelves(s32 step)
{
    s32 last = sShop->count - 1, old = sShop->cursor, to = old + step;
    u32 oldPlace = CursorPlace(), shelf;

    if (step == PER_SHELF && to > last && old / PER_SHELF < last / PER_SHELF)
        to = last;      // nothing right under it: the last one
    if (to < 0 || to > last)
        return;
    PlaySE(SE_SELECT);
    sShop->cursor = to;
    shelf = to / PER_SHELF;
    if (shelf < sShop->top || shelf >= sShop->top + SHELVES)
    {
        sShop->top = shelf < sShop->top ? shelf : shelf - SHELVES + 1;
        DrawShelves();
    }
    else
    {
        MovePicture(oldPlace);
        DrawRail(oldPlace / PER_SHELF);
        if (CursorPlace() / PER_SHELF != oldPlace / PER_SHELF)
            DrawRail(CursorPlace() / PER_SHELF);
        ShowChosen();
        CopyWindowToVram(WIN_SHELF, COPYWIN_GFX);
    }
    DrawPanel(PANEL_ITEM);
}

static void Task_List(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    if (JOY_NEW(B_BUTTON) || (JOY_NEW(A_BUTTON) && OnExit()))
    {
        PlaySE(SE_SELECT);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_Close;
    }
    else if (JOY_NEW(A_BUTTON))
    {
        PlaySE(SE_SELECT);
        Choose(taskId);
    }
    else if (!sShop->decorations)
    {
        if (JOY_REPEAT(DPAD_LEFT))
            MoveOnShelves(-1);
        else if (JOY_REPEAT(DPAD_RIGHT))
            MoveOnShelves(1);
        else if (JOY_REPEAT(DPAD_UP))
            MoveOnShelves(-PER_SHELF);
        else if (JOY_REPEAT(DPAD_DOWN))
            MoveOnShelves(PER_SHELF);
    }
    else if (JOY_REPEAT(DPAD_UP))
        MoveCursor(-1);
    else if (JOY_REPEAT(DPAD_DOWN))
        MoveCursor(1);
    else if (JOY_REPEAT(DPAD_LEFT))
        MoveCursor(-KBAG_ROWS_SHOWN);
    else if (JOY_REPEAT(DPAD_RIGHT))
        MoveCursor(KBAG_ROWS_SHOWN);
}

// --- opening --------------------------------------------------------------------------------------------------------

static void CB2_KShop(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB_KShop(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

void CB2_KShop_Open(void)
{
    static const u16 sRed[] = {RGB(31, 15, 15)};
    u32 i;

    SetVBlankHBlankCallbacksToNull();
    ResetVramOamAndBgCntRegs();
    ClearScheduledBgCopiesToVram();
    ScanlineEffect_Stop();
    ResetTempTileDataBuffers();
    ResetPaletteFade();
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetTasks();

    sShop = AllocZeroed(sizeof(*sShop));
    sShop->items = ShopMenu_GetItems(&sShop->count, &sShop->decorations);
    for (i = 0; i < IN_SIGHT; i++)
        sShop->iconIds[i] = SPRITE_NONE;

    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    SetBgTilemapBuffer(1, sShop->menuMap);
    SetBgTilemapBuffer(2, sShop->backdropMap);
    ResetAllBgsCoordinates();
    KBag_LoadBackdrop((u8 *)sShop->backdropMap);
    LoadPalette(sRed, BG_PLTT_ID(PAL_UI) + C_RED, sizeof(sRed));
    InitWindows(sShop->decorations ? sWindows : sShelfWindows);
    DeactivateAllTextPrinters();
    KBag_LoadFrames();
    for (i = WIN_LIST; i <= WIN_TITLE; i++)
    {
        FillWindowPixelBuffer(i, PIXEL_FILL(C_NONE));
        PutWindowTilemap(i);
    }
    Print(WIN_TITLE, FONT_NORMAL, 4, 5, C_INK, gKShopText_Title);
    CopyWindowToVram(WIN_TITLE, COPYWIN_GFX);
    if (!sShop->decorations)
        LoadShelves();
    DrawAll();
    DrawFoot(NULL, C_WHITE);
    ScheduleBgCopyTilemapToVram(0);
    ScheduleBgCopyTilemapToVram(1);
    ScheduleBgCopyTilemapToVram(2);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    ShowBg(1);
    ShowBg(2);

    CreateTask(Task_List, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_KShop);
    SetMainCallback2(CB2_KShop);
}
