#ifndef GUARD_SHOP_H
#define GUARD_SHOP_H

extern struct ItemSlot gMartPurchaseHistory[3];

void CreatePokemartMenu(const u16 *itemsForSale);
void CreateDecorationShop1Menu(const u16 *itemsForSale);
void CreateDecorationShop2Menu(const u16 *itemsForSale);
void CB2_ExitSellMenu(void);

// For the buying screen (src/kuronia_shop.c)
const u16 *ShopMenu_GetItems(u16 *count, bool8 *decorations);
void ShopMenu_FreeItems(void);
void ShopMenu_RecordPurchase(u16 itemId, u16 quantity);
void ShopMenu_LeaveBuying(void);

#endif // GUARD_SHOP_H
