#include "global.h"
#include "bg.h"
#include "decompress.h"
#include "event_data.h"
#include "field_effect.h"
#include "gpu_regs.h"
#include "kuronia_gfx.h"
#include "kuronia_region_map.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "overworld.h"
#include "palette.h"
#include "party_menu.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "trig.h"
#include "region_map.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/flags.h"
#include "constants/region_map_sections.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// A region's map as HeartGold and SoulSilver draw theirs. Three things, one over another:
//   the ground      a whole picture of 240x160 (terrain and its trees and mountains) cut in 256-color tiles: layer 2
//   the roads       routes of land and sea as one shape, with the green dots and blocks of the places of interest: layer 1, 16-color tiles
//   the towns       sprites: the sheet's block, red, or grey in the Fly map while the town has not been visited
// and, from the game's own map (src/region_map.c), which draws no picture of its own here: the grid of 28x15 squares
// and what each is, the cursor and the player's head. A strip above (what the screen is, the region) and the bar of
// every screen below (the place under the cursor, the keys) are layer 0.
//
// All of a region's data come from tools/kuronia/region_map/hgss_map.py <region> --rom.

enum { KMAP_TOWN_1X1, KMAP_TOWN_2X1, KMAP_TOWN_1X2, KMAP_TOWN_SHAPES };

struct KuroniaMapTown
{
    u8 x, y, shape;
    mapsec_u16_t mapSec;
    u16 visitedFlag;
};

#include "data/kuronia_region_map_hoenn.h"

static const u8 sTownGfx_1x1[] = INCGFX_U8("graphics/kuronia/region_map/town_1x1.png", ".4bpp");
static const u8 sTownGfx_2x1[] = INCGFX_U8("graphics/kuronia/region_map/town_2x1.png", ".4bpp");
static const u8 sTownGfx_1x2[] = INCGFX_U8("graphics/kuronia/region_map/town_1x2.png", ".4bpp");
static const u16 sTownPal[] = INCGFX_U16("graphics/kuronia/region_map/town_1x1.png", ".gbapal");

#define TAG_CURSOR      0
#define TAG_PLAYER_ICON 1
#define TAG_TOWN        2       // and the two after it, a shape each

#define PAL_ROADS   1
#define PAL_TEXT    15
#define GROUND_COLOR 64         // the ground's colors start at this palette entry

enum { C_NONE, C_WHITE, C_INK, C_BACK, C_LINE, C_GREY };
enum { WIN_TOP, WIN_BAR };

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 0},
    {.bg = 1, .charBaseIndex = 3, .mapBaseIndex = 30, .priority = 1},
    {.bg = 2, .charBaseIndex = 1, .mapBaseIndex = 28, .paletteMode = 1, .priority = 2},
};

static const struct WindowTemplate sWindows[] =
{
    [WIN_TOP] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 2, .paletteNum = PAL_TEXT, .baseBlock = 1},
    [WIN_BAR] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = PAL_TEXT, .baseBlock = 61},
    DUMMY_WIN_TEMPLATE
};

const u8 gKMapText_Map[] = _("Map");
const u8 gKMapText_Fly[] = _("Fly");

struct KuroniaMap
{
    struct RegionMap regionMap;
    MainCallback exitCallback;
    u8 state;
    bool8 fly;
    bool8 chose;
};

static EWRAM_DATA struct KuroniaMap *sMap = NULL;
EWRAM_DATA bool8 gKuroniaRegionMapOwnGfx = FALSE;

static void CB2_Init(void);
static void CB2_Run(void);

bool32 KuroniaRegionMap_Has(void)
{
    return GetRegionMapType(gMapHeader.regionMapSectionId) == REGION_MAP_HOENN;
}

static void Start(MainCallback exitCallback, bool32 fly)
{
    SetVBlankCallback(NULL);
    sMap = AllocZeroed(sizeof(*sMap));
    if (sMap == NULL)
    {
        SetMainCallback2(fly ? CB2_ReturnToPartyMenuFromFlyMap : exitCallback);
        return;
    }
    sMap->exitCallback = exitCallback;
    sMap->fly = fly;
    SetMainCallback2(CB2_Init);
}

void KuroniaRegionMap_Open(MainCallback exitCallback)
{
    Start(exitCallback, FALSE);
}

void KuroniaRegionMap_OpenFly(void)
{
    Start(NULL, TRUE);
}

static void VBlankCB(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static bool32 CanFlyThere(void)
{
    if (sMap->fly)
        return sMap->regionMap.mapSecType == MAPSECTYPE_CITY_CANFLY || sMap->regionMap.mapSecType == MAPSECTYPE_BATTLE_FRONTIER;
    return sMap->regionMap.mapSecType == MAPSECTYPE_CITY_CANFLY && FlagGet(OW_FLAG_POKE_RIDER)
        && Overworld_MapTypeAllowsTeleportAndFly(gMapHeader.mapType) == TRUE;
}

static void DrawTop(void)
{
    static const u8 sWhite[] = {C_NONE, C_WHITE, C_INK}, sGrey[] = {C_NONE, C_GREY, C_INK};
    const u8 *region = gText_Hoenn;

    KuroniaFillRect(WIN_TOP, C_BACK, 0, 0, 240, 15);
    KuroniaFillRect(WIN_TOP, C_LINE, 0, 15, 240, 1);
    AddTextPrinterParameterized3(WIN_TOP, FONT_NORMAL, 8, 0, sWhite, 0, sMap->fly ? gKMapText_Fly : gKMapText_Map);
    AddTextPrinterParameterized3(WIN_TOP, FONT_NORMAL, KBAR_RIGHT - GetStringWidth(FONT_NORMAL, region, 0), 0, sGrey, 0, region);
    PutWindowTilemap(WIN_TOP);
    CopyWindowToVram(WIN_TOP, COPYWIN_FULL);
}

// The bar: the place under the cursor at the left; at the right B, and before it what A (in the Fly map) or R does there.
static void DrawBar(void)
{
    static const struct KuroniaKeyColors sColors = {C_GREY, C_WHITE, C_NONE};
    static const u8 sWhite[] = {C_NONE, C_WHITE, C_INK};
    s32 right;

    KuroniaBar(WIN_BAR, C_BACK, C_LINE);
    if (sMap->regionMap.mapSecType != MAPSECTYPE_NONE)
        AddTextPrinterParameterized3(WIN_BAR, FONT_NORMAL, 8, 1, sWhite, 0, sMap->regionMap.mapSecName);
    right = KuroniaKeyRight(WIN_BAR, KBAR_RIGHT, KBAR_KEY_Y, &sColors, gKKeyText_B, gKKeyText_Back);
    if (CanFlyThere())
        KuroniaKeyRight(WIN_BAR, right, KBAR_KEY_Y, &sColors, sMap->fly ? gKKeyText_A : gKKeyText_R, gKMapText_Fly);
    PutWindowTilemap(WIN_BAR);
    CopyWindowToVram(WIN_BAR, COPYWIN_FULL);
}

static const struct OamData sTownOam[KMAP_TOWN_SHAPES] =
{
    [KMAP_TOWN_1X1] = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1},
    [KMAP_TOWN_2X1] = {.shape = SPRITE_SHAPE(32x16), .size = SPRITE_SIZE(32x16), .priority = 1},
    [KMAP_TOWN_1X2] = {.shape = SPRITE_SHAPE(16x32), .size = SPRITE_SIZE(16x32), .priority = 1},
};
// each sheet: the red block, then the grey one
static const union AnimCmd sTownAnim_Red[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd sTownAnim_Grey4[] = {ANIMCMD_FRAME(4, 1), ANIMCMD_END};
static const union AnimCmd sTownAnim_Grey8[] = {ANIMCMD_FRAME(8, 1), ANIMCMD_END};
static const union AnimCmd *const sTownAnims_Small[] = {sTownAnim_Red, sTownAnim_Grey4};
static const union AnimCmd *const sTownAnims_Wide[] = {sTownAnim_Red, sTownAnim_Grey8};

static void CreateTowns(void)
{
    static const struct SpriteSheet sSheets[] =
    {
        {sTownGfx_1x1, sizeof(sTownGfx_1x1), TAG_TOWN + KMAP_TOWN_1X1},
        {sTownGfx_2x1, sizeof(sTownGfx_2x1), TAG_TOWN + KMAP_TOWN_2X1},
        {sTownGfx_1x2, sizeof(sTownGfx_1x2), TAG_TOWN + KMAP_TOWN_1X2},
        {}
    };
    static const struct SpritePalette sPalette = {sTownPal, TAG_TOWN};
    static const u8 sHalf[KMAP_TOWN_SHAPES][2] = {{8, 8}, {16, 8}, {8, 16}};
    u32 i;

    LoadSpriteSheets(sSheets);
    LoadSpritePalette(&sPalette);
    for (i = 0; i < ARRAY_COUNT(sKMapHoenn_Towns); i++)
    {
        const struct KuroniaMapTown *town = &sKMapHoenn_Towns[i];
        struct SpriteTemplate template =
        {
            .tileTag = TAG_TOWN + town->shape,
            .paletteTag = TAG_TOWN,
            .oam = &sTownOam[town->shape],
            .anims = town->shape == KMAP_TOWN_1X1 ? sTownAnims_Small : sTownAnims_Wide,
            .images = NULL,
            .affineAnims = gDummySpriteAffineAnimTable,
            .callback = SpriteCallbackDummy,
        };
        // the block stands on the town's squares and two pixels around them; a square is 8x8, the first at (8, 16)
        u32 spriteId = CreateSprite(&template, 8 + town->x * 8 - 2 + sHalf[town->shape][0], 16 + town->y * 8 - 2 + sHalf[town->shape][1], 10);

        if (spriteId < MAX_SPRITES && sMap->fly && town->visitedFlag != 0 && !FlagGet(town->visitedFlag))
            StartSpriteAnim(&gSprites[spriteId], 1);
    }
}

static void CB2_Init(void)
{
    static const u16 sTextColors[] = {[C_WHITE] = RGB(31, 31, 31), [C_INK] = RGB(1, 1, 2), [C_BACK] = KBAR_BACK, [C_LINE] = KBAR_LINE, [C_GREY] = KBAR_GREY};

    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BG0HOFS, 0);
    SetGpuReg(REG_OFFSET_BG0VOFS, 0);
    SetGpuReg(REG_OFFSET_BG1HOFS, 0);
    SetGpuReg(REG_OFFSET_BG1VOFS, 0);
    SetGpuReg(REG_OFFSET_BG2HOFS, 0);
    SetGpuReg(REG_OFFSET_BG2VOFS, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    ScanlineEffect_Stop();
    ResetTasks();
    ResetPaletteFade();
    ResetSpriteData();
    FreeSpriteTileRanges();
    FreeAllSpritePalettes();
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    ClearScheduledBgCopiesToVram();

    // the ground and the roads, straight into their layers
    CpuFill16(0, (void *)BG_SCREEN_ADDR(28), 2 * BG_SCREEN_SIZE);
    CpuFill16(0, (void *)BG_SCREEN_ADDR(30), 2 * BG_SCREEN_SIZE);
    DecompressDataWithHeaderVram(sKMapHoenn_TerrainGfx, (void *)BG_CHAR_ADDR(1));
    CpuCopy16(sKMapHoenn_TerrainMap, (void *)BG_SCREEN_ADDR(28), sizeof(sKMapHoenn_TerrainMap));
    LoadPalette(sKMapHoenn_TerrainPal, GROUND_COLOR, sizeof(sKMapHoenn_TerrainPal));
    DecompressDataWithHeaderVram(sKMapHoenn_RoadsGfx, (void *)BG_CHAR_ADDR(3));
    CpuCopy16(sKMapHoenn_RoadsMap, (void *)BG_SCREEN_ADDR(30), sizeof(sKMapHoenn_RoadsMap));
    LoadPalette(sKMapHoenn_RoadsPal, BG_PLTT_ID(PAL_ROADS), PLTT_SIZE_4BPP);
    LoadPalette(sTextColors, BG_PLTT_ID(PAL_TEXT), sizeof(sTextColors));

    // the game's map gives the grid, the cursor and the player's head, and no picture
    gKuroniaRegionMapOwnGfx = TRUE;
    InitRegionMapData(&sMap->regionMap, &sBgTemplates[2], FALSE);
    while (LoadRegionMapGfx())
        ;
    gKuroniaRegionMapOwnGfx = FALSE;
    CreateRegionMapCursor(TAG_CURSOR, TAG_CURSOR);
    CreateRegionMapPlayerIcon(TAG_PLAYER_ICON, TAG_PLAYER_ICON);
    if (sMap->regionMap.cursorSprite != NULL)
        sMap->regionMap.cursorSprite->oam.priority = 0;
    if (sMap->regionMap.playerIconSprite != NULL)
    {
        sMap->regionMap.playerIconSprite->oam.priority = 0;
        sMap->regionMap.playerIconSprite->subpriority = 1;
    }
    CreateTowns();
    DrawTop();
    DrawBar();
    CopyBgTilemapBufferToVram(0);

    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    ShowBg(1);
    ShowBg(2);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB);
    sMap->state = 0;
    SetMainCallback2(CB2_Run);
}

static void Leave(bool32 chose)
{
    PlaySE(SE_SELECT);
    sMap->chose = chose;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    sMap->state = 2;
}

static void CB2_Run(void)
{
    switch (sMap->state)
    {
    case 0:
        if (!gPaletteFade.active)
            sMap->state = 1;
        break;
    case 1:
        switch (DoRegionMapInputCallback())
        {
        case MAP_INPUT_MOVE_END:
            DrawBar();
            break;
        case MAP_INPUT_A_BUTTON:
            if (!sMap->fly)
                Leave(FALSE);
            else if (CanFlyThere())
                Leave(TRUE);
            break;
        case MAP_INPUT_B_BUTTON:
            Leave(FALSE);
            break;
        case MAP_INPUT_R_BUTTON:
            if (!sMap->fly && CanFlyThere())
                Leave(TRUE);
            break;
        default:
            break;
        }
        break;
    case 2:
        if (!gPaletteFade.active)
        {
            MainCallback exitCallback = sMap->exitCallback;
            bool32 fly = sMap->fly, chose = sMap->chose;

            FreeRegionMapIconResources();
            if (chose)
            {
                SetFlyDestination(&sMap->regionMap);
                if (!fly)
                    gSkipShowMonAnim = TRUE;
            }
            FreeAllWindowBuffers();
            Free(sMap);
            sMap = NULL;
            if (chose)
                ReturnToFieldFromFlyMapSelect();
            else
                SetMainCallback2(fly ? CB2_ReturnToPartyMenuFromFlyMap : exitCallback);
            return;
        }
        break;
    }
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
    DoScheduledBgTilemapCopiesToVram();
}

// ---- The Pokédex's area page over this map (called by src/pokedex_area_screen.c) ----
//
// Video memory, beside what the Pokédex keeps in blocks 0 and 1: the whole map's 256-color tiles from block 2 on (at most 448: 0x8000 to 0xEFFF),
// and after them, as 16-color tiles 384 and 385 of block 3, a clear tile and the dark one. Palettes: the map from entry 112 (7 to 9), the dark 10, the bar's text 11.

#define DEX_MAP_BG      3
#define DEX_DARK_BG     2
#define DEX_BAR_BG      1
#define DEX_TILE_CLEAR  384
#define DEX_PAL_DARK    10
#define DEX_PAL_TEXT    11
#define DEX_MAP_COLOR   112
#define DEX_MAX_SPRITES 66
#define TAG_DEX_SPOT    0x4B10

static const u8 sDexSpotGfx[] = INCGFX_U8("graphics/kuronia/region_map/dex_spot.png", ".4bpp");
static const u16 sDexSpotPal[] = INCGFX_U16("graphics/kuronia/region_map/dex_spot.png", ".gbapal");
const u8 gKMapText_AreaUnknown[] = _("Area unknown");

static EWRAM_DATA u8 sDexSprites[DEX_MAX_SPRITES] = {0};
static EWRAM_DATA u8 sDexNumSprites = 0;
static EWRAM_DATA u8 sDexIcon = 0;
static EWRAM_DATA u8 sDexWindow = 0;
static EWRAM_DATA u8 sDexTimer = 0;

void KuroniaRegionMap_DexLoad(const u16 *lit)
{
    // the bar as the Pokédex's other pages have it (src/kuronia_dex_pages.c): near-black, a gold line, soft grey keys
    static const u16 sTextColors[] = {[C_WHITE] = RGB(30, 30, 30), [C_INK] = RGB(2, 1, 1), [C_BACK] = RGB(2, 2, 2), [C_LINE] = RGB(27, 21, 8), [C_GREY] = RGB(24, 24, 25)};
    u32 i;

    SetBgAttribute(DEX_MAP_BG, BG_ATTR_CHARBASEINDEX, 2);
    SetBgAttribute(DEX_MAP_BG, BG_ATTR_PALETTEMODE, 1);
    SetBgAttribute(DEX_MAP_BG, BG_ATTR_METRIC, 0);
    ChangeBgX(DEX_MAP_BG, 0, BG_COORD_SET);
    ChangeBgY(DEX_MAP_BG, 0, BG_COORD_SET);
    DecompressDataWithHeaderVram(sKMapHoenn_DexGfx, (void *)BG_CHAR_ADDR(2));
    CpuFill32(0, (void *)(BG_CHAR_ADDR(3) + DEX_TILE_CLEAR * TILE_SIZE_4BPP), TILE_SIZE_4BPP);
    CpuFill32(0x11111111, (void *)(BG_CHAR_ADDR(3) + (DEX_TILE_CLEAR + 1) * TILE_SIZE_4BPP), TILE_SIZE_4BPP);
    SetBgAttribute(DEX_DARK_BG, BG_ATTR_CHARBASEINDEX, 3);
    ChangeBgX(DEX_DARK_BG, 0, BG_COORD_SET);
    ChangeBgY(DEX_DARK_BG, 0, BG_COORD_SET);
    // straight into the two layers' maps (15 and 14, as the Pokédex set them)
    CpuFill16(0, (void *)BG_SCREEN_ADDR(15), BG_SCREEN_SIZE);
    CpuCopy16(sKMapHoenn_DexMap, (void *)BG_SCREEN_ADDR(15), sizeof(sKMapHoenn_DexMap));
    for (i = 0; i < BG_SCREEN_SIZE / 2; i++)
        ((u16 *)BG_SCREEN_ADDR(14))[i] = (DEX_PAL_DARK << 12) | (DEX_TILE_CLEAR + (lit != NULL && i < 32 * 20 && !lit[i]));
    // the page fades in from black: the colors go to the buffer the fade reads
    CpuCopy16(sKMapHoenn_DexPal, &gPlttBufferUnfaded[DEX_MAP_COLOR], sizeof(sKMapHoenn_DexPal));
    gPlttBufferUnfaded[BG_PLTT_ID(DEX_PAL_DARK) + 1] = RGB(1, 2, 6);
    CpuCopy16(sTextColors, &gPlttBufferUnfaded[BG_PLTT_ID(DEX_PAL_TEXT)], sizeof(sTextColors));
    sDexNumSprites = 0;
    sDexIcon = MAX_SPRITES;
    sDexWindow = WINDOW_NONE;
    sDexTimer = 0;
    // inside a disc (a sprite that is a window) the dark layer is not drawn
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_ALL | WINOUT_WINOBJ_BG0 | WINOUT_WINOBJ_BG1 | WINOUT_WINOBJ_BG3 | WINOUT_WINOBJ_OBJ | WINOUT_WINOBJ_CLR);
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_OBJWIN_ON);
}

void KuroniaRegionMap_DexSpot(s32 x, s32 y)
{
    static const struct OamData sOam = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
    static const union AnimCmd sAnim_Disc[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
    static const union AnimCmd sAnim_Ring[] = {ANIMCMD_FRAME(4, 1), ANIMCMD_END};
    static const union AnimCmd *const sAnims[] = {sAnim_Disc, sAnim_Ring};
    static const struct SpriteSheet sSheet = {sDexSpotGfx, sizeof(sDexSpotGfx), TAG_DEX_SPOT};
    static const struct SpritePalette sPalette = {sDexSpotPal, TAG_DEX_SPOT};
    static const struct SpriteTemplate sTemplate =
    {
        .tileTag = TAG_DEX_SPOT, .paletteTag = TAG_DEX_SPOT, .oam = &sOam, .anims = sAnims,
        .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
    };
    u32 i, spriteId;

    if (GetSpriteTileStartByTag(TAG_DEX_SPOT) == 0xFFFF)
    {
        LoadSpriteSheet(&sSheet);
        LoadSpritePalette(&sPalette);
    }
    for (i = 0; i < 2 && sDexNumSprites < DEX_MAX_SPRITES - 1; i++)
    {
        spriteId = CreateSprite(&sTemplate, x, y, 20);
        if (spriteId >= MAX_SPRITES)
            break;
        StartSpriteAnim(&gSprites[spriteId], i);
        if (i == 0)
            gSprites[spriteId].oam.objMode = ST_OAM_OBJ_WINDOW;
        sDexSprites[sDexNumSprites++] = spriteId;
    }
}

// The bar of every screen: at the left the species' icon, standing on it, and its name; at the right, B.
void KuroniaRegionMap_DexBar(u32 species, bool32 nowhere)
{
    static const struct WindowTemplate sWindow = {.bg = DEX_BAR_BG, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = DEX_PAL_TEXT, .baseBlock = 0x240};
    static const struct KuroniaKeyColors sColors = {C_GREY, C_WHITE, C_NONE};
    static const u8 sWhite[] = {C_NONE, C_WHITE, C_INK}, sGrey[] = {C_NONE, C_GREY, C_INK};
    const u8 *name = GetSpeciesName(species);

    sDexWindow = AddWindow(&sWindow);
    if (sDexWindow != WINDOW_NONE)
    {
        KuroniaBar(sDexWindow, C_BACK, C_LINE);
        s32 right = KuroniaKeyRight(sDexWindow, KBAR_RIGHT, KBAR_KEY_Y, &sColors, gKKeyText_B, gKKeyText_Back);
        s32 x = 38 + GetStringWidth(FONT_NORMAL, name, 0) + 10;

        AddTextPrinterParameterized3(sDexWindow, FONT_NORMAL, 38, 1, sWhite, 0, name);
        if (nowhere)    // after a long name, in a narrower letter so that it stops short of the key
            AddTextPrinterParameterized3(sDexWindow, GetFontIdToFit(gKMapText_AreaUnknown, FONT_NORMAL, 0, right - x), x, 1, sGrey, 0, gKMapText_AreaUnknown);
        PutWindowTilemap(sDexWindow);
        CopyWindowToVram(sDexWindow, COPYWIN_FULL);
    }
    LoadMonIconPalette(species);
    sDexIcon = CreateMonIcon(species, SpriteCB_MonIcon, 20, 144, 0, 0);
    if (sDexIcon < MAX_SPRITES)
        gSprites[sDexIcon].oam.priority = 0;
}

void KuroniaRegionMap_DexFrame(void)
{
    u32 dark = 7 + (gSineTable[sDexTimer] >> 7);       // 5 to 9 of 16

    sDexTimer += 2;
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG2 | BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_ALL);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(dark, 16 - dark));
}

void KuroniaRegionMap_DexClose(void)
{
    u32 i;

    for (i = 0; i < sDexNumSprites; i++)
        DestroySprite(&gSprites[sDexSprites[i]]);
    sDexNumSprites = 0;
    FreeSpriteTilesByTag(TAG_DEX_SPOT);
    FreeSpritePaletteByTag(TAG_DEX_SPOT);
    if (sDexIcon < MAX_SPRITES)
    {
        FreeMonIconPalettes();
        FreeAndDestroyMonIconSprite(&gSprites[sDexIcon]);
        sDexIcon = MAX_SPRITES;
    }
    if (sDexWindow != WINDOW_NONE)
    {
        FillWindowPixelBuffer(sDexWindow, PIXEL_FILL(0));
        ClearWindowTilemap(sDexWindow);
        CopyWindowToVram(sDexWindow, COPYWIN_FULL);
        RemoveWindow(sDexWindow);
        sDexWindow = WINDOW_NONE;
    }
    ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_OBJWIN_ON);
    SetGpuReg(REG_OFFSET_WINOUT, 0);
    // layer 2 back as the page leaves it for the Pokédex's other pages: on block 2, all of it the clear tile 0
    CpuFill16(0, (void *)BG_SCREEN_ADDR(14), BG_SCREEN_SIZE);
    CpuFill32(0, (void *)BG_CHAR_ADDR(2), TILE_SIZE_4BPP);
    SetBgAttribute(DEX_DARK_BG, BG_ATTR_CHARBASEINDEX, 2);
}
