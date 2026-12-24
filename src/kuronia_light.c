#include "global.h"
#include "kuronia_light.h"
#include "field_camera.h"
#include "field_weather.h"
#include "gpu_regs.h"
#include "main.h"
#include "overworld.h"
#include "palette.h"
#include "sprite.h"
#include "constants/rtc.h"
#include "constants/weather.h"

// The overworld's light.
//
// The shadows of clouds: sprites that are not drawn but mark an area of the screen (the "object window"). Inside
// it the screen's brightness is turned down, so the shadow falls on everything alike: the ground, the roofs and
// the tree tops, the people. The console has one strength of it for the whole screen and no soft edges, so the
// shadows' rim is a checkered pattern.
//
// The overworld keeps its window 0 over the whole screen and does nothing with it most of the time. While that
// is so, this takes its place: the registers on screen are written here at each vertical blank, and the game's
// own values (kept by gpu_regs.c) are left as they are, so the moment the game wants its windows or its blending
// for something (a flash, a fade, a weather, the map's name) this stands back and they are on screen again.

#define TAG_CLOUD_SHADOW    0xD7E0
#define CLOUDS              3
#define CLOUD_SPRITES       (CLOUDS * 2)
#define FIELD_W             448         // the clouds come round again after this many pixels
#define FIELD_H             288
#define CLOUD_DARK          4           // of 16, by day

static const u32 sCloudShadow_Gfx[] = INCGFX_U32("graphics/kuronia/cloud_shadow.png", ".4bpp");
static const struct SpriteSheet sCloudSheet = {sCloudShadow_Gfx, 64 * TILE_SIZE_4BPP, TAG_CLOUD_SHADOW};

static const struct OamData sCloudOam =
{
    .objMode = ST_OAM_OBJ_WINDOW,
    .shape = SPRITE_SHAPE(64x64),
    .size = SPRITE_SIZE(64x64),
    .priority = 3,
};

static void SpriteCB_CloudShadow(struct Sprite *sprite)
{
}

static const struct SpriteTemplate sCloudTemplate =
{
    .tileTag = TAG_CLOUD_SHADOW,
    .paletteTag = TAG_NONE,
    .oam = &sCloudOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_CloudShadow,
};

// where each cloud is in the field, and whether its picture is upside down
static const s16 sClouds[CLOUDS][3] = {{40, 30, FALSE}, {250, 150, TRUE}, {330, 20, FALSE}};

static EWRAM_DATA u8 sSprites[CLOUD_SPRITES] = {0};
static EWRAM_DATA bool8 sSpritesMade = FALSE;
static EWRAM_DATA bool8 sCloudsShown = FALSE;
EWRAM_DATA bool8 gKuroniaLightHidden = FALSE;     // the pause menu is up: its own sprites must not be shaded
static EWRAM_DATA bool8 sOnScreen = FALSE;      // the registers on screen are this file's
static EWRAM_DATA u32 sClock = 0;

static bool32 SpritesAreThere(void)
{
    u32 i;

    if (!sSpritesMade)
        return FALSE;
    for (i = 0; i < CLOUD_SPRITES; i++)
    {
        if (!gSprites[sSprites[i]].inUse || gSprites[sSprites[i]].callback != SpriteCB_CloudShadow)
            return FALSE;
    }
    return TRUE;
}

static void RemoveSprites(void)
{
    u32 i;

    if (sSpritesMade)
    {
        for (i = 0; i < CLOUD_SPRITES; i++)
        {
            if (gSprites[sSprites[i]].inUse && gSprites[sSprites[i]].callback == SpriteCB_CloudShadow)
                DestroySprite(&gSprites[sSprites[i]]);
        }
        FreeSpriteTilesByTag(TAG_CLOUD_SHADOW);
    }
    sSpritesMade = FALSE;
}

static bool32 MakeSprites(void)
{
    u32 i;

    if (IndexOfSpriteTileTag(TAG_CLOUD_SHADOW) == 0xFF && LoadSpriteSheet(&sCloudSheet) == 0)
        return FALSE;
    for (i = 0; i < CLOUD_SPRITES; i++)
    {
        u32 spriteId = CreateSprite(&sCloudTemplate, -64, -64, 0xFF);

        if (spriteId == MAX_SPRITES)
        {
            while (i-- > 0)
                DestroySprite(&gSprites[sSprites[i]]);
            return FALSE;
        }
        sSprites[i] = spriteId;
        gSprites[spriteId].oam.objMode = ST_OAM_OBJ_WINDOW;
    }
    sSpritesMade = TRUE;
    return TRUE;
}

// How dark the shadows are: none at night, and they come and go with the light at dawn and at dusk.
static u32 CloudDarkness(void)
{
    u32 night = 0, nightColor = gTimeOfDayBlend[TIME_NIGHT].blendColor;

    if (gTimeBlend.startBlend.blendColor == nightColor)
        night += gTimeBlend.weight;
    if (gTimeBlend.endBlend.blendColor == nightColor)
        night += 256 - gTimeBlend.weight;
    return (CLOUD_DARK * (256 - night) + 128) / 256;
}

// Clouds cast shadows out of doors, by day, when the sky is clear.
static bool32 CloudsBelong(void)
{
    u32 weather = GetCurrentWeather();

    return !gKuroniaLightHidden
        && IsMapTypeOutdoors(gMapHeader.mapType)
        && (weather == WEATHER_NONE || weather == WEATHER_SUNNY)
        && CloudDarkness() != 0;
}

void KuroniaLight_Update(void)
{
    u32 i;

    sClock++;
    if (!CloudsBelong())
    {
        RemoveSprites();
        sCloudsShown = FALSE;
        return;
    }
    if (!SpritesAreThere())
    {
        sSpritesMade = FALSE;       // the screen was set up again: the old ones are gone with it
        if (!MakeSprites())
        {
            sCloudsShown = FALSE;
            return;
        }
    }
    sCloudsShown = TRUE;
    for (i = 0; i < CLOUDS; i++)
    {
        // they lie on the ground: the camera's way is taken off, and their own slow drift added
        s32 x = (sClouds[i][0] + (s32)(sClock / 5) + (s16)gTotalCameraPixelOffsetX) % FIELD_W;
        s32 y = (sClouds[i][1] + (s32)(sClock / 14) + (s16)gTotalCameraPixelOffsetY) % FIELD_H;
        struct Sprite *left = &gSprites[sSprites[i * 2]], *right = &gSprites[sSprites[i * 2 + 1]];
        bool32 hidden;

        if (x < 0)
            x += FIELD_W;
        if (y < 0)
            y += FIELD_H;
        x -= 128;       // the field begins off the screen's left and top edge
        y -= 64;
        hidden = (x <= -128 || x >= DISPLAY_WIDTH || y <= -64 || y >= DISPLAY_HEIGHT);
        left->invisible = right->invisible = hidden;
        left->x = x + 32;
        right->x = x + 96;
        left->y = right->y = y + 32;
        left->oam.matrixNum = sClouds[i][2] ? ST_OAM_VFLIP : 0;
        right->oam.matrixNum = ST_OAM_HFLIP | (sClouds[i][2] ? ST_OAM_VFLIP : 0);
    }
}

// The game is doing nothing of its own with the windows and the blending just now.
static bool32 GameLeavesThemAlone(void)
{
    u32 dispcnt = GetGpuReg(REG_OFFSET_DISPCNT);

    if ((dispcnt & DISPCNT_WIN0_ON) && (GetGpuReg(REG_OFFSET_WIN0H) != WIN_RANGE(0, 255) || GetGpuReg(REG_OFFSET_WIN0V) != WIN_RANGE(0, 255)))
        return FALSE;
    if (dispcnt & DISPCNT_OBJWIN_ON)
        return FALSE;
    if (GetGpuReg(REG_OFFSET_WININ) & WININ_WIN0_CLR)
        return FALSE;
    if ((GetGpuReg(REG_OFFSET_BLDCNT) & (BLDCNT_TGT1_ALL | BLDCNT_EFFECT_EFF_MASK)) != BLDCNT_EFFECT_BLEND)
        return FALSE;
    return TRUE;
}

void KuroniaLight_VBlank(void)
{
    u32 dispcnt, layers;

    if (!sCloudsShown || !GameLeavesThemAlone())
    {
        if (sOnScreen)      // the game's own values back on screen
        {
            REG_DISPCNT = GetGpuReg(REG_OFFSET_DISPCNT);
            REG_WINOUT = GetGpuReg(REG_OFFSET_WINOUT);
            REG_BLDCNT = GetGpuReg(REG_OFFSET_BLDCNT);
            REG_BLDY = GetGpuReg(REG_OFFSET_BLDY);
            sOnScreen = FALSE;
        }
        return;
    }

    // Window 0 covered the whole screen with its layers; with the windows off, "outside" is the whole screen.
    // Inside the shadows' window the same layers show, and the brightness control works.
    dispcnt = GetGpuReg(REG_OFFSET_DISPCNT);
    layers = (dispcnt & DISPCNT_WIN0_ON) ? (GetGpuReg(REG_OFFSET_WININ) & (WININ_WIN0_BG_ALL | WININ_WIN0_OBJ)) : (WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ);
    REG_DISPCNT = (dispcnt & ~(DISPCNT_WIN0_ON | DISPCNT_WIN1_ON)) | DISPCNT_OBJWIN_ON;
    REG_WINOUT = layers | (layers << 8) | WINOUT_WINOBJ_CLR;
    REG_BLDCNT = (GetGpuReg(REG_OFFSET_BLDCNT) & BLDCNT_TGT2_ALL)
               | BLDCNT_TGT1_BG1 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_BG3 | BLDCNT_TGT1_OBJ | BLDCNT_TGT1_BD | BLDCNT_EFFECT_DARKEN;
    REG_BLDY = CloudDarkness();
    sOnScreen = TRUE;
}
