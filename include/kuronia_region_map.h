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

#endif // GUARD_KURONIA_REGION_MAP_H
