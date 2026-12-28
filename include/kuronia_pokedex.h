#ifndef GUARD_KURONIA_POKEDEX_H
#define GUARD_KURONIA_POKEDEX_H

// The Pokédex's first screen, the list, redrawn (previews/menu/paleta_bw2_boceto.png): five rows that bend as a wheel, each with
// the species' icon in a six-sided frame, the first and last half faded; at the left the chosen one's picture over the color of its
// type, its number, name and types (moved to by the player, the rows slide into place and it cries and moves as in battle); seen and caught in a strip above; every screen's bar below. Black 2 and White 2's colors.
//
// The Pokédex's own tasks (src/pokedex.c, src/pokedex_plus_hgss.c) still run it: what is listed, what is chosen, the search,
// the pages of an entry. They call these where they drew theirs. Art: tools/kuronia/dex_list_screen.py.
#define KURONIA_DEX_LIST    TRUE

void KuroniaDexList_LoadBgs(void);              // backgrounds, palettes and windows; after the Pokédex set its own layers up
void KuroniaDexList_LoadSprites(void);          // sheets and palettes; after ResetSpriteData
void KuroniaDexList_Show(u32 selected);         // everything that depends on the chosen entry
void KuroniaDexList_StopAnim(void);             // before the chosen one's picture is destroyed or handed over
void KuroniaDexList_Leave(void);                // before another page takes the screen: only the chosen one's picture stays
void KuroniaDexList_Registers(void);

// START's menu, as every menu of actions. Call each frame while it is open: KDEX_MENU_OPEN, KDEX_MENU_CLOSED (B or START), or the choice.
enum { KDEX_MENU_OPEN = -2, KDEX_MENU_CLOSED = -1 };
s32 KuroniaDexList_Menu(void);

#endif // GUARD_KURONIA_POKEDEX_H
