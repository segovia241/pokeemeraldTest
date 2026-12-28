#include "global.h"
#include "battle.h"
#include "battle_environment.h"
#include "bg.h"
#include "decompress.h"
#include "kuronia_battle_bg.h"
#include "overworld.h"
#include "palette.h"
#include "rtc.h"
#include "constants/battle.h"
#include "constants/map_types.h"
#include "constants/maps.h"
#include "constants/region_map_sections.h"
#include "constants/rgb.h"
#include "data/kuronia_battle_bg.h"

// The battle backgrounds of Diamond and Pearl, with their three hours. The environment is still the game's, for Nature Power and the like:
// here it only chooses a picture. The rooms of Team Magma and Aqua, the League, the legendary ones and the sea floor keep Emerald's.

#define ENTRY_PALETTE  6    // the grass, sand or waves that cross the screen when a battle starts are Emerald's, with their own colours

static u32 GetScene(u32 environment)
{
    u32 mapSec = gMapHeader.regionMapSectionId;
    bool32 isDesert = (mapSec == MAPSEC_ROUTE_111 || mapSec == MAPSEC_ROUTE_113);
    bool32 isWoods = (gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_PETALBURG_WOODS) && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_PETALBURG_WOODS));

    switch (environment)
    {
    case BATTLE_ENVIRONMENT_GRASS:
        return isWoods ? KBG_WOODS : KBG_GRASS;
    case BATTLE_ENVIRONMENT_LONG_GRASS:
        return KBG_WOODS;
    case BATTLE_ENVIRONMENT_SAND:
        return isDesert ? KBG_DESERT : KBG_BEACH;
    case BATTLE_ENVIRONMENT_WATER:
        return KBG_SEA;
    case BATTLE_ENVIRONMENT_POND:
        return gMapHeader.mapType == MAP_TYPE_UNDERGROUND ? KBG_CAVE_WATER : KBG_POND;
    case BATTLE_ENVIRONMENT_MOUNTAIN:
        return KBG_MOUNTAIN;
    case BATTLE_ENVIRONMENT_CAVE:
        return KBG_CAVE;
    case BATTLE_ENVIRONMENT_BUILDING:
    case BATTLE_ENVIRONMENT_FRONTIER:
        return KBG_INDOOR;
    case BATTLE_ENVIRONMENT_GYM:
        return KBG_GYM;
    case BATTLE_ENVIRONMENT_LEADER:
        return KBG_LEADER;
    case BATTLE_ENVIRONMENT_SNOW:
    case BATTLE_ENVIRONMENT_ICE:
        return KBG_SNOW;
    case BATTLE_ENVIRONMENT_PLAIN:
        if (isWoods)
            return KBG_WOODS;
        if (gMapHeader.mapType == MAP_TYPE_TOWN || gMapHeader.mapType == MAP_TYPE_CITY)
            return KBG_CITY;
        return KBG_PATH;
    }
    return KBG_COUNT;
}

static u32 GetHour(void)
{
    switch (GetTimeOfDay())
    {
    case TIME_EVENING:
        return 1;
    case TIME_NIGHT:
        return 2;
    default:
        return 0;
    }
}

// Loads some of the parts of the background (KBG_PART_). FALSE when the environment keeps its old one.
bool32 KuroniaBattleBg_Load(u32 environment, u32 parts)
{
    u32 scene = GetScene(environment);
    const struct KuroniaBattleBg *bg;

    if (scene == KBG_COUNT)
        return FALSE;

    bg = &sBattleBgs[scene][GetHour()];
    if (parts & KBG_PART_TILES)
        DecompressDataWithHeaderVram(bg->tiles, (void *)BG_CHAR_ADDR(2));
    if (parts & KBG_PART_MAP)
        DecompressDataWithHeaderVram(bg->map, (void *)BG_SCREEN_ADDR(26));
    if (parts & KBG_PART_PALETTE)
        LoadPalette(bg->palette, BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);
    return TRUE;
}

// Moves what crosses the screen at the start to a palette of its own, darker as the day goes.
void KuroniaBattleBg_FixEntry(u32 environment)
{
    static const u16 sTint[3][3] = {{16, 16, 16}, {16, 12, 9}, {8, 9, 13}};
    vu16 *map = (vu16 *)BG_SCREEN_ADDR(28);
    const u16 *src = (const u16 *)gBattleEnvironmentInfo[environment].palette + 2 * 16;
    const u16 *tint = sTint[GetHour()];
    u16 palette[16];

    if (GetScene(environment) == KBG_COUNT)
        return;

    for (u32 i = 0; i < BG_SCREEN_SIZE / 2; i++)
    {
        if ((map[i] >> 12) == 4)
            map[i] = (map[i] & 0xFFF) | (ENTRY_PALETTE << 12);
    }
    if (GetScene(environment) == KBG_INDOOR || GetScene(environment) == KBG_CAVE || GetScene(environment) == KBG_CAVE_WATER)
        tint = sTint[0];
    for (u32 i = 0; i < 16; i++)
        palette[i] = RGB(GET_R(src[i]) * tint[0] / 16, GET_G(src[i]) * tint[1] / 16, GET_B(src[i]) * tint[2] / 16);
    LoadPalette(palette, BG_PLTT_ID(ENTRY_PALETTE), PLTT_SIZE_4BPP);
}
