#include "global.h"
#include "kuronia_dex.h"
#include "kuronia_gfx.h"
#include "trainer_pokemon_sprites.h"
#include "battle_main.h"
#include "battle_setup.h"
#include "bg.h"
#include "data.h"
#include "daycare.h"
#include "decompress.h"
#include "dexnav.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "event_scripts.h"
#include "field_effect.h"
#include "field_effect_helpers.h"
#include "field_message_box.h"
#include "field_player_avatar.h"
#include "field_screen_effect.h"
#include "fieldmap.h"
#include "gpu_regs.h"
#include "graphics.h"
#include "item.h"
#include "international_string_util.h"
#include "m4a.h"
#include "map_name_popup.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "metatile_behavior.h"
#include "move.h"
#include "overworld.h"
#include "palette.h"
#include "party_menu.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "pokemon_summary_screen.h"
#include "random.h"
#include "region_map.h"
#include "rtc.h"
#include "scanline_effect.h"
#include "script.h"
#include "script_pokemon_util.h"
#include "sound.h"
#include "sprite.h"
#include "start_menu.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "text_window.h"
#include "wild_encounter.h"
#include "window.h"
#include "constants/species.h"
#include "constants/maps.h"
#include "constants/field_effects.h"
#include "constants/items.h"
#include "constants/songs.h"
#include "constants/abilities.h"
#include "constants/rgb.h"
#include "constants/region_map_sections.h"
#include "gba/m4a_internal.h"

#if DEXNAV_ENABLED
STATIC_ASSERT(DN_FLAG_SEARCHING != 0, DNFlagSearching_Must_Not_Be_Zero);
STATIC_ASSERT(DN_FLAG_DETECTOR_MODE != 0, DNFlagDetectorMode_Must_Not_Be_Zero);
STATIC_ASSERT(DN_VAR_SPECIES != 0, DNVarSpecies_Must_Not_Be_Zero);
STATIC_ASSERT(DN_VAR_STEP_COUNTER != 0, DNVarStepCounter_Must_Not_Be_Zero);
#endif

// Defines
struct DexNavSearch
{
    enum Species species;
    enum Move moves[MAX_MON_MOVES];
    enum Item heldItem;
    u8 abilityNum;
    u8 potential;
    u8 searchLevel;
    u8 monLevel;
    u8 proximity;
    u8 environment;
    s16 tileX;
    s16 tileY;
    u8 fldEffSpriteId;
    u8 fldEffId;
    u8 movementCount;
    u8 windowId;
    u8 iconSpriteId;
    u8 starSpriteIds[3];
    u8 exclamationSpriteId;
    u32 startingTime;
    u8 hiddenSearch:1;
    u8 isHiddenMon:1;
    u8 unk:6;
    u16 palBuffer[16];
};

struct DexNavGUI
{
    MainCallback savedCallback;
    u8 state;
    enum Species landSpecies[NUM_LAND_MONS_ENCOUNTER_SLOTS];
    enum Species waterSpecies[NUM_WATER_MONS_ENCOUNTER_SLOTS];
    enum Species hiddenSpecies[NUM_HIDDEN_MONS_ENCOUNTER_SLOTS];
    u8 environment;             // of the tab shown
    u8 sections[3];             // the tabs: the kinds of encounter that have species here
    u8 sectionCount;
    u8 section;
    bool8 entered;              // inside the tab, on its species
    u8 cursor[3];               // by kind of encounter: the species chosen, and the first one shown
    u8 first[3];
    u8 iconIds[5];
    u8 silhouettePal;
    u16 picId;
    enum Species picSpecies;
};

// RAM

EWRAM_DATA static struct DexNavSearch *sDexNavSearchDataPtr = NULL;
EWRAM_DATA static struct DexNavGUI *sDexNavUiDataPtr = NULL;
EWRAM_DATA static u8 *sBg1TilemapBuffer = NULL;
EWRAM_DATA enum Species gDexNavSpecies = SPECIES_NONE;

//// Function Declarations
//GUI
static void Task_DexNavWaitFadeIn(u8 taskId);
static void Task_DexNavMain(u8 taskId);
// SEARCH
static bool8 TryStartHiddenMonFieldEffect(enum EncounterType environment, u8 xSize, u8 ySize, bool8 smallScan);
static void DexNavGenerateMoveset(enum Species species, u8 searchLevel, u8 encounterLevel, u16 *moveDst);
static enum Item DexNavGenerateHeldItem(enum Species species, u8 searchLevel);
static u8 DexNavGetAbilityNum(enum Species species, u8 searchLevel);
static u8 DexNavGeneratePotential(u8 searchLevel);
static u8 DexNavTryGenerateMonLevel(enum Species species, enum EncounterType environment);
static u8 GetEncounterLevelFromMapData(enum Species species, enum EncounterType environment);
static void CreateDexNavWildMon(enum Species species, u8 potential, u8 level, u8 abilityNum, enum Item item, enum Move *moves);
static u8 GetPlayerDistance(s16 x, s16 y);
static u8 DexNavPickTile(enum EncounterType environment, u8 xSize, u8 ySize, bool8 smallScan);
static void DexNavProximityUpdate(void);
static void DexNavDrawIcons(void);
static void DexNavUpdateSearchWindow(u8 proximity, u8 searchLevel);
// HIDDEN MONS
static void DexNavDrawHiddenIcons(void);
static void DrawHiddenSearchWindow(u8 width);
static void RevealHiddenMon(void);

//// Const Data
// gui image data
#include "data/kuronia_dexnav.h"

static const u8 sKDexNavBg_Gfx[] = INCGFX_U8("graphics/kuronia/dexnav/bg.png", ".4bpp");
static const u16 sKDexNavBg_Map[] = INCBIN_U16("graphics/kuronia/dexnav/bg.bin");
static const u16 sKDexNavBg_Pal[] = INCGFX_U16("graphics/kuronia/dexnav/bg.pal", ".gbapal");
static const u8 sKDexNavBall_Gfx[] = INCGFX_U8("graphics/kuronia/dex_list/ball.png", ".4bpp");

// Every text is global: translations/es.txt has its Spanish by its label.
const u8 gKDexNavText_Grass[] = _("Grass");
const u8 gKDexNavText_Cave[] = _("Cave");
const u8 gKDexNavText_Water[] = _("Water");
const u8 gKDexNavText_Hidden[] = _("Hidden");
const u8 gKDexNavText_Seen[] = _("Seen: ");
const u8 gKDexNavText_Caught[] = _("Caught: ");
const u8 gKDexNavText_OnMapR[] = _("On the map, R looks for");
const u8 gKDexNavText_NoneYet[] = _("none yet");
const u8 gKDexNavText_Enter[] = _("Enter");
const u8 gKDexNavText_Search[] = _("Search");
const u8 gKDexNavText_Register[] = _("Register");
const u8 gKDexNavText_SearchLevel[] = _("Search");
const u8 gKDexNavText_Lv[] = _("Lv.");
const u8 gKDexNavText_Chain[] = _("Chain");
const u8 gKDexNavText_HiddenAbility[] = _("Hidden ability");
const u8 gKDexNavText_CatchToSee[] = _("Catch it to see it");
const u8 gKDexNavText_NoAbility[] = _("None");
const u8 gKDexNavText_EggMove[] = _("Egg move");
const u8 gKDexNavText_PerfectIVs[] = _("Perfect IVs");
const u8 gKDexNavText_NotSeen1[] = _("Not seen yet:");
const u8 gKDexNavText_NotSeen2[] = _("find it first.");
const u8 gKDexNavText_Empty[] = _("No wild Pokémon here.");
const u8 gKDexNavText_Searching[] = _("Searching…");
const u8 gKDexNavText_Close[] = _("Close! Hold A to go slowly.");
extern const u8 gKPauseText_DexNav[];

// searching image data
static const u32 sPotentialStarGfx[] = INCGFX_U32("graphics/dexnav/star.png", ".4bpp.smol");
static const u32 sHiddenSearchIconGfx[] = INCGFX_U32("graphics/dexnav/hidden_search.png", ".4bpp.smol");
static const u32 sHiddenMonIconGfx[] = INCGFX_U32("graphics/dexnav/hidden.png", ".4bpp.smol");

// strings
static const u8 sText_ThreeQmarks[] = _("???");

static const struct OamData sHeldItemOam =
{
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .shape = SPRITE_SHAPE(8x8),
    .size = SPRITE_SIZE(8x8),
    .priority = 0,
    .paletteNum = 13,
};

static const struct OamData sSearchIconOam =
{
    .y = 0,
    .affineMode = 0,
    .objMode = 0,
    .mosaic = 0,
    .bpp = 0,
    .shape = 0,
    .x = 0,
    .matrixNum = 0,
    .size = SPRITE_SIZE(32x32),
    .tileNum = 0,
    .priority = 0, // above BG layers
    .paletteNum = 13,
    .affineParam = 0
};

// search window sprite templates
static const struct SpriteTemplate sPotentialStarTemplate =
{
    .tileTag = LIT_STAR_TILE_TAG,
    .paletteTag = 0xFFFF,   //held item pal
    .oam = &sHeldItemOam,
};

static const struct SpriteTemplate sSearchIconSpriteTemplate =
{
    .tileTag = HIDDEN_SEARCH_TAG,
    .paletteTag = 0xFFFF,   //held item pal
    .oam = &sSearchIconOam,
    .anims =  gDummySpriteAnimTable,
};

static const struct SpriteTemplate sHiddenMonIconTemplate =
{
    .tileTag = HIDDEN_MON_ICON_TAG,
    .paletteTag = 0xFFFF,   //held item pal
    .oam = &sHeldItemOam,
    .anims =  gDummySpriteAnimTable,
};

// search sprite sheets
static const struct CompressedSpriteSheet sPotentialStarSpriteSheet = {sPotentialStarGfx, (8 * 8) / 2, LIT_STAR_TILE_TAG};
static const struct CompressedSpriteSheet sHiddenMonIconSpriteSheet = {sHiddenMonIconGfx, (8 * 8) / 2, HIDDEN_MON_ICON_TAG};

//// functions
///////////////////////
//// DEXNAV SEARCH ////
///////////////////////
// The search on the map: the expansion's window of three rows of tiles, at the foot of the screen or at its top when the Pokémon hides
// below, with Tessera Kuronia's plate (kuronia_dexnav_hud.tscn): dark, leaning, a blue line under it and the hint's plate below; the icon
// stands in a hexagon at its left and the chain in a blue one at its right. Colors: sKDexNavHudPal, in the map's free palette.
#define HUD_PAL             13
#define HUD_X               8       // the window's left on the screen
#define HUD_NAME_X          44      // inside the window
#define HUD_LEVEL_X         98
#define HUD_STARS_X         126     // the move's name above, the stars under it
#define HUD_ABILITY_X       154
#define HUD_ARROW_X         192
#define HUD_CHAIN_X         204
enum { H_NONE, H_WHITE, H_SOFT, H_YELLOW, H_UNSEEN, H_SHADOW, H_PLATE, H_HINT, H_HEX, H_RED, H_DARK, H_BLUE = 13 };

static s16 GetSearchWindowY(void)
{
    return (GetWindowAttribute(sDexNavSearchDataPtr->windowId, WINDOW_TILEMAP_TOP) * 8);
}

#define SPECIES_ICON_X (HUD_X + 20)
static void DrawDexNavSearchMonIcon(enum Species species, u8 *dst, bool8 owned)
{
    u8 spriteId;

    LoadMonIconPalette(species);
    spriteId = CreateMonIcon(species, SpriteCB_MonIcon, SPECIES_ICON_X, GetSearchWindowY() - 1, 0, 0xFFFFFFFF);
    gSprites[spriteId].oam.priority = 0;
    *dst = spriteId;
}

// The plate without its letters. `owned`: the ball under the icon.
static void DrawSearchPlate(bool32 owned)
{
    u8 windowId = sDexNavSearchDataPtr->windowId;
    s32 right = GetWindowAttribute(windowId, WINDOW_WIDTH) * 8 - 1, r;

    FillWindowPixelBuffer(windowId, PIXEL_FILL(H_NONE));
    for (r = 0; r < 12; r++)
    {
        s32 xl = 6 - (6 * r + 5) / 11, xr = right - (5 * r + 5) / 11;

        KuroniaFillRect(windowId, H_PLATE, xl, r, xr - xl + 1, 1);
    }
    KuroniaFillRect(windowId, H_BLUE, 0, 12, right - 4, 1);
    for (r = 13; r < 24; r++)
        KuroniaFillRect(windowId, H_HINT, 0, r, right - 5 - (5 * (r - 13) + 5) / 10, 1);
    for (r = 0; r < 14; r++)
    {
        s32 in = (abs(r - 6) * 6 + 3) / 7;

        KuroniaFillRect(windowId, H_HEX, 2 + in, r, 37 - 2 * in, 1);
    }
    if (owned)
        BlitBitmapRectToWindow(windowId, sKDexNavBall_Gfx, 0, 0, 64, 16, 30, 14, 9, 9);
}

static void AddSearchWindow(u8 width)
{
    struct WindowTemplate template;
    u16 y = 16;

    if (sDexNavSearchDataPtr->tileY > (gSaveBlock1Ptr->pos.y + 7))
        y = 1;  //draw at top if chosen tile is below

    LoadPalette(sKDexNavHudPal, BG_PLTT_ID(HUD_PAL), PLTT_SIZE_4BPP);
    SetWindowTemplateFields(&template, 0, HUD_X / 8, y, width, 3, HUD_PAL, 8);

    sDexNavSearchDataPtr->windowId = AddWindow(&template);
    FillWindowPixelBuffer(sDexNavSearchDataPtr->windowId, PIXEL_FILL(H_NONE));
    PutWindowTilemap(sDexNavSearchDataPtr->windowId);
    CopyWindowToVram(sDexNavSearchDataPtr->windowId, COPYWIN_FULL);
}

// An arrowhead of nine by five (or five by nine) that points from the player to the hidden Pokémon; none when it is next to it.
static void DrawDirectionArrow(void)
{
    s32 tileX = sDexNavSearchDataPtr->tileX;
    s32 tileY = sDexNavSearchDataPtr->tileY;
    s32 playerX = gSaveBlock1Ptr->pos.x + MAP_OFFSET;
    s32 playerY = gSaveBlock1Ptr->pos.y + MAP_OFFSET;
    s32 deltaX = abs(tileX - playerX);
    s32 deltaY = abs(tileY - playerY);
    u8 windowId = sDexNavSearchDataPtr->windowId;
    s32 i;

    if (deltaX <= 1 && deltaY <= 1)
        return;
    for (i = 0; i < 5; i++)
    {
        if (deltaX > deltaY)
        {
            // player to the right of it: left
            s32 col = (playerX > tileX) ? HUD_ARROW_X + 2 + i : HUD_ARROW_X + 6 - i;

            KuroniaFillRect(windowId, H_WHITE, col, 5 - i, 1, 1 + 2 * i);
        }
        else
        {
            // player below it: up
            s32 row = (playerY > tileY) ? 3 + i : 7 - i;

            KuroniaFillRect(windowId, H_WHITE, HUD_ARROW_X + 4 - i, row, 1 + 2 * i, 1);
        }
    }
}

static void AddSearchWindowText(enum Species species, u8 proximity, u8 searchLevel, bool8 hidden)
{
    static const u8 white[3] = {H_NONE, H_WHITE, H_SHADOW}, soft[3] = {H_NONE, H_SOFT, H_SHADOW}, yellow[3] = {H_NONE, H_YELLOW, H_SHADOW}, dark[3] = {H_NONE, H_DARK, H_NONE};
    u8 windowId = sDexNavSearchDataPtr->windowId;
    bool32 near = (proximity <= SNEAKING_PROXIMITY), details = FALSE;
    const u8 *text;
    s32 r;

    DrawSearchPlate(!hidden && GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT));

    //species name - always present
    if (hidden)
    {
        AddTextPrinterParameterized3(windowId, FONT_SMALL, HUD_NAME_X, 0, white, TEXT_SKIP_DRAW, sText_ThreeQmarks);
        CopyWindowToVram(windowId, COPYWIN_GFX);
        return;
    }
    text = GetSpeciesName(species);
    AddTextPrinterParameterized3(windowId, GetFontIdToFit(text, FONT_SMALL, 0, HUD_LEVEL_X - HUD_NAME_X - 2), HUD_NAME_X, 0, white, TEXT_SKIP_DRAW, text);

    //level - always present
    ConvertIntToDecimalStringN(StringCopy(gStringVar4, gKDexNavText_Lv), sDexNavSearchDataPtr->monLevel, STR_CONV_MODE_LEFT_ALIGN, 3);
    AddTextPrinterParameterized3(windowId, FONT_SMALL, HUD_LEVEL_X, 0, yellow, TEXT_SKIP_DRAW, gStringVar4);

    if (near)
    {
        PlaySE(SE_POKENAV_ON);
        // move
        if (searchLevel > 1 && sDexNavSearchDataPtr->moves[0])
        {
            text = GetMoveName(sDexNavSearchDataPtr->moves[0]);
            AddTextPrinterParameterized3(windowId, GetFontIdToFit(text, FONT_SMALL, 0, HUD_ARROW_X - HUD_STARS_X - 2), HUD_STARS_X, 0, white, TEXT_SKIP_DRAW, text);
        }

        if (searchLevel > 2)
        {
            // ability name
            details = TRUE;
            text = GetAbilityName(GetAbilityBySpecies(species, sDexNavSearchDataPtr->abilityNum));
            AddTextPrinterParameterized3(windowId, GetFontIdToFit(text, FONT_SMALL, 0, 60), HUD_ABILITY_X, 12, soft, TEXT_SKIP_DRAW, text);

            // item name
            if (sDexNavSearchDataPtr->heldItem)
            {
                CopyItemName(sDexNavSearchDataPtr->heldItem, gStringVar1);
                AddTextPrinterParameterized3(windowId, GetFontIdToFit(gStringVar1, FONT_SMALL, 0, HUD_STARS_X - HUD_NAME_X - 2), HUD_NAME_X, 12, soft, TEXT_SKIP_DRAW, gStringVar1);
            }
        }
    }

    // Tessera's hint, where the expansion has nothing to tell
    if (!details)
    {
        text = near ? gKDexNavText_Close : gKDexNavText_Searching;
        AddTextPrinterParameterized3(windowId, GetFontIdToFit(text, FONT_SMALL, 0, 166), HUD_NAME_X, 12, white, TEXT_SKIP_DRAW, text);
    }

    //chain level - always present, in its hexagon
    for (r = 1; r <= 10; r++)
    {
        s32 in = abs(2 * r - 11) / 2;

        KuroniaFillRect(windowId, H_BLUE, HUD_CHAIN_X + in, r, 21 - 2 * in, 1);
    }
    ConvertIntToDecimalStringN(gStringVar1, gSaveBlock3Ptr->dexNavChain, STR_CONV_MODE_LEFT_ALIGN, 3);
    AddTextPrinterParameterized3(windowId, FONT_SMALL, HUD_CHAIN_X + 11 - GetStringWidth(FONT_SMALL, gStringVar1, 0) / 2, 0, dark, TEXT_SKIP_DRAW, gStringVar1);

    DrawDirectionArrow();
    CopyWindowToVram(windowId, COPYWIN_GFX);
}

#define SEARCH_WINDOW_WIDTH     28

static void DrawSearchWindow(enum Species species, u8 potential, bool8 hidden)
{
    u8 searchLevel = sDexNavSearchDataPtr->searchLevel;

    AddSearchWindow(SEARCH_WINDOW_WIDTH);
    AddSearchWindowText(species, sDexNavSearchDataPtr->proximity, searchLevel, hidden);
}

#undef SEARCH_WINDOW_WIDTH

static void RemoveSearchWindow(void)
{
    FillWindowPixelBuffer(sDexNavSearchDataPtr->windowId, PIXEL_FILL(H_NONE));
    ClearWindowTilemap(sDexNavSearchDataPtr->windowId);
    CopyWindowToVram(sDexNavSearchDataPtr->windowId, COPYWIN_FULL);
    RemoveWindow(sDexNavSearchDataPtr->windowId);
}

static void RemoveDexNavWindowAndGfx(void)
{
    // try remove sprites
    if (sDexNavSearchDataPtr->iconSpriteId != MAX_SPRITES)
        DestroySprite(&gSprites[sDexNavSearchDataPtr->iconSpriteId]);
    if (sDexNavSearchDataPtr->exclamationSpriteId != MAX_SPRITES)
        DestroySprite(&gSprites[sDexNavSearchDataPtr->exclamationSpriteId]);

    for (u32 i = 0; i < NELEMS(sDexNavSearchDataPtr->starSpriteIds); i++)
    {
        if (sDexNavSearchDataPtr->starSpriteIds[i] != MAX_SPRITES)
            DestroySprite(&gSprites[sDexNavSearchDataPtr->starSpriteIds[i]]);
    }

    FreeSpriteTilesByTag(HIDDEN_SEARCH_TAG);
    FreeSpriteTilesByTag(HIDDEN_MON_ICON_TAG);
    FreeSpriteTilesByTag(LIT_STAR_TILE_TAG);
    SafeFreeMonIconPalette(sDexNavSearchDataPtr->species);

    RemoveSearchWindow();
}


//////////////////////
////DEXNAV SEARCH/////
//////////////////////
static u8 GetPlayerDistance(s16 x, s16 y)
{
    u16 deltaX = abs(x - (gSaveBlock1Ptr->pos.x + 7));
    u16 deltaY = abs(y - (gSaveBlock1Ptr->pos.y + 7));
    return deltaX + deltaY;
}

static void DexNavProximityUpdate(void)
{
    sDexNavSearchDataPtr->proximity = GetPlayerDistance(sDexNavSearchDataPtr->tileX, sDexNavSearchDataPtr->tileY);
}

//Pick a specific tile based on environment
static bool8 DexNavPickTile(enum EncounterType environment, u8 areaX, u8 areaY, bool8 smallScan)
{
    // area of map to cover starting from camera position {-7, -7}
    s16 topX = gSaveBlock1Ptr->pos.x - SCANSTART_X + (smallScan * 5);
    s16 topY = gSaveBlock1Ptr->pos.y - SCANSTART_Y + (smallScan * 5);
    s16 botX = topX + areaX;
    s16 botY = topY + areaY;
    u8 i;
    bool8 nextIter;
    u8 scale = 0;
    u8 weight = 0;
    enum MapType currMapType = GetCurrentMapType();
    u8 tileBehaviour;
    u8 tileBuffer = 2;
    u8 *xPos = AllocZeroed((botX - topX) * (botY - topY) * sizeof(u8));
    u8 *yPos = AllocZeroed((botX - topX) * (botY - topY) * sizeof(u8));
    u32 iter = 0;
    bool32 ret = FALSE;

    // loop through every tile in area and evaluate
    while (topY < botY)
    {
        while (topX < botX)
        {
            tileBehaviour = MapGridGetMetatileBehaviorAt(topX, topY);
            //Check for objects
            nextIter = FALSE;
            if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_BIKE))
                tileBuffer = SNEAKING_PROXIMITY + 3;
            else if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_DASH))
                tileBuffer = SNEAKING_PROXIMITY + 1;

            if (GetPlayerDistance(topX, topY) <= tileBuffer)
            {
                // tile too close to player
                topX++;
                continue;
            }

            for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
            {
                if (gObjectEvents[i].currentCoords.x == topX && gObjectEvents[i].currentCoords.y == topY)
                {
                    // cannot be on a tile where an object exists
                    nextIter = TRUE;
                    break;
                }
            }

            if (nextIter)
            {
                topX++;
                continue;
            }

            weight = 0; // initiliaze weight
            switch (environment)
            {
            case ENCOUNTER_TYPE_LAND:
                if (MetatileBehavior_IsLandWildEncounter(tileBehaviour))
                {
                    if (currMapType == MAP_TYPE_UNDERGROUND)
                    {
                        // inside (cave)
                        if (IsElevationMismatchAt(gObjectEvents[gPlayerAvatar.spriteId].currentElevation, topX, topY))
                            break; //occurs at same z coord

                        scale = 440 - (smallScan * 200) - (GetPlayerDistance(topX, topY) / 2)  - (2 * (topX + topY));
                        weight = ((Random() % scale) < 1) && !MapGridGetCollisionAt(topX, topY);
                    }
                    else
                    {
                        // outdoors: grass
                        scale = 100 - (GetPlayerDistance(topX, topY) * 2);
                        weight = (Random() % scale <= 5) && !MapGridGetCollisionAt(topX, topY);
                    }
                }
                break;
            case ENCOUNTER_TYPE_WATER:
                if (MetatileBehavior_IsSurfableWaterOrUnderwater(tileBehaviour))
                {
                    u8 scale = 320 - (smallScan * 200) - (GetPlayerDistance(topX, topY) / 2);
                    if (IsElevationMismatchAt(gObjectEvents[gPlayerAvatar.spriteId].currentElevation, topX, topY))
                        break;

                    weight = (Random() % scale <= 1) && !MapGridGetCollisionAt(topX, topY);
                }
                break;
            default:
                break;
            }

            if (weight > 0)
            {
                xPos[iter] = topX;
                yPos[iter] = topY;
                iter++;
            }

            topX++;
        }

        topY++;
        topX = gSaveBlock1Ptr->pos.x - SCANSTART_X + (smallScan * 5);
    }

    if (iter > 0)
    {
        i = Random() % iter;
        sDexNavSearchDataPtr->tileX = xPos[i];
        sDexNavSearchDataPtr->tileY = yPos[i];
        ret = TRUE;
    }

    Free(xPos);
    Free(yPos);

    return ret;
}


static bool8 TryStartHiddenMonFieldEffect(enum EncounterType environment, u8 xSize, u8 ySize, bool8 smallScan)
{
    enum MapType currMapType = GetCurrentMapType();
    u8 fldEffId = 0;

    if (DexNavPickTile(environment, xSize, ySize, smallScan))
    {
        u8 metatileBehaviour = MapGridGetMetatileBehaviorAt(sDexNavSearchDataPtr->tileX, sDexNavSearchDataPtr->tileY);

        switch (environment)
        {
        case ENCOUNTER_TYPE_LAND:
            if (currMapType == MAP_TYPE_UNDERGROUND)
            {
                fldEffId = FLDEFF_CAVE_DUST;
            }
            else if (IsMapTypeIndoors(currMapType))
            {
                if (MetatileBehavior_IsTallGrass(metatileBehaviour)) //Grass in cave
                    fldEffId = FLDEFF_SHAKING_GRASS;
                else if (MetatileBehavior_IsLongGrass(metatileBehaviour)) //Really tall grass
                    fldEffId = FLDEFF_SHAKING_LONG_GRASS;
                else if (MetatileBehavior_IsSandOrDeepSand(metatileBehaviour))
                    fldEffId = FLDEFF_SAND_HOLE;
                else
                    fldEffId = FLDEFF_CAVE_DUST;
            }
            else //outdoor, underwater
            {
                if (MetatileBehavior_IsTallGrass(metatileBehaviour)) //Regular grass
                    fldEffId = FLDEFF_SHAKING_GRASS;
                else if (MetatileBehavior_IsLongGrass(metatileBehaviour)) //Really tall grass
                    fldEffId = FLDEFF_SHAKING_LONG_GRASS;
                else if (MetatileBehavior_IsSandOrDeepSand(metatileBehaviour)) //Desert Sand
                    fldEffId = FLDEFF_SAND_HOLE;
                else if (MetatileBehavior_IsMountain(metatileBehaviour)) //Rough Terrain
                    fldEffId = FLDEFF_CAVE_DUST;
                else
                    fldEffId = FLDEFF_BERRY_TREE_GROWTH_SPARKLE; //default
            }
            break;
        case ENCOUNTER_TYPE_WATER:
            fldEffId = FLDEFF_WATER_SURFACING;
            break;
        default:
            return FALSE;
        }

        if (fldEffId != 0)
        {
            gFieldEffectArguments[0] = sDexNavSearchDataPtr->tileX;
            gFieldEffectArguments[1] = sDexNavSearchDataPtr->tileY;
            gFieldEffectArguments[2] = 0xFF; // subpriority
            gFieldEffectArguments[3] = 2;   //priority
            sDexNavSearchDataPtr->fldEffSpriteId = FieldEffectStart(fldEffId);
            if (sDexNavSearchDataPtr->fldEffSpriteId == MAX_SPRITES)
                return FALSE;

            sDexNavSearchDataPtr->fldEffId = fldEffId;
            return TRUE;
        }
    }

    return FALSE;
}

static void LoadSearchIconData(void)
{
    // palettes clash with mon icon, so must load manually
    LoadPalette(gHeldItemPalette, OBJ_PLTT_ID(sHeldItemOam.paletteNum), PLTT_SIZE_4BPP);
    LoadCompressedSpriteSheetUsingHeap(&sPotentialStarSpriteSheet);
    LoadCompressedSpriteSheetUsingHeap(&sHiddenMonIconSpriteSheet);
}

static u8 GetSearchLevel(enum Species species)
{
    u8 searchLevel;
#if USE_DEXNAV_SEARCH_LEVELS == TRUE
    searchLevel = gSaveBlock3Ptr->dexNavSearchLevels[species];
#else
    searchLevel = 0;
#endif
    return searchLevel;
}

static void SetUpDexNavSearch(void)
{
    enum Species species = sDexNavSearchDataPtr->species;
    u8 searchLevel = GetSearchLevel(species);

    // init sprites
    sDexNavSearchDataPtr->iconSpriteId = MAX_SPRITES;
    sDexNavSearchDataPtr->starSpriteIds[0] = MAX_SPRITES;
    sDexNavSearchDataPtr->starSpriteIds[1] = MAX_SPRITES;
    sDexNavSearchDataPtr->starSpriteIds[2] = MAX_SPRITES;
    sDexNavSearchDataPtr->exclamationSpriteId = MAX_SPRITES;
    sDexNavSearchDataPtr->searchLevel = searchLevel;

    DexNavGenerateMoveset(species, searchLevel, sDexNavSearchDataPtr->monLevel, &sDexNavSearchDataPtr->moves[0]);
    sDexNavSearchDataPtr->heldItem = DexNavGenerateHeldItem(species, searchLevel);
    sDexNavSearchDataPtr->abilityNum = DexNavGetAbilityNum(species, searchLevel);
    sDexNavSearchDataPtr->potential = DexNavGeneratePotential(searchLevel);
    DexNavProximityUpdate();

    LoadSearchIconData();
    if (sDexNavSearchDataPtr->hiddenSearch)
    {
        DexNavDrawHiddenIcons();
    }
    else
    {
        DexNavDrawIcons();
        DexNavUpdateSearchWindow(sDexNavSearchDataPtr->proximity, searchLevel);
    }

    gPlayerAvatar.creeping = TRUE;  //initialize as true in case mon appears beside you
    sDexNavSearchDataPtr->proximity = gSprites[gPlayerAvatar.spriteId].x;
    sDexNavSearchDataPtr->startingTime = gMain.vblankCounter1;
    IncrementGameStat(GAME_STAT_DEXNAV_SCANNED);
}

static void DexNavSearchBail(const u8 *script)
{
    TRY_FREE_AND_SET_NULL(sDexNavSearchDataPtr);
    FlagClear(DN_FLAG_SEARCHING);
    FreeMonIconPalettes();
    ScriptContext_SetupScript(script);
}

static bool8 InitDexNavSearch(enum Species species, u32 environment)
{
    sDexNavSearchDataPtr = AllocZeroed(sizeof(struct DexNavSearch));
    if (sDexNavSearchDataPtr == NULL)
    {
        DexNavSearchBail(EventScript_NotFoundNearby);
        return TRUE;
    }
    FlagSet(DN_FLAG_SEARCHING);

    // assign non-objects to struct
    sDexNavSearchDataPtr->species = species;
    sDexNavSearchDataPtr->environment = environment;  //updated in DexNavTryGenerateMonLevel if hidden mon
    sDexNavSearchDataPtr->isHiddenMon = (environment == ENCOUNTER_TYPE_HIDDEN) ? TRUE : FALSE;
    sDexNavSearchDataPtr->monLevel = DexNavTryGenerateMonLevel(species, environment);

    if (GetFlashLevel() > 0)
    {
        DexNavSearchBail(EventScript_TooDark);
        return TRUE;
    }

    if (sDexNavSearchDataPtr->monLevel == MON_LEVEL_NONEXISTENT || !TryStartHiddenMonFieldEffect(sDexNavSearchDataPtr->environment, 12, 12, FALSE))
    {
        DexNavSearchBail(EventScript_NotFoundNearby);
        return TRUE;
    }

    sDexNavSearchDataPtr->hiddenSearch = FALSE;
    SetUpDexNavSearch();
    return FALSE;
}

static void DexNavDrawPotentialStars(u8 potential, u8 *dst)
{
    u8 spriteId;
    u32 i;

    for (i = 0; i < NELEMS(sDexNavSearchDataPtr->starSpriteIds); i++)
    {
        spriteId = MAX_SPRITES;
        if (potential > i)
            spriteId = CreateSpriteUnchecked(&sPotentialStarTemplate, HUD_X + HUD_STARS_X + 4 + (i * 8), GetSearchWindowY() + 18, 0);

        dst[i] = spriteId;
        if (spriteId != MAX_SPRITES)
            gSprites[spriteId].invisible = TRUE;
    }
}

static void DexNavDrawIcons(void)
{
    enum Species species = sDexNavSearchDataPtr->species;

    DrawSearchWindow(species, sDexNavSearchDataPtr->potential, FALSE);
    DrawDexNavSearchMonIcon(species, &sDexNavSearchDataPtr->iconSpriteId, GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT));
    DexNavDrawPotentialStars(sDexNavSearchDataPtr->potential, &sDexNavSearchDataPtr->starSpriteIds[0]);
}

/////////////////////
//// SEARCH TASK ////
/////////////////////
static void RevealHiddenSearch(void)
{
    PlaySE(SE_DEX_SEARCH);
    RemoveSearchWindow();
    DestroySprite(&gSprites[sDexNavSearchDataPtr->iconSpriteId]);
    sDexNavSearchDataPtr->hiddenSearch = FALSE; //now its a regular dexnav search
    RevealHiddenMon();
}

bool32 TryStartDexNavSearch(void)
{
    u16 val = VarGet(DN_VAR_SPECIES);

    if (FlagGet(DN_FLAG_SEARCHING) && sDexNavSearchDataPtr->hiddenSearch)
    {
        RevealHiddenSearch();
        return FALSE;
    }

    if (FlagGet(DN_FLAG_SEARCHING) || (val & DEXNAV_MASK_SPECIES) == SPECIES_NONE)
        return FALSE;

    HideMapNamePopUpWindow();
    ChangeBgY_ScreenOff(0, 0, 0);
    PlaySE(SE_DEX_SEARCH);
    return InitDexNavSearch(val & DEXNAV_MASK_SPECIES, val >> 14);
}

void EndDexNavSearch(void)
{
    if (!FlagGet(DN_FLAG_SEARCHING) || sDexNavSearchDataPtr == NULL)
        return;
    RemoveDexNavWindowAndGfx();
    FieldEffectStop(&gSprites[sDexNavSearchDataPtr->fldEffSpriteId], sDexNavSearchDataPtr->fldEffId);
    FREE_AND_SET_NULL(sDexNavSearchDataPtr);
    FlagClear(DN_FLAG_SEARCHING);
}

static void EndDexNavSearchSetupScript(const u8 *script)
{
    gSaveBlock3Ptr->dexNavChain = 0;   //reset chain
    EndDexNavSearch();
    ScriptContext_SetupScript(script);
}

static u8 GetMovementProximityBySearchLevel(void)
{
    if (sDexNavSearchDataPtr->searchLevel < 20)
        return 2;
    else if (sDexNavSearchDataPtr->searchLevel < 50)
        return 3;
    else
        return 4;
}

static void RevealHiddenMon(void)
{
    enum Species species = sDexNavSearchDataPtr->species;

    // remove exclamation if it exists
    if (sDexNavSearchDataPtr->exclamationSpriteId != MAX_SPRITES)
    {
        DestroySprite(&gSprites[sDexNavSearchDataPtr->exclamationSpriteId]);
        sDexNavSearchDataPtr->exclamationSpriteId = MAX_SPRITES;
    }


    if (!GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_SEEN))
    {
        u8 index;

        //if not seen, hide name and whiteout mon
        DrawSearchWindow(species, sDexNavSearchDataPtr->potential, TRUE);
        DrawDexNavSearchMonIcon(species, &sDexNavSearchDataPtr->iconSpriteId, FALSE);
        // whiteout icon
        index = IndexOfSpritePaletteTag(gSprites[sDexNavSearchDataPtr->iconSpriteId].template->paletteTag);
        CpuCopy16(&gPlttBufferUnfaded[OBJ_PLTT_ID(index)], sDexNavSearchDataPtr->palBuffer, 32);
        TintPalette_CustomTone(sDexNavSearchDataPtr->palBuffer, 16, 510, 510, 510);
        LoadPalette(sDexNavSearchDataPtr->palBuffer, OBJ_PLTT_ID(index), PLTT_SIZE_4BPP);
    }
    else
    {
        DrawSearchWindow(species, sDexNavSearchDataPtr->potential, FALSE);
        DrawDexNavSearchMonIcon(species, &sDexNavSearchDataPtr->iconSpriteId, GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT));
    }

    sDexNavSearchDataPtr->startingTime = gMain.vblankCounter1;
}

bool32 OnStep_DexNavSearch(void)
{
    if (!FlagGet(DN_FLAG_SEARCHING) || sDexNavSearchDataPtr == NULL)
        return FALSE;

    u32 frameCount = gMain.vblankCounter1 - sDexNavSearchDataPtr->startingTime;
    DexNavProximityUpdate();
    if (!sDexNavSearchDataPtr->hiddenSearch)    //update search window info only if revealed mon
        DexNavUpdateSearchWindow(sDexNavSearchDataPtr->proximity, sDexNavSearchDataPtr->searchLevel);

    if (sDexNavSearchDataPtr->proximity > MAX_PROXIMITY)
    { // out of range
        if (sDexNavSearchDataPtr->hiddenSearch)
        {
            EndDexNavSearch();
            return FALSE;
        }
        else
        {
            EndDexNavSearchSetupScript(EventScript_LostSignal);
            return TRUE;
        }
    }

    if (sDexNavSearchDataPtr->proximity <= CREEPING_PROXIMITY && !gPlayerAvatar.creeping && frameCount > 60)
    { //should be creeping but player walks normally
        if (sDexNavSearchDataPtr->hiddenSearch)
        {
            EndDexNavSearch();
            return FALSE;
        }
        else
        {
            EndDexNavSearchSetupScript(EventScript_MovedTooFast);
            return TRUE;
        }
    }

    if (sDexNavSearchDataPtr->proximity <= SNEAKING_PROXIMITY && TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_DASH | PLAYER_AVATAR_FLAG_BIKE))
    { // running/biking too close
        //always do event script, even if player hasn't revealed a hidden mon. It's assumed they would be creeping towards it
        EndDexNavSearchSetupScript(EventScript_MovedTooFast);
        return TRUE;
    }

    if (frameCount > DEXNAV_TIMEOUT * 60)
    { // player took too long
        if (sDexNavSearchDataPtr->hiddenSearch)
        {
            EndDexNavSearch();
            return FALSE;
        }
        else
        {
            EndDexNavSearchSetupScript(EventScript_PokemonGotAway);
            return TRUE;
        }
        return FALSE;
    }

    if (sDexNavSearchDataPtr->proximity < 1)
    {
        gDexNavSpecies = sDexNavSearchDataPtr->species;
        CreateDexNavWildMon(sDexNavSearchDataPtr->species, sDexNavSearchDataPtr->potential, sDexNavSearchDataPtr->monLevel,
                            sDexNavSearchDataPtr->abilityNum, sDexNavSearchDataPtr->heldItem, sDexNavSearchDataPtr->moves);

        ScriptContext_SetupScript(EventScript_StartDexNavBattle);
        FREE_AND_SET_NULL(sDexNavSearchDataPtr);
        FlagClear(DN_FLAG_SEARCHING);
        return TRUE;
    }

    if (sDexNavSearchDataPtr->hiddenSearch && sDexNavSearchDataPtr->proximity < CREEPING_PROXIMITY)
    {
        RevealHiddenSearch();
        return FALSE;
    }

    //Caves and water the Pokémon moves around
    if ((sDexNavSearchDataPtr->environment == ENCOUNTER_TYPE_WATER || GetCurrentMapType() == MAP_TYPE_UNDERGROUND)
        && sDexNavSearchDataPtr->proximity < GetMovementProximityBySearchLevel() && sDexNavSearchDataPtr->movementCount < 2
        && !sDexNavSearchDataPtr->hiddenSearch)
    {
        FieldEffectStop(&gSprites[sDexNavSearchDataPtr->fldEffSpriteId], sDexNavSearchDataPtr->fldEffId);

        if (!TryStartHiddenMonFieldEffect(sDexNavSearchDataPtr->environment, 10, 10, TRUE))
        {
            EndDexNavSearchSetupScript(EventScript_PokemonGotAway);
            return TRUE;
        }

        sDexNavSearchDataPtr->movementCount++;
    }
    return FALSE;
}

static void DexNavUpdateSearchWindow(u8 proximity, u8 searchLevel)
{
    bool8 hideName = FALSE;
    u32 i;

    if (sDexNavSearchDataPtr->hiddenSearch && !GetSetPokedexFlag(SpeciesToNationalPokedexNum(sDexNavSearchDataPtr->species), FLAG_GET_SEEN))
        hideName = TRUE;    //if a detector mode hidden search and player hasn't seen the mon, hide info

    AddSearchWindowText(sDexNavSearchDataPtr->species, proximity, searchLevel, hideName);

    // the stars, only when near and with search level enough
    for (i = 0; i < NELEMS(sDexNavSearchDataPtr->starSpriteIds); i++)
    {
        if (sDexNavSearchDataPtr->starSpriteIds[i] != MAX_SPRITES)
            gSprites[sDexNavSearchDataPtr->starSpriteIds[i]].invisible = !(proximity <= SNEAKING_PROXIMITY && searchLevel > 4);
    }
}

//////////////////////////////
//// DEXNAV MON GENERATOR ////
//////////////////////////////
static void CreateDexNavWildMon(enum Species species, u8 potential, u8 level, u8 abilityNum, enum Item item, enum Move *moves)
{
    struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][0];

    CreateWildMon(species, level);  // shiny rate bonus handled in CreateBoxMon
    SetBoxMonPerfectIVs(&mon->box, min(3, potential)); // Will not exceed 3 Perfect IVs

    //Set ability
    SetMonData(mon, MON_DATA_ABILITY_NUM, &abilityNum);

    // Set Held Item
    if (item)
        SetMonData(mon, MON_DATA_HELD_ITEM, &item);

    //Set moves
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(mon, moves[i], i);

    CalculateMonStats(mon);
}

// gets a random level of the species based on map data.
//if it was a hidden encounter, updates the environment it is to be found from the wildheader encounterRate
static u8 DexNavTryGenerateMonLevel(enum Species species, enum EncounterType environment)
{
    u8 levelBase = GetEncounterLevelFromMapData(species, environment);
    u8 levelBonus = gSaveBlock3Ptr->dexNavChain / 5;

    if (levelBase == MON_LEVEL_NONEXISTENT)
        return MON_LEVEL_NONEXISTENT;   //species not found in the area

    if (Random() % 100 < 4)
        levelBonus += 10; //4% chance of having a +10 level

    if (levelBase + levelBonus > MAX_LEVEL)
        return MAX_LEVEL;
    else
        return levelBase + levelBonus;
}

static enum Move GetRandomEggMove(enum Species species)
{
    u32 numEggMoves = 0;
    const u16 *eggMoveLearnset = GetSpeciesEggMoves(species);
    for (u32 i = 0; eggMoveLearnset[i] != MOVE_UNAVAILABLE; i++)
        numEggMoves++;

    enum Move result = *(const u16 *)(RandomElementArray(RNG_DEXNAV_RANDOM_EGG_MOVE, eggMoveLearnset, sizeof(u16), numEggMoves));
    return result;
}

static void DexNavGenerateMoveset(enum Species species, u8 searchLevel, u8 encounterLevel, u16 *moveDst)
{
    bool8 genMove = FALSE;
    u16 randVal = Random() % 100;
    u16 i;

    // see if first move slot should be an egg move
    if (searchLevel < 5)
    {
        if (SEARCHLEVEL0_MOVECHANCE != 0 && randVal < SEARCHLEVEL0_MOVECHANCE)
            genMove = TRUE;
    }
    else if (searchLevel < 10)
    {
        if (SEARCHLEVEL5_MOVECHANCE != 0 && randVal < SEARCHLEVEL5_MOVECHANCE)
            genMove = TRUE;
    }
    else if (searchLevel < 25)
    {
        if (SEARCHLEVEL10_MOVECHANCE != 0 && randVal < SEARCHLEVEL10_MOVECHANCE)
            genMove = TRUE;
    }
    else if (searchLevel < 50)
    {
        if (SEARCHLEVEL25_MOVECHANCE != 0 && randVal < SEARCHLEVEL25_MOVECHANCE)
            genMove = TRUE;
    }
    else if (searchLevel < 100)
    {
        if (SEARCHLEVEL50_MOVECHANCE != 0 && randVal < SEARCHLEVEL50_MOVECHANCE)
            genMove = TRUE;
    }
    else
    {
        if (SEARCHLEVEL100_MOVECHANCE != 0 && randVal < SEARCHLEVEL100_MOVECHANCE)
            genMove = TRUE;
    }

    // Generate a wild mon just to get the initial moveset (later overwritten by CreateDexNavWildMon)
    CreateWildMon(species, encounterLevel);

    // Store generated mon moves into Dex Nav Struct
    for (i = 0; i < MAX_MON_MOVES; i++)
        moveDst[i] = GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_MOVE1 + i);

    // set first move slot to a random egg move if search level is good enough
    if (genMove)
        moveDst[0] = GetRandomEggMove(GetEggSpecies(species));
}

static enum Item DexNavGenerateHeldItem(enum Species species, u8 searchLevel)
{
    u16 randVal = Random() % 100;
    u8 searchLevelInfluence = searchLevel >> 1;
    enum Item item1 = gSpeciesInfo[species].itemCommon;
    enum Item item2 = gSpeciesInfo[species].itemRare;

    // if both are the same, 100% to hold
    if (item1 == item2)
        return item1;

    // if no items can be held, then yeah...no items
    if (item2 == ITEM_NONE && item1 == ITEM_NONE)
        return ITEM_NONE;

    // if only one entry, 50% chance
    if (item2 == ITEM_NONE && item1 != ITEM_NONE)
        return (randVal < 50) ? item1 : ITEM_NONE;

    // if both are distinct item1 = 50% + srclvl/2; item2 = 5% + srchlvl/2
    if (randVal < (50 + searchLevelInfluence + 5 + searchLevel))
        return (randVal > 5 + searchLevelInfluence) ? item1 : item2;
    else
        return ITEM_NONE;

    return ITEM_NONE;
}

static u8 DexNavGetAbilityNum(enum Species species, u8 searchLevel)
{
    bool8 genAbility = FALSE;
    u16 randVal = Random() % 100;
    u8 abilityNum = 0;

    if (searchLevel < 5)
    {
        #if (SEARCHLEVEL0_ABILITYCHANCE != 0)
        if (randVal < SEARCHLEVEL0_ABILITYCHANCE)
            genAbility = TRUE;
        #endif
    }
    else if (searchLevel < 10)
    {
        #if (SEARCHLEVEL5_ABILITYCHANCE != 0)
        if (randVal < SEARCHLEVEL5_ABILITYCHANCE)
            genAbility = TRUE;
        #endif
    }
    else if (searchLevel < 25)
    {
        #if (SEARCHLEVEL10_ABILITYCHANCE != 0)
        if (randVal < SEARCHLEVEL10_ABILITYCHANCE)
            genAbility = TRUE;
        #endif
    }
    else if (searchLevel < 50)
    {
        #if (SEARCHLEVEL25_ABILITYCHANCE != 0)
        if (randVal < SEARCHLEVEL25_ABILITYCHANCE)
            genAbility = TRUE;
        #endif
    }
    else if (searchLevel < 100)
    {
        #if (SEARCHLEVEL50_ABILITYCHANCE != 0)
        if (randVal < SEARCHLEVEL50_ABILITYCHANCE)
            genAbility = TRUE;
        #endif
    }
    else
    {
        #if (SEARCHLEVEL100_ABILITYCHANCE != 0)
        if (randVal < SEARCHLEVEL100_ABILITYCHANCE)
            genAbility = TRUE;
        #endif
    }

    if (genAbility
            && GetSpeciesAbility(species, 2) != ABILITY_NONE
            && GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT))
    {
        //Only give hidden ability if Pokemon has been caught before
        abilityNum = 2;
    }
    else
    {
        //Pick a normal ability of that Pokemon
        if (GetSpeciesAbility(species, 1) != ABILITY_NONE)
            abilityNum = Random() & 1;
        else
            abilityNum = 0;
    }

    return abilityNum;
}

static u8 DexNavGeneratePotential(u8 searchLevel)
{
    u8 genChance = 0;
    int randVal = Random() % 100;

    if (searchLevel < 5)
    {
        genChance = SEARCHLEVEL0_ONESTAR + SEARCHLEVEL0_TWOSTAR + SEARCHLEVEL0_THREESTAR;
        if (randVal < genChance)
        {
            // figure out which star it is
            if (randVal < SEARCHLEVEL0_ONESTAR)
                return 1;
            else if (randVal < (SEARCHLEVEL0_ONESTAR + SEARCHLEVEL0_TWOSTAR))
                return 2;
            else
                return 3;
        }
    }
    else if (searchLevel < 10)
    {
        genChance = SEARCHLEVEL5_ONESTAR + SEARCHLEVEL5_TWOSTAR + SEARCHLEVEL5_THREESTAR;
        if (randVal < genChance)
        {
            // figure out which star it is
            if (randVal < SEARCHLEVEL5_ONESTAR)
                return 1;
            else if (randVal < (SEARCHLEVEL5_ONESTAR + SEARCHLEVEL5_TWOSTAR))
                return 2;
            else
                return 3;
        }
    }
    else if (searchLevel < 25)
    {
        genChance = SEARCHLEVEL10_ONESTAR + SEARCHLEVEL10_TWOSTAR + SEARCHLEVEL10_THREESTAR;
        if (randVal < genChance)
        {
            // figure out which star it is
            if (randVal < SEARCHLEVEL10_ONESTAR)
                return 1;
            else if (randVal < (SEARCHLEVEL10_ONESTAR + SEARCHLEVEL10_TWOSTAR))
                return 2;
            else
                return 3;
        }
    }
    else if (searchLevel < 50)
    {
        genChance = SEARCHLEVEL25_ONESTAR + SEARCHLEVEL25_TWOSTAR + SEARCHLEVEL25_THREESTAR;
        if (randVal < genChance)
        {
            // figure out which star it is
            if (randVal < SEARCHLEVEL25_ONESTAR)
                return 1;
            else if (randVal < (SEARCHLEVEL25_ONESTAR + SEARCHLEVEL25_TWOSTAR))
                return 2;
            else
                return 3;
        }
    }
    else if (searchLevel < 100)
    {
        genChance = SEARCHLEVEL50_ONESTAR + SEARCHLEVEL50_TWOSTAR + SEARCHLEVEL50_THREESTAR;
        if (randVal < genChance)
        {
            // figure out which star it is
            if (randVal < SEARCHLEVEL50_ONESTAR)
                return 1;
            else if (randVal < (SEARCHLEVEL50_ONESTAR + SEARCHLEVEL50_TWOSTAR))
                return 2;
            else
                return 3;
        }
    }
    else
    {
        genChance = SEARCHLEVEL100_ONESTAR + SEARCHLEVEL100_TWOSTAR + SEARCHLEVEL100_THREESTAR;
        if (randVal < genChance)
        {
            // figure out which star it is
            if (randVal < SEARCHLEVEL100_ONESTAR)
                return 1;
            else if (randVal < (SEARCHLEVEL100_ONESTAR + SEARCHLEVEL100_TWOSTAR))
                return 2;
            else
                return 3;
        }
    }

    return 0;   // No potential
}

static u8 GetEncounterLevelFromMapData(enum Species species, enum EncounterType environment)
{
    u32 headerId = GetCurrentMapWildMonHeaderId();
    enum TimeOfDay timeOfDay;
    u8 min = MAX_LEVEL;
    u8 max = 0;
    u8 i;

    if (headerId == HEADER_NONE)
        return MON_LEVEL_NONEXISTENT;

    switch (environment)
    {
    case ENCOUNTER_TYPE_LAND:    // grass
        timeOfDay = GetTimeOfDayForEncounters(headerId, WILD_AREA_LAND);
        const struct WildPokemonInfo *landMonsInfo = gWildMonHeaders[headerId].encounterTypes[timeOfDay].landMonsInfo;

        if (landMonsInfo == NULL)
            return MON_LEVEL_NONEXISTENT; //Hidden Pokémon should only appear on walkable tiles or surf tiles

        for (i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
        {
            if (landMonsInfo->wildPokemon[i].species == species)
            {
                min = (min < landMonsInfo->wildPokemon[i].minLevel) ? min : landMonsInfo->wildPokemon[i].minLevel;
                max = (max > landMonsInfo->wildPokemon[i].maxLevel) ? max : landMonsInfo->wildPokemon[i].maxLevel;
            }
        }
        break;
    case ENCOUNTER_TYPE_WATER:    //water
        timeOfDay = GetTimeOfDayForEncounters(headerId, WILD_AREA_WATER);
        const struct WildPokemonInfo *waterMonsInfo = gWildMonHeaders[headerId].encounterTypes[timeOfDay].waterMonsInfo;

        if (waterMonsInfo == NULL)
            return MON_LEVEL_NONEXISTENT; //Hidden Pokémon should only appear on walkable tiles or surf tiles

        for (i = 0; i < NUM_WATER_MONS_ENCOUNTER_SLOTS; i++)
        {
            if (waterMonsInfo->wildPokemon[i].species == species)
            {
                min = (min < waterMonsInfo->wildPokemon[i].minLevel) ? min : waterMonsInfo->wildPokemon[i].minLevel;
                max = (max > waterMonsInfo->wildPokemon[i].maxLevel) ? max : waterMonsInfo->wildPokemon[i].maxLevel;
            }
        }
        break;
    case ENCOUNTER_TYPE_HIDDEN:
        timeOfDay = GetTimeOfDayForEncounters(headerId, WILD_AREA_HIDDEN);
        const struct WildPokemonInfo *hiddenMonsInfo = gWildMonHeaders[headerId].encounterTypes[timeOfDay].hiddenMonsInfo;

        if (hiddenMonsInfo == NULL)
            return MON_LEVEL_NONEXISTENT;

        for (i = 0; i < NUM_HIDDEN_MONS_ENCOUNTER_SLOTS; i++)
        {
            if (hiddenMonsInfo->wildPokemon[i].species == species)
            {
                min = (min < hiddenMonsInfo->wildPokemon[i].minLevel) ? min : hiddenMonsInfo->wildPokemon[i].minLevel;
                max = (max > hiddenMonsInfo->wildPokemon[i].maxLevel) ? max : hiddenMonsInfo->wildPokemon[i].maxLevel;
            }
        }

        // use encounter rate to signify is hidden Pokémon are on land or in water
        if (hiddenMonsInfo->encounterRate == 1)
            sDexNavSearchDataPtr->environment = ENCOUNTER_TYPE_WATER;
        else
            sDexNavSearchDataPtr->environment = ENCOUNTER_TYPE_LAND;
        break;
    default:
        return MON_LEVEL_NONEXISTENT;
    }

    if (max == 0)
        return MON_LEVEL_NONEXISTENT;

    return RandomUniform(RNG_DEXNAV_ENCOUNTER_LEVEL, min, max);
}


///////////////////
//// DEXNAV GUI ///
///////////////////
// The screen, as Tessera Kuronia's (previews/menu/dexnav_tessera_boceto.png): one tab for each kind of encounter the place has, the
// Pokédex's rows at the left, and at the right the tab's counts or the chosen species. How it is put together:
//
//   layer 1     the ground, a picture (tools/kuronia/dexnav_screen.py): the sky blue with its grid and the strip above. Palette 1
//   layer 0     one window as large as the screen, drawn whole by code at every change: plates, frames, letters, the bar. Palette 0
//   sprites     the rows' icons at three quarters of their size (a seen species' in one color) and the chosen species' picture
//
// Left and right choose a tab and A enters it; inside, up and down choose a species, A searches for it, R registers it and B goes back.
#define W0              0
#define ROWS            5
#define ROW_Y           31
#define ROW_PITCH       22
#define PANEL_X         114     // the right side: from here to PANEL_RIGHT
#define PANEL_RIGHT     236
#define PIC_X           147     // the picture's center
#define PIC_Y           62
#define PIC_PAL_SLOT    15
#define ICON_MATRIX     31
#define TAG_SILHOUETTE  0x4B40
#define NO_PIC          0xFFFF

// the window's palette (tools/kuronia/dexnav_screen.py)
enum { P_NONE, P_WHITE, P_SOFT, P_ACCENT, P_UNSEEN, P_SHADOW, P_PLATE, P_EDGE, P_LIT, P_RED, P_BAR, P_CELL, P_STRIP, P_BLUE, P_GOLD, P_KEY };

static const struct KuroniaKeyColors sKeyColors = {P_KEY, P_WHITE, P_NONE};

static const struct BgTemplate sDexNavMenuBgTemplates[2] =
{
    {
        .bg = 0,
        .charBaseIndex = 0,
        .mapBaseIndex = 31,
        .priority = 0
    },
    {
        .bg = 1,
        .charBaseIndex = 3,
        .mapBaseIndex = 30,
        .priority = 1
    }
};

static const struct WindowTemplate sDexNavGuiWindowTemplates[] =
{
    {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = 0, .baseBlock = 1},
    DUMMY_WIN_TEMPLATE
};

static void DexNav_VBlankCB(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void DexNav_MainCB(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static bool8 DexNav_InitBgs(void)
{
    ResetVramOamAndBgCntRegs();
    ResetAllBgsCoordinates();
    sBg1TilemapBuffer = Alloc(0x800);
    if (sBg1TilemapBuffer == NULL)
        return FALSE;

    memset(sBg1TilemapBuffer, 0, 0x800);
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sDexNavMenuBgTemplates, NELEMS(sDexNavMenuBgTemplates));
    SetBgTilemapBuffer(1, sBg1TilemapBuffer);
    ScheduleBgCopyTilemapToVram(1);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_1D_MAP | DISPCNT_OBJ_ON);
    SetGpuReg(REG_OFFSET_BLDCNT , 0);
    ShowBg(0);
    ShowBg(1);
    return TRUE;
}

static void DexNav_LoadGraphics(void)
{
    LoadBgTiles(1, sKDexNavBg_Gfx, sizeof(sKDexNavBg_Gfx), 0);
    CopyToBgTilemapBuffer(1, sKDexNavBg_Map, sizeof(sKDexNavBg_Map), 0);
    ScheduleBgCopyTilemapToVram(1);
    LoadPalette(sKDexNavTextPal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
    LoadPalette(sKDexNavBg_Pal, BG_PLTT_ID(1), PLTT_SIZE_4BPP);
}

static void DexNav_InitWindows(void)
{
    InitWindows(sDexNavGuiWindowTemplates);
    DeactivateAllTextPrinters();
    FillWindowPixelBuffer(W0, PIXEL_FILL(P_NONE));
    PutWindowTilemap(W0);
    ScheduleBgCopyTilemapToVram(0);
}

static void DexNavGuiFreeResources(void)
{
    if (sDexNavUiDataPtr->picId != NO_PIC)
        FreeAndDestroyMonPicSprite(sDexNavUiDataPtr->picId);
    Free(sDexNavUiDataPtr);
    Free(sBg1TilemapBuffer);
    FreeAllWindowBuffers();
}

static void CB1_InitDexNavSearch(void)
{
    if (!gPaletteFade.active && !ArePlayerFieldControlsLocked() && gMain.callback2 == CB2_Overworld)
    {
        SetMainCallback1(CB1_Overworld);
        InitDexNavSearch(gSpecialVar_0x8000, gSpecialVar_0x8001);
    }
}

static void CB1_DexNavSearchCallback(void)
{
    CB1_InitDexNavSearch();
}

static void Task_DexNavExitAndSearch(u8 taskId)
{
    DespawnAllOverworldWildEncounters(OWE_GENERATED, 0);
    DexNavGuiFreeResources();
    DestroyTask(taskId);
    SetMainCallback1(CB1_DexNavSearchCallback);
    SetMainCallback2(CB2_ReturnToField);
}

static void Task_DexNavFadeAndExit(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        SetMainCallback2(sDexNavUiDataPtr->savedCallback);
        DexNavGuiFreeResources();
        DestroyTask(taskId);
    }
}

static void DexNavFadeAndExit(void)
{
    BeginNormalPaletteFade(0xFFFFFFFF, 0, 0, 16, RGB_BLACK);
    CreateTask(Task_DexNavFadeAndExit, 0);
    SetVBlankCallback(DexNav_VBlankCB);
    SetMainCallback2(DexNav_MainCB);
}

static bool8 SpeciesInArray(enum Species species, u8 section)
{
    u32 i;
    enum NationalDexOrder dexNum = SpeciesToNationalPokedexNum(species);

    switch (section)
    {
    case 0: //land
        for (i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
        {
            if (SpeciesToNationalPokedexNum(sDexNavUiDataPtr->landSpecies[i]) == dexNum)
                return TRUE;
        }
        break;
    case 1: //water
        for (i = 0; i < NUM_WATER_MONS_ENCOUNTER_SLOTS; i++)
        {
            if (SpeciesToNationalPokedexNum(sDexNavUiDataPtr->waterSpecies[i]) == dexNum)
                return TRUE;
        }
        break;
    case 2: //hidden
        for (i = 0; i < NUM_HIDDEN_MONS_ENCOUNTER_SLOTS; i++)
        {
            if (SpeciesToNationalPokedexNum(sDexNavUiDataPtr->hiddenSpecies[i]) == dexNum)
                return TRUE;
        }
        break;
    default:
        break;
    }

    return FALSE;
}

// The species of a kind of encounter, each once, and how many they are.
static const enum Species *SectionSpecies(u32 environment, u32 *count)
{
    const enum Species *list;
    u32 max, i;

    switch (environment)
    {
    case ENCOUNTER_TYPE_WATER:
        list = sDexNavUiDataPtr->waterSpecies;
        max = NUM_WATER_MONS_ENCOUNTER_SLOTS;
        break;
    case ENCOUNTER_TYPE_HIDDEN:
        list = sDexNavUiDataPtr->hiddenSpecies;
        max = NUM_HIDDEN_MONS_ENCOUNTER_SLOTS;
        break;
    default:
        list = sDexNavUiDataPtr->landSpecies;
        max = NUM_LAND_MONS_ENCOUNTER_SLOTS;
        break;
    }
    for (i = 0; i < max && list[i] != SPECIES_NONE && list[i] <= NUM_SPECIES; i++)
        ;
    *count = i;
    return list;
}

// get unique wild encounters on current map
static void DexNavLoadEncounterData(void)
{
    static const u8 sOrder[] = {ENCOUNTER_TYPE_LAND, ENCOUNTER_TYPE_WATER, ENCOUNTER_TYPE_HIDDEN};
    u8 grassIndex = 0;
    u8 waterIndex = 0;
    u8 hiddenIndex = 0;
    enum Species species;
    u32 i, count;
    u32 headerId = GetCurrentMapWildMonHeaderId();
    enum TimeOfDay timeOfDay;

    // nop struct data
    memset(sDexNavUiDataPtr->landSpecies, 0, sizeof(sDexNavUiDataPtr->landSpecies));
    memset(sDexNavUiDataPtr->waterSpecies, 0, sizeof(sDexNavUiDataPtr->waterSpecies));
    memset(sDexNavUiDataPtr->hiddenSpecies, 0, sizeof(sDexNavUiDataPtr->hiddenSpecies));
    sDexNavUiDataPtr->sectionCount = 0;
    if (headerId == HEADER_NONE)
        return;

    timeOfDay = GetTimeOfDayForEncounters(headerId, WILD_AREA_LAND);
    const struct WildPokemonInfo *landMonsInfo = gWildMonHeaders[headerId].encounterTypes[timeOfDay].landMonsInfo;
    timeOfDay = GetTimeOfDayForEncounters(headerId, WILD_AREA_WATER);
    const struct WildPokemonInfo *waterMonsInfo = gWildMonHeaders[headerId].encounterTypes[timeOfDay].waterMonsInfo;
    timeOfDay = GetTimeOfDayForEncounters(headerId, WILD_AREA_HIDDEN);
    const struct WildPokemonInfo *hiddenMonsInfo = gWildMonHeaders[headerId].encounterTypes[timeOfDay].hiddenMonsInfo;

    // land mons
    if (landMonsInfo != NULL && landMonsInfo->encounterRate != 0)
    {
        for (i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
        {
            species = landMonsInfo->wildPokemon[i].species;
            if (species != SPECIES_NONE && !SpeciesInArray(species, 0))
                sDexNavUiDataPtr->landSpecies[grassIndex++] = landMonsInfo->wildPokemon[i].species;
        }
    }

    // water mons
    if (waterMonsInfo != NULL && waterMonsInfo->encounterRate != 0)
    {
        for (i = 0; i < NUM_WATER_MONS_ENCOUNTER_SLOTS; i++)
        {
            species = waterMonsInfo->wildPokemon[i].species;
            if (species != SPECIES_NONE && !SpeciesInArray(species, 1))
                sDexNavUiDataPtr->waterSpecies[waterIndex++] = waterMonsInfo->wildPokemon[i].species;
        }
    }

    // hidden mons
    if (hiddenMonsInfo != NULL) // no encounter rate check since 0 means land, 1 means water encounters
    {
        for (i = 0; i < NUM_HIDDEN_MONS_ENCOUNTER_SLOTS; i++)
        {
            species = hiddenMonsInfo->wildPokemon[i].species;
            if (species != SPECIES_NONE && !SpeciesInArray(species, 2))
                sDexNavUiDataPtr->hiddenSpecies[hiddenIndex++] = hiddenMonsInfo->wildPokemon[i].species;
        }
    }

    // a tab for each kind that has species
    for (i = 0; i < NELEMS(sOrder); i++)
    {
        SectionSpecies(sOrder[i], &count);
        if (count != 0)
            sDexNavUiDataPtr->sections[sDexNavUiDataPtr->sectionCount++] = sOrder[i];
    }
}

// The hidden ones are not known without the detector, as the expansion has it.
static bool32 SeenIn(enum Species species, u32 environment)
{
    if (species == SPECIES_NONE || species > NUM_SPECIES)
        return FALSE;
    if (environment == ENCOUNTER_TYPE_HIDDEN && !FlagGet(DN_FLAG_DETECTOR_MODE))
        return FALSE;
    return GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_SEEN);
}

static bool32 CaughtIn(enum Species species, u32 environment)
{
    return SeenIn(species, environment) && GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT);
}

// The species under the cursor inside a tab, whether seen or not; SPECIES_NONE outside one.
static enum Species ChosenSpecies(void)
{
    u32 count, environment = sDexNavUiDataPtr->environment;
    const enum Species *list = SectionSpecies(environment, &count);

    if (!sDexNavUiDataPtr->entered || sDexNavUiDataPtr->cursor[environment] >= count)
        return SPECIES_NONE;
    return list[sDexNavUiDataPtr->cursor[environment]];
}

// The one that can be searched for and registered: seen.
static enum Species DexNavGetSpecies(void)
{
    enum Species species = ChosenSpecies();

    return SeenIn(species, sDexNavUiDataPtr->environment) ? species : SPECIES_NONE;
}

static s32 Print(u32 font, s32 x, s32 y, u32 color, u32 shadow, const u8 *text)
{
    u8 colors[3] = {P_NONE, color, shadow};

    AddTextPrinterParameterized3(W0, font, x, y, colors, TEXT_SKIP_DRAW, text);
    return x + GetStringWidth(font, text, 0);
}

static void PrintRight(u32 font, s32 right, s32 y, u32 color, u32 shadow, const u8 *text)
{
    Print(font, right - GetStringWidth(font, text, 0), y, color, shadow, text);
}

// A leaning plate and a six-sided frame, as the Pokédex's pages draw them (src/kuronia_dex_pages.c's Plate and Frame, which are its own:
// these two are theirs, with the frame two rows shorter).
static void Plate(s32 x0, s32 y, s32 h, bool32 on, s32 x1, s32 lean)
{
    u32 fill = on ? P_LIT : P_PLATE, edge = on ? P_GOLD : P_EDGE;
    s32 r;

    for (r = 0; r <= h; r++)
    {
        s32 xl = x0 + lean - (lean * r + h / 2) / h;

        if (r == 0 || r == h)
        {
            KuroniaFillRect(W0, edge, xl, y + r, x1 - xl + 1, 1);
        }
        else
        {
            KuroniaFillRect(W0, fill, xl + 1, y + r, x1 - xl, 1);
            KuroniaFillRect(W0, edge, xl, y + r, 1, 1);
            KuroniaFillRect(W0, edge, x1, y + r, 1, 1);
        }
    }
}

static void Frame(s32 x, s32 y, bool32 on)
{
    u32 edge = on ? P_GOLD : P_EDGE;
    s32 r;

    for (r = 0; r < 22; r++)
    {
        s32 in = r <= 10 ? (7 * (10 - r) + 5) / 10 : (7 * (r - 10) + 5) / 11;     // how far in from the widest row, the middle one
        s32 x0 = x + in, x1 = x + 32 - in;

        if (r == 0 || r == 21)
        {
            KuroniaFillRect(W0, edge, x0, y + r, x1 - x0 + 1, 1);
        }
        else
        {
            KuroniaFillRect(W0, P_CELL, x0 + 1, y + r, x1 - x0 - 1, 1);
            KuroniaFillRect(W0, edge, x0, y + r, 1, 1);
            KuroniaFillRect(W0, edge, x1, y + r, 1, 1);
        }
    }
}

static const u8 *SectionName(u32 environment)
{
    switch (environment)
    {
    case ENCOUNTER_TYPE_WATER:
        return gKDexNavText_Water;
    case ENCOUNTER_TYPE_HIDDEN:
        return gKDexNavText_Hidden;
    default:
        return (GetCurrentMapType() == MAP_TYPE_UNDERGROUND) ? gKDexNavText_Cave : gKDexNavText_Grass;
    }
}

static void SectionCounts(u32 environment, u32 *seen, u32 *caught, u32 *total)
{
    const enum Species *list = SectionSpecies(environment, total);
    u32 i;

    *seen = *caught = 0;
    for (i = 0; i < *total; i++)
    {
        if (SeenIn(list[i], environment))
            (*seen)++;
        if (CaughtIn(list[i], environment))
            (*caught)++;
    }
}

// "label5 / 6" into gStringVar4
static void CountText(const u8 *label, u32 count, u32 total, bool32 spaced)
{
    static const u8 sSlash[] = _("/"), sSlashSpaced[] = _(" / ");
    u8 *end = StringCopy(gStringVar4, label);

    end = ConvertIntToDecimalStringN(end, count, STR_CONV_MODE_LEFT_ALIGN, 2);
    end = StringCopy(end, spaced ? sSlashSpaced : sSlash);
    ConvertIntToDecimalStringN(end, total, STR_CONV_MODE_LEFT_ALIGN, 2);
}

static void DrawTabs(void)
{
    u32 i, seen, caught, total;

    for (i = 0; i < sDexNavUiDataPtr->sectionCount; i++)
    {
        s32 x = 4 + i * 78;
        bool32 on = (i == sDexNavUiDataPtr->section);

        Plate(x, 16, 11, on, x + 74, 4);
        Print(FONT_SMALL, x + 9, 16, on ? P_WHITE : P_SOFT, P_SHADOW, SectionName(sDexNavUiDataPtr->sections[i]));
        SectionCounts(sDexNavUiDataPtr->sections[i], &seen, &caught, &total);
        CountText(gText_EmptyString2, seen, total, FALSE);
        PrintRight(FONT_SMALL, x + 70, 16, on ? P_ACCENT : P_SOFT, P_SHADOW, gStringVar4);
    }
}

static void NoIcons(void)
{
    u32 i;

    for (i = 0; i < ROWS; i++)
    {
        if (sDexNavUiDataPtr->iconIds[i] < MAX_SPRITES)
            FreeAndDestroyMonIconSprite(&gSprites[sDexNavUiDataPtr->iconIds[i]]);
        sDexNavUiDataPtr->iconIds[i] = MAX_SPRITES;
    }
}

static void DrawRows(void)
{
    static const u8 sText_Question[] = _("?"), sText_Dashes[] = _("-----");
    u32 environment = sDexNavUiDataPtr->environment, count, j;
    const enum Species *list = SectionSpecies(environment, &count);
    u32 first = sDexNavUiDataPtr->first[environment], registered = VarGet(DN_VAR_SPECIES);

    NoIcons();
    for (j = 0; j < ROWS && first + j < count; j++)
    {
        enum Species species = list[first + j];
        s32 y = ROW_Y + j * ROW_PITCH;
        bool32 on = sDexNavUiDataPtr->entered && first + j == sDexNavUiDataPtr->cursor[environment];

        Plate(30, y + 2, 17, on, 110, 4);
        Frame(4, y, on);
        if (SeenIn(species, environment))
        {
            bool32 caught = CaughtIn(species, environment);
            const u8 *name = GetSpeciesName(species);
            u8 id = CreateMonIcon(species, SpriteCallbackDummy, 20, y + 10, 2, 0);

            if (caught)
                BlitBitmapRectToWindow(W0, sKDexNavBall_Gfx, 0, 0, 64, 16, 40, y + 6, 9, 9);
            Print(GetFontIdToFit(name, FONT_SMALL, 0, 46), 52, y + 4, (caught || on) ? P_WHITE : P_SOFT, P_SHADOW, name);
            sDexNavUiDataPtr->iconIds[j] = id;
            if (id < MAX_SPRITES)
            {
                struct Sprite *icon = &gSprites[id];

                icon->oam.priority = 0;
                icon->oam.affineMode = ST_OAM_AFFINE_NORMAL;
                icon->oam.matrixNum = ICON_MATRIX;
                icon->affineAnimPaused = TRUE;
                if (!caught)
                    icon->oam.paletteNum = sDexNavUiDataPtr->silhouettePal;
            }
            if ((registered & DEXNAV_MASK_SPECIES) == species && (registered >> 14) == environment)
                PrintRight(FONT_SMALL, 106, y + 4, P_GOLD, P_SHADOW, gKKeyText_R);
        }
        else
        {
            Print(FONT_SMALL, 20 - GetStringWidth(FONT_SMALL, sText_Question, 0) / 2, y + 4, P_UNSEEN, P_NONE, sText_Question);
            Print(FONT_SMALL, 52, y + 4, P_UNSEEN, P_NONE, sText_Dashes);
        }
    }
    if (first > 0)
    {
        KuroniaFillRect(W0, P_GOLD, 69, 28, 3, 1);
        KuroniaFillRect(W0, P_GOLD, 67, 29, 7, 1);
    }
    if (first + ROWS < count)
    {
        KuroniaFillRect(W0, P_GOLD, 66, 141, 9, 1);
        KuroniaFillRect(W0, P_GOLD, 68, 142, 5, 1);
        KuroniaFillRect(W0, P_GOLD, 70, 143, 1, 1);
    }
}

// What the search gives at a search level, in percent: the generator's own numbers (include/config/dexnav.h), by its bands.
static u32 Band(u32 searchLevel)
{
    return searchLevel < 5 ? 0 : searchLevel < 10 ? 1 : searchLevel < 25 ? 2 : searchLevel < 50 ? 3 : searchLevel < 100 ? 4 : 5;
}

static const u8 sAbilityChance[] = {SEARCHLEVEL0_ABILITYCHANCE, SEARCHLEVEL5_ABILITYCHANCE, SEARCHLEVEL10_ABILITYCHANCE, SEARCHLEVEL25_ABILITYCHANCE, SEARCHLEVEL50_ABILITYCHANCE, SEARCHLEVEL100_ABILITYCHANCE};
static const u8 sMoveChance[] = {SEARCHLEVEL0_MOVECHANCE, SEARCHLEVEL5_MOVECHANCE, SEARCHLEVEL10_MOVECHANCE, SEARCHLEVEL25_MOVECHANCE, SEARCHLEVEL50_MOVECHANCE, SEARCHLEVEL100_MOVECHANCE};
static const u8 sStarChance[] =     // at least one star: one perfect IV or more
{
    SEARCHLEVEL0_ONESTAR + SEARCHLEVEL0_TWOSTAR + SEARCHLEVEL0_THREESTAR, SEARCHLEVEL5_ONESTAR + SEARCHLEVEL5_TWOSTAR + SEARCHLEVEL5_THREESTAR,
    SEARCHLEVEL10_ONESTAR + SEARCHLEVEL10_TWOSTAR + SEARCHLEVEL10_THREESTAR, SEARCHLEVEL25_ONESTAR + SEARCHLEVEL25_TWOSTAR + SEARCHLEVEL25_THREESTAR,
    SEARCHLEVEL50_ONESTAR + SEARCHLEVEL50_TWOSTAR + SEARCHLEVEL50_THREESTAR, SEARCHLEVEL100_ONESTAR + SEARCHLEVEL100_TWOSTAR + SEARCHLEVEL100_THREESTAR,
};

static void ChanceRow(u32 row, const u8 *label, u32 percent)
{
    static const u8 sPercent[] = _(" %");
    s32 y = 96 + row * 11;

    Print(FONT_SMALL, PANEL_X + 10, y, P_WHITE, P_SHADOW, label);
    StringCopy(ConvertIntToDecimalStringN(gStringVar4, percent, STR_CONV_MODE_LEFT_ALIGN, 3), sPercent);
    PrintRight(FONT_SMALL, PANEL_RIGHT - 5, y, P_ACCENT, P_SHADOW, gStringVar4);
}

static void DrawCell(void)
{
    KuroniaFillRect(W0, P_EDGE, PANEL_X, 29, 67, 66);
    KuroniaFillRect(W0, P_CELL, PANEL_X + 1, 30, 65, 64);
}

// The right side: the place has nothing; a tab's counts; the chosen species, seen or not.
static void DrawPanel(void)
{
    static const u8 sText_Question[] = _("?");
    u32 environment = sDexNavUiDataPtr->environment, seen, caught, total;
    enum Species species = ChosenSpecies(), pic = SPECIES_NONE;

    if (sDexNavUiDataPtr->sectionCount == 0)
    {
        Plate(30, 62, 20, FALSE, 210, 5);
        Print(FONT_SMALL, 120 - GetStringWidth(FONT_SMALL, gKDexNavText_Empty, 0) / 2, 66, P_WHITE, P_SHADOW, gKDexNavText_Empty);
    }
    else if (!sDexNavUiDataPtr->entered)
    {
        u32 registered = VarGet(DN_VAR_SPECIES) & DEXNAV_MASK_SPECIES;

        SectionCounts(environment, &seen, &caught, &total);
        Plate(PANEL_X, 31, 44, FALSE, PANEL_RIGHT, 4);
        Print(FONT_NORMAL, PANEL_X + 10, 33, P_ACCENT, P_SHADOW, SectionName(environment));
        KuroniaFillRect(W0, P_EDGE, PANEL_X + 7, 48, 111, 1);
        CountText(gKDexNavText_Seen, seen, total, TRUE);
        Print(FONT_SMALL, PANEL_X + 10, 50, P_WHITE, P_SHADOW, gStringVar4);
        CountText(gKDexNavText_Caught, caught, total, TRUE);
        Print(FONT_SMALL, PANEL_X + 10, 61, P_WHITE, P_SHADOW, gStringVar4);
        Plate(PANEL_X, 82, 30, FALSE, PANEL_RIGHT, 4);
        Print(GetFontIdToFit(gKDexNavText_OnMapR, FONT_SMALL, 0, 108), PANEL_X + 10, 84, P_SOFT, P_SHADOW, gKDexNavText_OnMapR);
        if (registered != SPECIES_NONE)
            Print(FONT_SMALL, PANEL_X + 10, 95, P_WHITE, P_SHADOW, GetSpeciesName(registered));
        else
            Print(FONT_SMALL, PANEL_X + 10, 95, P_UNSEEN, P_NONE, gKDexNavText_NoneYet);
    }
    else if (!SeenIn(species, environment))
    {
        DrawCell();
        Print(FONT_NORMAL, PIC_X - GetStringWidth(FONT_NORMAL, sText_Question, 0) / 2, 54, P_UNSEEN, P_NONE, sText_Question);
        Plate(PANEL_X, 96, 26, FALSE, PANEL_RIGHT, 4);
        Print(GetFontIdToFit(gKDexNavText_NotSeen1, FONT_SMALL, 0, 108), PANEL_X + 10, 97, P_SOFT, P_SHADOW, gKDexNavText_NotSeen1);
        Print(GetFontIdToFit(gKDexNavText_NotSeen2, FONT_SMALL, 0, 108), PANEL_X + 10, 108, P_SOFT, P_SHADOW, gKDexNavText_NotSeen2);
    }
    else
    {
        u32 level = GetSearchLevel(species), band = Band(level);
        enum Ability hidden = GetSpeciesAbility(species, 2);
        const u8 *name;
        u8 *end;

        pic = species;
        DrawCell();
        Print(FONT_SMALL, 185, 33, P_SOFT, P_SHADOW, gKDexNavText_SearchLevel);
        end = StringCopy(gStringVar4, gKDexNavText_Lv);
        *end++ = CHAR_SPACE;
        ConvertIntToDecimalStringN(end, level, STR_CONV_MODE_LEFT_ALIGN, 3);
        Print(FONT_NORMAL, 185, 44, P_WHITE, P_SHADOW, gStringVar4);
        Print(FONT_SMALL, 185, 64, P_SOFT, P_SHADOW, gKDexNavText_Chain);
        ConvertIntToDecimalStringN(gStringVar4, gSaveBlock3Ptr->dexNavChain, STR_CONV_MODE_LEFT_ALIGN, 3);
        Print(FONT_NORMAL, 185, 75, P_ACCENT, P_SHADOW, gStringVar4);

        Plate(PANEL_X, 96, 46, FALSE, PANEL_RIGHT, 4);
        ChanceRow(0, gKDexNavText_HiddenAbility, hidden != ABILITY_NONE ? sAbilityChance[band] : 0);
        if (!CaughtIn(species, environment))
            Print(GetFontIdToFit(gKDexNavText_CatchToSee, FONT_SMALL, 0, 98), PANEL_X + 18, 107, P_UNSEEN, P_NONE, gKDexNavText_CatchToSee);
        else
        {
            name = (hidden != ABILITY_NONE) ? GetAbilityName(hidden) : gKDexNavText_NoAbility;
            Print(GetFontIdToFit(name, FONT_SMALL, 0, 98), PANEL_X + 18, 107, P_SOFT, P_SHADOW, name);
        }
        ChanceRow(2, gKDexNavText_EggMove, sMoveChance[band]);
        ChanceRow(3, gKDexNavText_PerfectIVs, sStarChance[band]);
    }

    // the picture: only made anew when the species changes
    if (pic != sDexNavUiDataPtr->picSpecies)
    {
        if (sDexNavUiDataPtr->picId != NO_PIC)
            FreeAndDestroyMonPicSprite(sDexNavUiDataPtr->picId);
        sDexNavUiDataPtr->picId = NO_PIC;
        if (pic != SPECIES_NONE)
        {
            sDexNavUiDataPtr->picId = CreateMonPicSprite(pic, FALSE, 0, TRUE, PIC_X, PIC_Y, PIC_PAL_SLOT, TAG_NONE);
            if (sDexNavUiDataPtr->picId != NO_PIC)
                gSprites[sDexNavUiDataPtr->picId].oam.priority = 0;
        }
        sDexNavUiDataPtr->picSpecies = pic;
    }
}

static void DrawBar(void)
{
    s32 right = KBAR_RIGHT;

    KuroniaFillRect(W0, P_BAR, 0, 145, DISPLAY_WIDTH, 15);
    KuroniaFillRect(W0, P_GOLD, 0, 144, DISPLAY_WIDTH, 1);
    right = KuroniaKeyRight(W0, right, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_B, gKKeyText_Back);
    if (sDexNavUiDataPtr->sectionCount == 0)
        return;
    if (!sDexNavUiDataPtr->entered)
    {
        KuroniaKeyRight(W0, right, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_A, gKDexNavText_Enter);
    }
    else if (DexNavGetSpecies() != SPECIES_NONE)
    {
        right = KuroniaKeyRight(W0, right, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_A, gKDexNavText_Search);
        KuroniaKeyRight(W0, right, 144 + KBAR_KEY_Y, &sKeyColors, gKKeyText_R, gKDexNavText_Register);
    }
}

// The whole window again: after every change.
static void DrawScreen(void)
{
    FillWindowPixelBuffer(W0, PIXEL_FILL(P_NONE));
    Print(FONT_SMALL, 6, 1, P_ACCENT, P_SHADOW, gKPauseText_DexNav);
    GetMapName(gStringVar3, GetCurrentRegionMapSectionId(), 0);
    PrintRight(FONT_SMALL, 234, 1, P_SOFT, P_SHADOW, gStringVar3);
    if (sDexNavUiDataPtr->sectionCount != 0)
    {
        sDexNavUiDataPtr->environment = sDexNavUiDataPtr->sections[sDexNavUiDataPtr->section];
        DrawTabs();
        DrawRows();
    }
    DrawPanel();
    DrawBar();
    CopyWindowToVram(W0, COPYWIN_GFX);
}

static void LoadIconSprites(void)
{
    u32 i;

    LoadMonIconPalettes();
    sDexNavUiDataPtr->silhouettePal = AllocSpritePalette(TAG_SILHOUETTE);
    if (sDexNavUiDataPtr->silhouettePal != 0xFF)
        FillPalette(KDEXNAV_SILHOUETTE, OBJ_PLTT_ID(sDexNavUiDataPtr->silhouettePal), PLTT_SIZE_4BPP);
    else
        sDexNavUiDataPtr->silhouettePal = 0;
    SetOamMatrix(ICON_MATRIX, 0x155, 0, 0, 0x155);      // three quarters of the size
    for (i = 0; i < ROWS; i++)
        sDexNavUiDataPtr->iconIds[i] = MAX_SPRITES;
    sDexNavUiDataPtr->picId = NO_PIC;
    sDexNavUiDataPtr->picSpecies = SPECIES_NONE;
}

#define tSpecies            data[2]
#define tEnvironment        data[3]

static bool8 DexNav_DoGfxSetup(void)
{
    u8 taskId;

    switch (gMain.state)
    {
    case 0:
        SetVBlankHBlankCallbacksToNull();
        ClearScheduledBgCopiesToVram();
        gMain.state++;
        break;
    case 1:
        ScanlineEffect_Stop();
        gMain.state++;
        break;
    case 2:
        FreeAllSpritePalettes();
        gMain.state++;
        break;
    case 3:
        ResetPaletteFade();
        ResetSpriteData();
        ResetTasks();
        gMain.state++;
        break;
    case 4:
        sDexNavUiDataPtr->picId = NO_PIC;
        if (DexNav_InitBgs())
        {
            sDexNavUiDataPtr->state = 0;
            gMain.state++;
        }
        else
        {
            DexNavFadeAndExit();
            return TRUE;
        }
        break;
    case 5:
        DexNav_LoadGraphics();
        gMain.state++;
        break;
    case 6:
        DexNav_InitWindows();
        sDexNavUiDataPtr->environment = ENCOUNTER_TYPE_LAND;
        gMain.state++;
        break;
    case 7:
        DexNavLoadEncounterData();
        gMain.state++;
        break;
    case 8:
        taskId = CreateTask(Task_DexNavWaitFadeIn, 0);
        gTasks[taskId].tSpecies = 0;
        gTasks[taskId].tEnvironment = sDexNavUiDataPtr->environment;
        gMain.state++;
        break;
    case 9:
        LoadIconSprites();
        gMain.state++;
        break;
    case 10:
        DrawScreen();
        gMain.state++;
        break;
    case 11:
        BlendPalettes(0xFFFFFFFF, 16, RGB_BLACK);
        gMain.state++;
        break;
    case 12:
        BeginNormalPaletteFade(0xFFFFFFFF, 0, 16, 0, RGB_BLACK);
        gMain.state++;
        break;
    default:
        SetVBlankCallback(DexNav_VBlankCB);
        SetMainCallback2(DexNav_MainCB);
        return TRUE;
    }

    return FALSE;
}

static void DexNav_RunSetup(void)
{
    while (!DexNav_DoGfxSetup()) {}
}

// Entry point for the dexnav GUI
static void DexNavGuiInit(MainCallback callback)
{
    assertf(DEXNAV_ENABLED, "DexNav was opened when DEXNAV_ENABLED config was disabled.\nCheck include/config/dexnav.h")
    {
        SetMainCallback2(callback);
        return;
    }

    if ((sDexNavUiDataPtr = AllocZeroed(sizeof(struct DexNavGUI))) == NULL)
    {
        SetMainCallback2(callback);
        return;
    }

    sDexNavUiDataPtr->state = 0;
    sDexNavUiDataPtr->savedCallback = callback;
    SetMainCallback2(DexNav_RunSetup);
}

void Task_OpenDexNavFromStartMenu(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        CleanupOverworldWindowsAndTilemaps();
        DexNavGuiInit(CB2_ReturnToFieldWithOpenMenu);
        DestroyTask(taskId);
    }
}

static void Task_DexNavWaitFadeIn(u8 taskId)
{
    if (!gPaletteFade.active)
        gTasks[taskId].func = Task_DexNavMain;
}

static void MoveCursor(s32 step)
{
    u32 environment = sDexNavUiDataPtr->environment, count;
    s32 cursor = sDexNavUiDataPtr->cursor[environment] + step, first = sDexNavUiDataPtr->first[environment];

    SectionSpecies(environment, &count);
    if (cursor < 0 || cursor >= (s32)count)
        return;
    if (cursor < first)
        first = cursor;
    else if (cursor >= first + ROWS)
        first = cursor - ROWS + 1;
    sDexNavUiDataPtr->cursor[environment] = cursor;
    sDexNavUiDataPtr->first[environment] = first;
    PlaySE(SE_RG_BAG_CURSOR);
    DrawScreen();
}

static void Task_DexNavMain(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    enum Species species;

    if (!sDexNavUiDataPtr->entered)
    {
        // choosing a tab
        if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_POKENAV_OFF);
            BeginNormalPaletteFade(0xFFFFFFFF, 0, 0, 16, RGB_BLACK);
            task->func = Task_DexNavFadeAndExit;
        }
        else if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT) && sDexNavUiDataPtr->sectionCount > 1)
        {
            u32 count = sDexNavUiDataPtr->sectionCount;

            sDexNavUiDataPtr->section = (sDexNavUiDataPtr->section + (JOY_NEW(DPAD_LEFT) ? count - 1 : 1)) % count;
            PlaySE(SE_RG_BAG_CURSOR);
            DrawScreen();
        }
        else if (JOY_NEW(A_BUTTON) && sDexNavUiDataPtr->sectionCount != 0)
        {
            sDexNavUiDataPtr->entered = TRUE;
            PlaySE(SE_SELECT);
            DrawScreen();
        }
        return;
    }

    // inside one
    if (JOY_NEW(B_BUTTON))
    {
        sDexNavUiDataPtr->entered = FALSE;
        PlaySE(SE_SELECT);
        DrawScreen();
    }
    else if (JOY_REPEAT(DPAD_UP))
    {
        MoveCursor(-1);
    }
    else if (JOY_REPEAT(DPAD_DOWN))
    {
        MoveCursor(1);
    }
    else if (JOY_NEW(R_BUTTON))
    {
        // check selection is valid. Play sound if invalid
        species = DexNavGetSpecies();

        if (species != SPECIES_NONE)
        {
            PlayCry_Script(species, 0);

            // create value to store in a var
            VarSet(DN_VAR_SPECIES, ((sDexNavUiDataPtr->environment << 14) | species));
            DrawScreen();
        }
        else
        {
            PlaySE(SE_FAILURE);
        }
    }
    else if (JOY_NEW(A_BUTTON))
    {
        species = DexNavGetSpecies();
        if (species == SPECIES_NONE)
        {
            PlaySE(SE_FAILURE);
        }
        else
        {
            gSpecialVar_0x8000 = species;
            gSpecialVar_0x8001 = sDexNavUiDataPtr->environment;
            gSpecialVar_0x8002 = (sDexNavUiDataPtr->environment == ENCOUNTER_TYPE_HIDDEN) ? TRUE : FALSE;
            PlaySE(SE_DEX_SEARCH);
            BeginNormalPaletteFade(0xFFFFFFFF, 0, 0, 16, RGB_BLACK);
            task->func = Task_DexNavExitAndSearch;
        }
    }
}

/////////////////////////
//// HIDDEN POKEMON /////
/////////////////////////
bool32 TryFindHiddenPokemon(void)
{
    u16 *stepPtr = GetVarPointer(DN_VAR_STEP_COUNTER);

    if (DEXNAV_ENABLED == 0
            || sDexNavSearchDataPtr == NULL
            || !FlagGet(DN_FLAG_DETECTOR_MODE)
            || FlagGet(DN_FLAG_SEARCHING)
            || GetFlashLevel() > 0)
    {
        if (stepPtr != NULL)
            (*stepPtr) = 0;
        return FALSE;
    }

    (*stepPtr)++;
    (*stepPtr) %= HIDDEN_MON_STEP_COUNT;
    if ((*stepPtr) == 0 && (Random() % 100 < HIDDEN_MON_SEARCH_RATE))
    {
        // hidden Pokémon
        u32 headerId = GetCurrentMapWildMonHeaderId();
        u8 index;
        enum Species species;
        enum EncounterType environment;

        if (headerId == HEADER_NONE)
            return FALSE;

        enum TimeOfDay timeOfDay = GetTimeOfDayForEncounters(headerId, WILD_AREA_HIDDEN);
        const struct WildPokemonInfo *hiddenMonsInfo = gWildMonHeaders[headerId].encounterTypes[timeOfDay].hiddenMonsInfo;
        bool8 isHiddenMon = FALSE;

        // while you can still technically find hidden Pokémon if there are not hidden-only Pokémon on a map,
        // this prevents any potential lagging on maps you dont want hidden Pokémon to appear on
        if (hiddenMonsInfo == NULL)
            return FALSE;

        // encounter rate signifies surfing (1) or land mons (0)!
        // again, for simplicity
        switch (hiddenMonsInfo->encounterRate)
        {
        case 0: // land
            // there are surely better ways to do this, but this allows greatest flexibility
            if (Random() % 100 < HIDDEN_MON_PROBABILTY)
            {
                index = ChooseHiddenMonIndex();
                if (index == 0xFF)
                    return FALSE;//no hidden info
                species = hiddenMonsInfo->wildPokemon[index].species;
                isHiddenMon = TRUE;
                environment = ENCOUNTER_TYPE_HIDDEN;
            }
            else
            {
                species = gWildMonHeaders[headerId].encounterTypes[timeOfDay].landMonsInfo->wildPokemon[ChooseWildMonIndex_Land()].species;
                environment = ENCOUNTER_TYPE_LAND;
            }
            break;
        case 1: // water
            if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))
            {
                if (Random() % 100 < HIDDEN_MON_PROBABILTY)
                {
                    index = ChooseHiddenMonIndex();
                    if (index == 0xFF)
                        return FALSE;//no hidden info
                    species = hiddenMonsInfo->wildPokemon[index].species;
                    isHiddenMon = TRUE;
                    environment = ENCOUNTER_TYPE_HIDDEN;
                }
                else
                {
                    species = gWildMonHeaders[headerId].encounterTypes[timeOfDay].waterMonsInfo->wildPokemon[ChooseWildMonIndex_Water()].species;
                    environment = ENCOUNTER_TYPE_WATER;

                }
            }
            else
            {
                // not surfing -> can't find hidden water mons
                return FALSE;
            }
            break;
        default:
            return FALSE;
        }

        if (species == SPECIES_NONE)
            return FALSE;

        sDexNavSearchDataPtr = AllocZeroed(sizeof(struct DexNavSearch));
        FlagSet(DN_FLAG_SEARCHING);
        // init search data
        sDexNavSearchDataPtr->isHiddenMon = isHiddenMon;
        sDexNavSearchDataPtr->species = species;
        sDexNavSearchDataPtr->hiddenSearch = TRUE;
        sDexNavSearchDataPtr->environment = environment;    // updated in DexNavTryGenerateMonLevel if hidden mon
        sDexNavSearchDataPtr->monLevel = DexNavTryGenerateMonLevel(species, environment);
        if (sDexNavSearchDataPtr->monLevel == MON_LEVEL_NONEXISTENT)
        {
            FREE_AND_SET_NULL(sDexNavSearchDataPtr);
            FlagClear(DN_FLAG_SEARCHING);
            return FALSE;
        }

        // find tile for hidden mon and start effect if possible
        if (!TryStartHiddenMonFieldEffect(sDexNavSearchDataPtr->environment, 8, 8, TRUE))
        {
            FREE_AND_SET_NULL(sDexNavSearchDataPtr);
            FlagClear(DN_FLAG_SEARCHING);
            return FALSE;
        }

        // exclamation mark over player
        gFieldEffectArguments[0] = gSaveBlock1Ptr->pos.x;
        gFieldEffectArguments[1] = gSaveBlock1Ptr->pos.y;
        gFieldEffectArguments[2] = gSprites[gPlayerAvatar.spriteId].subpriority - 1;
        gFieldEffectArguments[3] = 2;
        ObjectEventGetLocalIdAndMap(&gObjectEvents[gPlayerAvatar.objectEventId], &gFieldEffectArguments[0], &gFieldEffectArguments[1], &gFieldEffectArguments[2]);
        FieldEffectStart(FLDEFF_EXCLAMATION_MARK_ICON);

        PlayCry_Script(species, 0);
        SetUpDexNavSearch();
        HideMapNamePopUpWindow();
        ChangeBgY_ScreenOff(0, 0, 0);
        return FALSE;   // we dont actually want to enable the script context or the game will freeze
    }

    return FALSE;
}

static void DrawSearchIcon(void)
{
    struct CompressedSpriteSheet spriteSheet;

    spriteSheet.data = sHiddenSearchIconGfx;
    spriteSheet.size = 0x200;
    spriteSheet.tag = SELECTION_CURSOR_TAG;
    LoadCompressedSpriteSheet(&spriteSheet);
    sDexNavSearchDataPtr->iconSpriteId = CreateSprite(&sSearchIconSpriteTemplate, HUD_X + 20, GetSearchWindowY() + 6, 0);
}

// the initial hidden icon window ONLY shows search icon, ??? instead of name, and the search level (and pokeball icon if owned)
// if the player presses R or moves close enough, the full search window will be created
// this way, if the player is not interested in hidden Pokémon it will not be too intrusive
static void DrawHiddenSearchWindow(u8 width)
{
    static const u8 colors[3] = {H_NONE, H_WHITE, H_SHADOW}, soft[3] = {H_NONE, H_SOFT, H_SHADOW};
    u8 *end;

    AddSearchWindow(width);
    DrawSearchPlate(GetSetPokedexFlag(SpeciesToNationalPokedexNum(sDexNavSearchDataPtr->species), FLAG_GET_CAUGHT));
    AddTextPrinterParameterized3(sDexNavSearchDataPtr->windowId, FONT_SMALL, HUD_NAME_X, 0, colors, TEXT_SKIP_DRAW, sText_ThreeQmarks);

    end = StringCopy(gStringVar4, gKDexNavText_SearchLevel);
    *end++ = CHAR_SPACE;
    end = StringCopy(end, gKDexNavText_Lv);
    ConvertIntToDecimalStringN(end, sDexNavSearchDataPtr->searchLevel, STR_CONV_MODE_LEFT_ALIGN, 3);
    AddTextPrinterParameterized3(sDexNavSearchDataPtr->windowId, GetFontIdToFit(gStringVar4, FONT_SMALL, 0, width * 8 - HUD_NAME_X - 8), HUD_NAME_X, 12, soft, TEXT_SKIP_DRAW, gStringVar4);
    CopyWindowToVram(sDexNavSearchDataPtr->windowId, COPYWIN_FULL);
}

static void DexNavDrawHiddenIcons(void)
{
    DrawHiddenSearchWindow(14);
    DrawSearchIcon();

    if (sDexNavSearchDataPtr->isHiddenMon)
        sDexNavSearchDataPtr->exclamationSpriteId = CreateSprite(&sHiddenMonIconTemplate, HUD_X + 14 * 8 - 12, GetSearchWindowY() + 6, 0);
}

/////////////////////////
//// GENERAL UTILITY ////
/////////////////////////
u32 CalculateDexNavShinyRolls(void)
{
    u32 chainBonus, rndBonus;
    u8 chain = gSaveBlock3Ptr->dexNavChain;

    chainBonus = (chain >= 100) ? 10 : (chain >= 50) ? 5 : 0;
    rndBonus = (Random() % 100 < 4) ? 4 : 0;
    return chainBonus + rndBonus;
}

void TryIncrementSpeciesSearchLevel()
{
#if USE_DEXNAV_SEARCH_LEVELS == TRUE
    if (gMapHeader.regionMapSectionId != MAPSEC_BATTLE_FRONTIER && gSaveBlock3Ptr->dexNavSearchLevels[gDexNavSpecies] < 255)
        gSaveBlock3Ptr->dexNavSearchLevels[gDexNavSpecies]++;
#endif
}

void ResetDexNavSearch(void)
{
    gSaveBlock3Ptr->dexNavChain = 0;    //reset dex nav chaining on new map
    VarSet(DN_VAR_STEP_COUNTER, 0); //reset hidden Pokémon step counter
    if (FlagGet(DN_FLAG_SEARCHING))
        EndDexNavSearch();   //moving to new map ends dexnav search
}

void IncrementDexNavChain(void)
{
    if (gSaveBlock3Ptr->dexNavChain < DEXNAV_CHAIN_MAX)
        gSaveBlock3Ptr->dexNavChain++;
}
