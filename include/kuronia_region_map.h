#ifndef GUARD_KURONIA_REGION_MAP_H
#define GUARD_KURONIA_REGION_MAP_H

// The region map in the look of HeartGold and SoulSilver's, for the regions that have one made with
// tools/kuronia/region_map/hgss_map.py: the map looked at (wall maps, the Town Map) and the one Fly chooses on.
// The game's own map screens (src/region_map.c, src/field_region_map.c) are as they were: they call these when the
// region has such a map, and still serve the other regions, the PokéNav and the Pokédex.

#include "main.h"

extern bool8 gKuroniaRegionMapOwnGfx;       // src/region_map.c then loads no picture of its own: the cursor, the player and the grid only

bool32 KuroniaRegionMap_Has(void);          // the region the player is in has such a map
void KuroniaRegionMap_Open(MainCallback exitCallback);
void KuroniaRegionMap_OpenFly(void);

// The Pokédex's area page (src/pokedex_area_screen.c) over that map. The page keeps its layers: 3 is the map, here the whole of it as one
// picture; 2 is the mark, here a dark tile over every square of the screen but those where the species lives (`lit`, 32x20, nonzero = lit);
// 1 carries the page's tabs and, here, the bar of every screen with the species' icon and name.
void KuroniaRegionMap_DexLoad(const u16 *lit);
void KuroniaRegionMap_DexSpot(s32 x, s32 y);             // a place off the roads where it lives: a lit disc and a ring
void KuroniaRegionMap_DexBar(u32 species, bool32 nowhere);
void KuroniaRegionMap_DexFrame(void);                    // every frame: the dark breathes
void KuroniaRegionMap_DexClose(void);

#endif // GUARD_KURONIA_REGION_MAP_H
