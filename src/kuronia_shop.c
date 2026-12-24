#include "global.h"
#include "kuronia_shop.h"
#include "kuronia_bag.h"
#include "kuronia_gfx.h"
#include "bg.h"
#include "decoration.h"
#include "decoration_inventory.h"
#include "event_data.h"
#include "gpu_regs.h"
#include "item.h"
#include "item_icon.h"
#include "overworld.h"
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

// See kuronia_shop.h. The sketch is tools/title_mock/ui_mocks.py's "tienda".

#define TAG_ICON    9110    // and the next: one for the picture that comes and one for the one that goes

// The bag's palette (src/kuronia_bag.c), with two places it only uses for the pockets' cards.
enum { C_NONE, C_WHITE, C_INK, C_SOFT, C_GOLD, C_LIT, C_BAND, C_EDGE_ON, C_EDGE, C_ROW, C_DARK, C_SLANT, C_SHADOW, C_RED, C_TINT2, C_BOX };
#define PAL_UI      1

enum { WIN_LIST, WIN_DESCRIPTION, WIN_FOOT, WIN_ITEM, WIN_TITLE, WIN_COUNT };

#define LIST_X      96
#define LIST_Y      32
#define COUNT_X     120     // of WIN_COUNT on the screen
#define COUNT_Y     72

// Global so that the translations' tables can name them (translations/*.txt).
const u8 gKShopText_Title[] = _("Shop");
const u8 gKShopText_Have[] = _("You have");
const u8 gKShopText_Exit[] = _("Exit");
const u8 gKShopText_HowMany[] = _("How many?");
const u8 gKShopText_Total[] = _("Total");
const u8 gKShopText_SoldOut[] = _("Sold out");
const u8 gKShopText_NoMoney[] = _("You don't have enough money.");
const u8 gKShopText_IsSoldOut[] = _("That item is sold out.");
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
    u8 iconIds[2];
    u8 icon;
    bool8 decorations;
};

static EWRAM_DATA struct KShop *sShop = NULL;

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
    [WIN_COUNT] = { .bg = 1, .tilemapLeft = COUNT_X / 8, .tilemapTop = COUNT_Y / 8, .width = 15, .height = 9, .paletteNum = PAL_UI, .baseBlock = 0x309 },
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
    return sShop->cursor == sShop->count;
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

// --- drawing --------------------------------------------------------------------------------------------------------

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
    if (IsSoldOut(item))
        PrintRight(WIN_LIST, FONT_SMALL, 219 - LIST_X, y, C_RED, gKShopText_SoldOut);
    else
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

static void ShowIcon(void)
{
    u32 which = sShop->icon ^= 1, item = OnExit() ? ITEM_LIST_END : sShop->items[sShop->cursor];
    u32 spriteId;

    RemoveIcon(which);
    if (sShop->decorations && !OnExit())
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

static void DrawItem(void)
{
    u8 name[64];
    u32 item = OnExit() ? ITEM_NONE : sShop->items[sShop->cursor];
    const u8 *description = gText_QuitShopping;

    if (OnExit())
        StringCopy(name, gKShopText_Exit);
    else
        CopyName(name, item);
    KBag_DrawItem(WIN_ITEM, name, 0);
    if (!OnExit())
    {
        description = sShop->decorations ? gDecorations[item].description : GetItemDescription(item);
        if (!sShop->decorations)
        {
            u8 *end = gStringVar4;

            PrintRight(WIN_ITEM, FONT_SMALL, 86, 4, C_SOFT, gKShopText_Have);
            *end++ = CHAR_x;
            ConvertIntToDecimalStringN(end, CountTotalItemQuantityInBag(item), STR_CONV_MODE_LEFT_ALIGN, MAX_ITEM_DIGITS + 1);
            PrintRight(WIN_ITEM, FONT_SMALL, 86, 15, C_WHITE, gStringVar4);
            CopyWindowToVram(WIN_ITEM, COPYWIN_GFX);
        }
    }
    KBag_PrintDescription(WIN_DESCRIPTION, description, FALSE);
    ShowIcon();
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
    else
    {
        PrintRight(WIN_FOOT, FONT_SMALL, x, 2, C_INK, Number(GetMoney(&gSaveBlock1Ptr->money)));
        KBag_DrawCoin(WIN_FOOT, x - GetStringWidth(FONT_SMALL, gStringVar4, 0) - 11, 5);
    }
    CopyWindowToVram(WIN_FOOT, COPYWIN_GFX);
}

static void DrawAmount(void)
{
    static const u8 sInset[] = {4, 2, 1, 1};
    s32 left = 126 - COUNT_X, right = 234 - COUNT_X, top = 74 - COUNT_Y, middle = 180 - COUNT_X, height = 67, row, i;
    const u8 *text;

    FillWindowPixelBuffer(WIN_COUNT, PIXEL_FILL(C_NONE));
    for (row = 0; row < height; row++)
    {
        s32 edge = min(row, height - 1 - row), inset = edge < (s32)ARRAY_COUNT(sInset) ? sInset[edge] : 0;

        KuroniaFillRect(WIN_COUNT, C_EDGE, left + inset, top + row, right - left + 1 - 2 * inset, 1);
        if (edge > 0)
            KuroniaFillRect(WIN_COUNT, row < 19 ? C_ROW : C_BOX, left + inset + 1, top + row, right - left - 1 - 2 * inset, 1);
    }
    Print(WIN_COUNT, FONT_SMALL, middle - GetStringWidth(FONT_SMALL, gKShopText_HowMany, 0) / 2, top + 1, C_WHITE, gKShopText_HowMany);
    for (i = 0; i < 6; i++)     // up and down
    {
        KuroniaFillRect(WIN_COUNT, C_EDGE_ON, middle - i, 97 - COUNT_Y + i, 1 + 2 * i, 1);
        KuroniaFillRect(WIN_COUNT, C_EDGE_ON, middle - i, 121 - COUNT_Y - i, 1 + 2 * i, 1);
    }
    gStringVar4[0] = CHAR_x;
    ConvertIntToDecimalStringN(gStringVar4 + 1, sShop->amount, STR_CONV_MODE_LEADING_ZEROS, sShop->maxAmount > 99 ? 3 : 2);
    Print(WIN_COUNT, FONT_NORMAL, middle - GetStringWidth(FONT_NORMAL, gStringVar4, 0) / 2, 101 - COUNT_Y, C_WHITE, gStringVar4);
    Print(WIN_COUNT, FONT_SMALL, 134 - COUNT_X, 124 - COUNT_Y, C_SOFT, gKShopText_Total);
    text = Number(sShop->price * sShop->amount);
    PrintRight(WIN_COUNT, FONT_SMALL, 227 - COUNT_X, 124 - COUNT_Y, C_GOLD, text);
    CopyWindowToVram(WIN_COUNT, COPYWIN_GFX);
}

// --- what is done ---------------------------------------------------------------------------------------------------

static void DimBehind(void)
{
    KuroniaDim(BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ, 0, 144);
}

static void ToList(u8 taskId)
{
    KuroniaDim_Off();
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
    CopyName(gStringVar1, sShop->items[sShop->cursor]);
    ConvertIntToDecimalStringN(gStringVar2, sShop->amount, STR_CONV_MODE_LEFT_ALIGN, MAX_ITEM_DIGITS);
    ConvertIntToDecimalStringN(gStringVar3, sShop->price * sShop->amount, STR_CONV_MODE_LEFT_ALIGN, MAX_MONEY_DIGITS);
    StringExpandPlaceholders(gStringVar4, gKShopText_Confirm);
    DrawFoot(gStringVar4, C_WHITE);
    DimBehind();
    CreateYesNoMenu(&sYesNoWindow, 1, 13, 0);
    gTasks[taskId].func = Task_YesNo;
}

static void Buy(u8 taskId)
{
    u32 item = sShop->items[sShop->cursor];

    KuroniaDim_Off();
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
        DrawItem();
        DrawList();     // what there is only one of is sold out now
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
        DrawAmount();
    }
    else if (JOY_NEW(A_BUTTON | B_BUTTON))
    {
        PlaySE(SE_SELECT);
        ClearWindowTilemap(WIN_COUNT);
        CopyWindowToVram(WIN_COUNT, COPYWIN_MAP);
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
        DrawAmount();
        PutWindowTilemap(WIN_COUNT);
        CopyWindowToVram(WIN_COUNT, COPYWIN_MAP);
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
    DrawItem();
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
    sShop->iconIds[0] = sShop->iconIds[1] = SPRITE_NONE;

    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    SetBgTilemapBuffer(1, sShop->menuMap);
    SetBgTilemapBuffer(2, sShop->backdropMap);
    ResetAllBgsCoordinates();
    KBag_LoadBackdrop((u8 *)sShop->backdropMap);
    LoadPalette(sRed, BG_PLTT_ID(PAL_UI) + C_RED, sizeof(sRed));
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    KBag_LoadFrames();
    for (i = WIN_LIST; i <= WIN_TITLE; i++)
    {
        FillWindowPixelBuffer(i, PIXEL_FILL(C_NONE));
        PutWindowTilemap(i);
    }
    Print(WIN_TITLE, FONT_NORMAL, 4, 5, C_INK, gKShopText_Title);
    CopyWindowToVram(WIN_TITLE, COPYWIN_GFX);
    DrawList();
    DrawItem();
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
