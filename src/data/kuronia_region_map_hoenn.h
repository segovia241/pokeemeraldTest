// Made by tools/kuronia/region_map/hgss_map.py hoenn --rom: the map of Hoenn for src/kuronia_region_map.c.
static const u32 sKMapHoenn_TerrainGfx[] = INCGFX_U32("graphics/kuronia/region_map/hoenn/terrain.png", ".8bpp.smol", "-num_tiles 381 -Wnum_tiles");
static const u16 sKMapHoenn_TerrainMap[] = INCBIN_U16("graphics/kuronia/region_map/hoenn/terrain.bin");
static const u16 sKMapHoenn_TerrainPal[] = INCGFX_U16("graphics/kuronia/region_map/hoenn/terrain.pal", ".gbapal");
static const u32 sKMapHoenn_RoadsGfx[] = INCGFX_U32("graphics/kuronia/region_map/hoenn/roads.png", ".4bpp.smol", "-num_tiles 48 -Wnum_tiles");
static const u16 sKMapHoenn_RoadsMap[] = INCBIN_U16("graphics/kuronia/region_map/hoenn/roads.bin");
static const u16 sKMapHoenn_RoadsPal[] = INCGFX_U16("graphics/kuronia/region_map/hoenn/roads.pal", ".gbapal");
static const u32 sKMapHoenn_DexGfx[] = INCGFX_U32("graphics/kuronia/region_map/hoenn/dex.png", ".8bpp.smol", "-num_tiles 333 -Wnum_tiles");
static const u16 sKMapHoenn_DexMap[] = INCBIN_U16("graphics/kuronia/region_map/hoenn/dex.bin");
static const u16 sKMapHoenn_DexPal[] = INCGFX_U16("graphics/kuronia/region_map/hoenn/dex.pal", ".gbapal");
// column and row on the grid, shape, the place, the flag set once it is visited
static const struct KuroniaMapTown sKMapHoenn_Towns[] =
{
    {3, 0, KMAP_TOWN_1X1, MAPSEC_FALLARBOR_TOWN, FLAG_VISITED_FALLARBOR_TOWN},
    {12, 0, KMAP_TOWN_1X1, MAPSEC_FORTREE_CITY, FLAG_VISITED_FORTREE_CITY},
    {5, 3, KMAP_TOWN_1X1, MAPSEC_LAVARIDGE_TOWN, FLAG_VISITED_LAVARIDGE_TOWN},
    {18, 3, KMAP_TOWN_2X1, MAPSEC_LILYCOVE_CITY, FLAG_VISITED_LILYCOVE_CITY},
    {0, 5, KMAP_TOWN_1X2, MAPSEC_RUSTBORO_CITY, FLAG_VISITED_RUSTBORO_CITY},
    {24, 5, KMAP_TOWN_2X1, MAPSEC_MOSSDEEP_CITY, FLAG_VISITED_MOSSDEEP_CITY},
    {4, 6, KMAP_TOWN_1X1, MAPSEC_VERDANTURF_TOWN, FLAG_VISITED_VERDANTURF_TOWN},
    {8, 6, KMAP_TOWN_2X1, MAPSEC_MAUVILLE_CITY, FLAG_VISITED_MAUVILLE_CITY},
    {21, 7, KMAP_TOWN_1X1, MAPSEC_SOOTOPOLIS_CITY, FLAG_VISITED_SOOTOPOLIS_CITY},
    {27, 8, KMAP_TOWN_1X2, MAPSEC_EVER_GRANDE_CITY, FLAG_VISITED_EVER_GRANDE_CITY},
    {1, 9, KMAP_TOWN_1X1, MAPSEC_PETALBURG_CITY, FLAG_VISITED_PETALBURG_CITY},
    {4, 9, KMAP_TOWN_1X1, MAPSEC_OLDALE_TOWN, FLAG_VISITED_OLDALE_TOWN},
    {8, 10, KMAP_TOWN_1X2, MAPSEC_SLATEPORT_CITY, FLAG_VISITED_SLATEPORT_CITY},
    {17, 10, KMAP_TOWN_1X1, MAPSEC_PACIFIDLOG_TOWN, FLAG_VISITED_PACIFIDLOG_TOWN},
    {4, 11, KMAP_TOWN_1X1, MAPSEC_LITTLEROOT_TOWN, FLAG_VISITED_LITTLEROOT_TOWN},
    {2, 14, KMAP_TOWN_1X1, MAPSEC_DEWFORD_TOWN, FLAG_VISITED_DEWFORD_TOWN},
};
