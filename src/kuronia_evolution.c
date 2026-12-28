#include "global.h"
#include "kuronia_evolution.h"
#include "kuronia_dialog.h"
#include "battle.h"
#include "bg.h"
#include "decompress.h"
#include "graphics.h"
#include "gpu_regs.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "task.h"
#include "trig.h"
#include "util.h"
#include "sound.h"
#include "scanline_effect.h"
#include "constants/songs.h"
#include "window.h"
#include "battle_message.h"
#include "constants/rgb.h"
#include "data/kuronia_evolution.h"

// See the header, and tools/kuronia/evolution_screen.py for the picture and its three palettes.

#define BAND_TILE   0x3E0       // after the last tile the battle's windows use (0x3DC), in the layer of the texts
#define BAND_ROW    15          // the band's upper line; the layer is 8 px up, so the band is where the map has it
#define FLECK_TILE_A   0x1EB     // in the block of the two layers of flecks: after the band's tiles (the texts' layer reaches here as 0x3EB)
#define FLECK_TILE_B   (0x200 + KEVO_ROOM_TILES)    // and after the room's tiles, which begin at 0x200 here
#define FLECK_PALETTE  10
#define TAG_SPARKLE 1001        // evolution_graphics.c

static const u32 sRoom_Gfx[] = INCGFX_U32("graphics/kuronia/evolution/room.png", ".4bpp");
static const u32 sRoom_Map[] = INCBIN_U32("graphics/kuronia/evolution/room.bin");
static const u32 sFlecks_Gfx[] = INCGFX_U32("graphics/kuronia/evolution/flecks.png", ".4bpp");
static const u16 sFlecks_Pal[] = INCGFX_U16("graphics/kuronia/evolution/flecks.pal", ".gbapal");

static EWRAM_DATA u8 sFlecksLevel = 0;
static EWRAM_DATA u8 sFlecksLight = 0;

static void LoadBand(void)
{
    static const u16 sInk[] = {RGB(1, 1, 2)};
    ALIGNED(4) u8 tiles[11 * TILE_SIZE_4BPP];
    u32 i;

    // The band's tiles are black in color 1 with its line in 2; the battle's texts are white in 1 on 15.
    for (i = 0; i < sizeof(tiles); i++)
    {
        u32 lo = gMessageBox_Gfx[i] & 0xF, hi = gMessageBox_Gfx[i] >> 4;

        lo = lo == 1 ? 15 : lo == 2 ? 1 : lo;
        hi = hi == 1 ? 15 : hi == 2 ? 1 : hi;
        tiles[i] = lo | hi << 4;
    }
    CpuCopy16(tiles, (void *)(BG_CHAR_ADDR(0) + BAND_TILE * TILE_SIZE_4BPP), sizeof(tiles));
    LoadPalette(sInk, BG_PLTT_ID(0) + 15, sizeof(sInk));

    FillBgTilemapBufferRect(0, 0, 0, 0, 30, BAND_ROW, 0);
    FillBgTilemapBufferRect(0, BAND_TILE + 1, 0, BAND_ROW, 1, 1, 0);
    FillBgTilemapBufferRect(0, BAND_TILE + 3, 1, BAND_ROW, 1, 1, 0);
    FillBgTilemapBufferRect(0, BAND_TILE + 4, 2, BAND_ROW, 26, 1, 0);
    FillBgTilemapBufferRect(0, BAND_TILE + 5, 28, BAND_ROW, 1, 1, 0);
    FillBgTilemapBufferRect(0, BAND_TILE + 6, 29, BAND_ROW, 1, 1, 0);
    FillBgTilemapBufferRect(0, BAND_TILE + 7, 0, BAND_ROW + 1, 1, 4, 0);
    FillBgTilemapBufferRect(0, BAND_TILE + 9, 1, BAND_ROW + 1, 28, 4, 0);
    FillBgTilemapBufferRect(0, BAND_TILE + 10, 29, BAND_ROW + 1, 1, 4, 0);
    FillBgTilemapBufferRect(0, BAND_TILE + 8, 0, BAND_ROW + 5, 30, 1, 0);
    FillWindowPixelBuffer(B_WIN_MSG, PIXEL_FILL(0xF));     // until the first text, the window showed the tiles it lies on
    CopyWindowToVram(B_WIN_MSG, COPYWIN_GFX);
    CopyBgTilemapBufferToVram(0);
    gBattle_BG0_Y = 8;
}

static EWRAM_DATA u8 sNow = KEVO_DIM;
static void Task_Glow(u8 taskId);
static void LoadFlecks(void);

void KuroniaEvo_Load(u32 set)
{
    u32 index;

    CpuCopy16(sRoom_Gfx, (void *)BG_CHAR_ADDR(2), sizeof(sRoom_Gfx));
    CpuCopy16(sRoom_Map, (void *)BG_SCREEN_ADDR(26), sizeof(sRoom_Map));
    LoadPalette(sKEvoSets[set], BG_PLTT_ID(2), sizeof(sKEvoSets[0]));
    sNow = set;
    gBattle_BG3_X = 0;
    gBattle_BG3_Y = 0;
    LoadBand();

    // The scene's own sparkles, in the flecks' cyan
    index = IndexOfSpritePaletteTag(TAG_SPARKLE);
    if (index != 0xFF)
    {
        TintPalette_CustomTone(&gPlttBufferUnfaded[OBJ_PLTT_ID(index)], 16, 100, 300, 420);
        CpuCopy16(&gPlttBufferUnfaded[OBJ_PLTT_ID(index)], &gPlttBufferFaded[OBJ_PLTT_ID(index)], PLTT_SIZE_4BPP);
    }
    LoadFlecks();
    KuroniaEvo_Flecks(0);
}

void KuroniaEvo_Set(u32 set)
{
    u8 taskId = FindTaskIdByFunc(Task_Glow);

    if (taskId != TASK_NONE)
        DestroyTask(taskId);
    sNow = set;
    CpuCopy16(sKEvoSets[set], &gPlttBufferUnfaded[BG_PLTT_ID(2)], sizeof(sKEvoSets[0]));
}

#define tFrom   data[0]
#define tTo     data[1]
#define tStep   data[2]

// The room's colors between two sets: `w` of 16 of the way
static void Blend(u32 from, u32 to, u32 w)
{
    u32 i;

    for (i = 0; i < 48; i++)
    {
        u32 a = sKEvoSets[from][i], b = sKEvoSets[to][i], c = 0, shift;

        for (shift = 0; shift < 15; shift += 5)
        {
            s32 x = (a >> shift) & 31, y = (b >> shift) & 31;

            c |= (x + (y - x) * (s32)w / 16) << shift;
        }
        gPlttBufferUnfaded[BG_PLTT_ID(2) + i] = c;
        gPlttBufferFaded[BG_PLTT_ID(2) + i] = c;
    }
}

static void Task_Glow(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    u32 w = ++tStep / 2;

    Blend(tFrom, tTo, w);
    if (w >= 16)
        DestroyTask(taskId);
}

void KuroniaEvo_Glow(u32 set)
{
    u8 taskId = FindTaskIdByFunc(Task_Glow);

    if (taskId == TASK_NONE)
        taskId = CreateTask(Task_Glow, 4);
    gTasks[taskId].tFrom = sNow;
    gTasks[taskId].tTo = set;
    gTasks[taskId].tStep = 0;
    sNow = set;
}

// The flecks are two layers that scroll up at different speeds, not sprites: the scene's own sparkles need every sprite there is.
// Each layer repeats a piece of 32x32 in some of its cells; they are added to the room's light, so they come and go by how much is added.
static void PutFlecks(u32 screen, u32 tile, u32 seed, u32 oneIn)
{
    u16 *map = (u16 *)BG_SCREEN_ADDR(screen);
    u32 cell, i;

    CpuFill16(0, map, BG_SCREEN_SIZE);
    for (cell = 0; cell < 64; cell++)
    {
        seed = ISO_RANDOMIZE1(seed);
        if ((seed >> 16) % oneIn != 0)
            continue;
        for (i = 0; i < 16; i++)
        {
            u32 x = i % 4, y = i / 4, flip = (seed >> 20) & 3;

            map[((cell / 8) * 4 + y) * 32 + (cell % 8) * 4 + x] = (tile + ((flip & 2) ? 3 - y : y) * 4 + ((flip & 1) ? 3 - x : x)) | flip << 10 | FLECK_PALETTE << 12;
        }
    }
}

static void LoadFlecks(void)
{
    CpuCopy32(sFlecks_Gfx, (void *)(BG_CHAR_ADDR(1) + FLECK_TILE_A * TILE_SIZE_4BPP), 16 * TILE_SIZE_4BPP);
    CpuCopy32((const u8 *)sFlecks_Gfx + 16 * TILE_SIZE_4BPP, (void *)(BG_CHAR_ADDR(1) + FLECK_TILE_B * TILE_SIZE_4BPP), 16 * TILE_SIZE_4BPP);
    LoadPalette(sFlecks_Pal, BG_PLTT_ID(FLECK_PALETTE), PLTT_SIZE_4BPP);
    SetBgAttribute(1, BG_ATTR_SCREENSIZE, 0);
    SetBgAttribute(2, BG_ATTR_SCREENSIZE, 0);
    PutFlecks(GetBgAttribute(1, BG_ATTR_MAPBASEINDEX), FLECK_TILE_A, 0x1234, 5);
    PutFlecks(GetBgAttribute(2, BG_ATTR_MAPBASEINDEX), FLECK_TILE_B, 0x9876, 5);
}

// 0: none. 1: a few, slow. 2: many, fast.
void KuroniaEvo_Flecks(u32 level)
{
    sFlecksLevel = level;
    if (level == 0)
    {
        sFlecksLight = 0;
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG1_ON | DISPCNT_BG2_ON);
        return;
    }
    SetBgAttribute(1, BG_ATTR_PRIORITY, 2);
    SetBgAttribute(2, BG_ATTR_PRIORITY, 2);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG1 | BLDCNT_TGT1_BG2 | BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_BG3 | BLDCNT_TGT2_BD);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(sFlecksLight, 16));
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG1_ON | DISPCNT_BG2_ON);
}

void KuroniaEvo_Update(void)
{
    static EWRAM_DATA u16 sY1 = 0, sY2 = 0;
    u32 light = sFlecksLevel == 2 ? 12 : 7;

    KuroniaDialog_UpdateOn(0, BAND_TILE, 0, BAND_ROW + 1);
    if (sFlecksLevel == 0)
    {
        // the scene shows every layer when it begins
        if (GetGpuReg(REG_OFFSET_DISPCNT) & (DISPCNT_BG1_ON | DISPCNT_BG2_ON))
            ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG1_ON | DISPCNT_BG2_ON);
        return;
    }
    // While the shape changes the light beats, as the flecks hurry
    if (sFlecksLevel == 2 && sNow == KEVO_FULL && FindTaskIdByFunc(Task_Glow) == TASK_NONE && !gPaletteFade.active)
    {
        u32 t = (sY1 >> 5) & 31;

        Blend(KEVO_FULL, KEVO_PEAK, t < 16 ? t : 31 - t);
    }
    sY1 += sFlecksLevel == 2 ? 20 : 9;      // sixteenths of a pixel a frame
    sY2 += sFlecksLevel == 2 ? 31 : 14;
    gBattle_BG1_X = 0;
    gBattle_BG2_X = 24;
    gBattle_BG1_Y = sY1 >> 4;
    gBattle_BG2_Y = sY2 >> 4;
    if (sFlecksLight != light && (sY1 & 0x30) == 0)
    {
        sFlecksLight += sFlecksLight < light ? 1 : -1;
        SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(sFlecksLight, 16));
    }
}

void KuroniaEvo_VBlank(void)
{
    KuroniaDialog_VBlankOn(0, BAND_TILE, 0, BAND_ROW + 1);
}

// ---------------------------------------------------------------------------------------------------------------------------------------
// The change itself, after the captures of Omega Ruby and Alpha Sapphire (previews/menu/evolucion_roza_boceto.png): stars rise around the
// Pokemon while it turns to light; an egg of light grows from the pad over it, its aura turning; the light fills the screen, rings turning
// in it; the new Pokemon comes out pale and its color comes back.
//
// The egg is a sprite (the aura, stretched and turned) up to the size a sprite can have; past that the light is the screen itself made
// brighter inside a window whose sides are set line by line.

#define TAG_LIGHT    0xD7E0
#define TAG_AURA     0xD7E1
#define TAG_RING     0xD7E2
#define TAG_STREAK   0xD7E3
#define TAG_STAR     0xD7E4
#define AURA_MATRIX  28
#define RING_MATRIX  25         // and the two after
#define EGG_X        120
#define EGG_BOTTOM   100        // on the pad

static const u32 sAura_Gfx[] = INCGFX_U32("graphics/kuronia/evolution/aura.png", ".4bpp");
static const u32 sRing_Gfx[] = INCGFX_U32("graphics/kuronia/evolution/ring.png", ".4bpp");
static const u32 sStreak_Gfx[] = INCGFX_U32("graphics/kuronia/evolution/streak.png", ".4bpp");
static const u32 sStars_Gfx[] = INCGFX_U32("graphics/kuronia/evolution/stars.png", ".4bpp");
static const u16 sLight_Pal[] = INCGFX_U16("graphics/kuronia/evolution/light.pal", ".gbapal");

static EWRAM_DATA u8 sAuraSprite = 0;
static EWRAM_DATA u8 sRingSprites[3] = {0};

static void LoadLight(void)
{
    static const struct SpriteSheet sSheets[] = {{sAura_Gfx, sizeof(sAura_Gfx), TAG_AURA}, {sRing_Gfx, sizeof(sRing_Gfx), TAG_RING},
                                                 {sStreak_Gfx, sizeof(sStreak_Gfx), TAG_STREAK}, {sStars_Gfx, sizeof(sStars_Gfx), TAG_STAR}, {}};
    static const struct SpritePalette sPalette = {sLight_Pal, TAG_LIGHT};

    if (IndexOfSpritePaletteTag(TAG_LIGHT) != 0xFF)
        return;
    LoadSpriteSheets(sSheets);
    LoadSpritePalette(&sPalette);
}

static void SpriteCB_Star(struct Sprite *sprite)
{
    if (++sprite->data[0] > 27)
        DestroySprite(sprite);
    else
        sprite->y2 = -(sprite->data[0] >> 2);
}

static void Star(void)
{
    static const struct OamData sOam = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
    static const union AnimCmd sAnim[] = {ANIMCMD_FRAME(0, 6), ANIMCMD_FRAME(4, 10), ANIMCMD_FRAME(0, 12), ANIMCMD_END};
    static const union AnimCmd *const sAnims[] = {sAnim};
    static const struct SpriteTemplate sTemplate = {.tileTag = TAG_STAR, .paletteTag = TAG_LIGHT, .oam = &sOam, .anims = sAnims,
                                                    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCB_Star};
    u32 r = Random();

    CreateSprite(&sTemplate, EGG_X - 64 + r % 128, 22 + (r >> 8) % 76, 10);
}

static void SpriteCB_Streak(struct Sprite *sprite)
{
    sprite->x += sprite->data[0];
    sprite->y2 = (sprite->data[1] * ++sprite->data[2]) >> 3;
    if (sprite->data[2] > 22)
        DestroySprite(sprite);
}

static void Streak(bool32 flat)
{
    static const struct OamData sOam = {.shape = SPRITE_SHAPE(32x8), .size = SPRITE_SIZE(32x8), .priority = 1};
    static const struct SpriteTemplate sTemplate = {.tileTag = TAG_STREAK, .paletteTag = TAG_LIGHT, .oam = &sOam, .anims = gDummySpriteAnimTable,
                                                    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCB_Streak};
    u32 r = Random();
    bool32 left = r & 1;
    u8 id = CreateSprite(&sTemplate, left ? 250 : -10, 14 + (r >> 4) % 92, 12);

    if (id == MAX_SPRITES)
        return;
    gSprites[id].data[0] = left ? -11 : 11;
    gSprites[id].data[1] = flat ? 0 : (s16)((r >> 12) % 5) - 2;
    gSprites[id].hFlip = left;
}

// A sprite of 64x64 shown as an ellipse of the radii `rx` and `ry`, its picture turned by `angle`
static void Stretch(u32 matrix, u32 rx, u32 ry, u32 angle)
{
    s32 kx = 30 * 256 / max(rx, 4), ky = 30 * 256 / max(ry, 4), sin = Sin(angle & 0xFF, 256), cos = Cos(angle & 0xFF, 256);

    SetOamMatrix(matrix, (cos * kx) >> 8, (-sin * ky) >> 8, (sin * kx) >> 8, (cos * ky) >> 8);
}

static u8 BigSprite(u16 tag, u32 matrix, s32 y)
{
    static const struct OamData sOam = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
    struct SpriteTemplate template = {.tileTag = tag, .paletteTag = TAG_LIGHT, .oam = &sOam, .anims = gDummySpriteAnimTable,
                                      .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy};
    u8 id = CreateSprite(&template, EGG_X, y, 14);

    if (id != MAX_SPRITES)
    {
        gSprites[id].oam.affineMode = ST_OAM_AFFINE_DOUBLE;
        gSprites[id].oam.matrixNum = matrix;
        gSprites[id].affineAnimPaused = TRUE;
        CalcCenterToCornerVec(&gSprites[id], gSprites[id].oam.shape, gSprites[id].oam.size, ST_OAM_AFFINE_DOUBLE);
        gSprites[id].invisible = TRUE;
    }
    return id;
}

// The light of the screen itself: brighter inside an egg of the half width `rx`, from `top` down to `bottom`, its sides trembling
static void Window(s32 rx, s32 top, s32 bottom, u32 time)
{
    u16 *lines = gScanlineEffectRegBuffers[gScanlineEffect.srcBuffer];
    s32 cy = (top * 2 + bottom * 3) / 5, y;       // the widest part, lower than the middle: an egg

    for (y = 0; y < DISPLAY_HEIGHT; y++)
    {
        s32 dy = y - cy, ry = dy < 0 ? cy - top : bottom - cy, w = 0;

        if (ry > 0 && dy > -ry && dy < ry)
            w = rx * Sqrt((u32)(ry * ry - dy * dy) * 256) / (ry * 16) + Sin((y * 9 + time * 7) & 0xFF, 2);
        if (w <= 0)
            lines[y] = 0;
        else
            lines[y] = WIN_RANGE(max(EGG_X - w, 0), min(EGG_X + w, DISPLAY_WIDTH));
    }
}

static void LightOn(void)
{
    struct ScanlineEffectParams params = {&REG_WIN0H, SCANLINE_EFFECT_DMACNT_16BIT, 1};

    KuroniaEvo_Flecks(0);
    Window(0, 0, 0, 0);
    CpuCopy16(gScanlineEffectRegBuffers[gScanlineEffect.srcBuffer], gScanlineEffectRegBuffers[gScanlineEffect.srcBuffer ^ 1], DISPLAY_HEIGHT * 2);
    ScanlineEffect_SetParams(params);
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(0, DISPLAY_HEIGHT));
    SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG_ALL | WININ_WIN0_OBJ | WININ_WIN0_CLR);
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG1 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_BG3 | BLDCNT_TGT1_BD | BLDCNT_EFFECT_LIGHTEN);
    SetGpuReg(REG_OFFSET_BLDY, 16);
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
}

static void LightOff(void)
{
    ScanlineEffect_Stop();
    ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
}

#define tPre     data[0]
#define tPost    data[1]
#define tTime    data[2]
#define tPhase   data[3]
#define tAngle   data[4]
#define tStopped data[8]        // as the scene's own task has it: B was held

// The egg at `t` of 96: its half width, its top
static void Egg(s16 *data, u32 t)
{
    s32 e = Sin(t * 64 / 96, 256), rx = 4 + ((30 * e) >> 8), h = 10 + ((84 * e) >> 8);
    s32 beat = Sin((tTime * 9) & 0xFF, 2);

    tAngle += 3;
    if (sAuraSprite != MAX_SPRITES)
    {
        gSprites[sAuraSprite].invisible = FALSE;
        gSprites[sAuraSprite].y = EGG_BOTTOM - h / 2 + 2;
        Stretch(AURA_MATRIX, rx + 9 + beat, h / 2 + 9 + beat, tAngle);
    }
    Window(rx - 2, EGG_BOTTOM - h, EGG_BOTTOM, tTime);
}

static void Task_Wrap(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    tTime++;
    if (tStopped)
    {
        // back to how it was: the scene fades the Pokemon in from white by itself
        LightOff();
        if (sAuraSprite != MAX_SPRITES)
            DestroySprite(&gSprites[sAuraSprite]);
        sAuraSprite = MAX_SPRITES;
        gSprites[tPre].invisible = FALSE;
        DestroyTask(taskId);
        return;
    }
    switch (tPhase)
    {
    case 0:     // stars, and the Pokemon turns to light
        BlendPalette(OBJ_PLTT_ID(1), 16, min(tTime / 4, 16), RGB_WHITE);
        if (tTime % 9 == 1)
            Star();
        if (tTime == 1)
            PlaySE(SE_M_MEGA_KICK);
        if (tTime >= 80)
        {
            LightOn();
            sAuraSprite = BigSprite(TAG_AURA, AURA_MATRIX, EGG_BOTTOM);
            PlaySE(SE_M_BUBBLE_BEAM2);
            tTime = 0;
            tPhase++;
        }
        break;
    case 1:     // the egg grows over it
        Egg(data, tTime);
        if (tTime % 11 == 3)
            Streak(FALSE);
        if (tTime == 40)
            gSprites[tPre].invisible = TRUE;
        if (tTime >= 96)
        {
            tTime = 0;
            tPhase++;
        }
        break;
    case 2:     // and stays, beating, for a moment
        Egg(data, 96);
        if (tTime % 11 == 3)
            Streak(FALSE);
        if (tTime >= 40)
            DestroyTask(taskId);
        break;
    }
}

u8 KuroniaEvo_Wrap(u8 preSprite, u8 postSprite)
{
    u8 taskId = CreateTask(Task_Wrap, 0);

    LoadLight();
    sAuraSprite = MAX_SPRITES;
    gTasks[taskId].tPre = preSprite;
    gTasks[taskId].tPost = postSprite;
    return taskId;
}

static void Task_Burst(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    u32 i;

    tTime++;
    tAngle += 4;
    switch (tPhase)
    {
    case 0:     // the light fills the screen
    {
        s32 e = tTime * tTime, rx = 34 + (126 * e) / 1600, top = (EGG_BOTTOM - 94) - (90 * e) / 1600, bottom = EGG_BOTTOM + (120 * e) / 1600;

        Window(rx, top, bottom, tTime);
        if (sAuraSprite != MAX_SPRITES && tTime == 8)
        {
            DestroySprite(&gSprites[sAuraSprite]);
            sAuraSprite = MAX_SPRITES;
        }
        if (tTime == 1)
        {
            PlaySE(SE_M_PETAL_DANCE);
            for (i = 0; i < 3; i++)
                sRingSprites[i] = BigSprite(TAG_RING, RING_MATRIX + i, 66);
        }
        if (tTime % 7 == 2)
            Streak(FALSE);
        if (tTime >= 40)
        {
            // all of it is light now: the window is not needed, and the new Pokemon takes the place of the old one behind it
            ScanlineEffect_Stop();
            ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
            gSprites[tPre].invisible = TRUE;
            gSprites[tPost].invisible = FALSE;
            BlendPalette(OBJ_PLTT_ID(2), 16, 14, RGB_WHITE);
            KuroniaEvo_Set(KEVO_CALM);
            CpuCopy16(&gPlttBufferUnfaded[BG_PLTT_ID(2)], &gPlttBufferFaded[BG_PLTT_ID(2)], 3 * PLTT_SIZE_4BPP);
            tTime = 0;
            tPhase++;
        }
        break;
    }
    case 1:     // rings turn in the light
        if (tTime >= 34)
        {
            PlaySE(SE_SHINY);
            tTime = 0;
            tPhase++;
        }
        break;
    case 2:     // the light goes; the new Pokemon is there, pale
        SetGpuReg(REG_OFFSET_BLDY, 16 - min(tTime / 2, 16));
        if (tTime % 9 == 2)
            Streak(TRUE);
        if (tTime >= 32)
        {
            SetGpuReg(REG_OFFSET_BLDCNT, 0);
            KuroniaEvo_Flecks(1);
            tTime = 0;
            tPhase++;
        }
        break;
    case 3:     // its color comes back, with stars
        BlendPalette(OBJ_PLTT_ID(2), 16, 14 - min(tTime / 4, 14), RGB_WHITE);
        if (tTime % 9 == 2 && tTime < 50)
            Streak(TRUE);
        if (tTime % 8 == 1)
            Star();
        if (tTime >= 72)
            DestroyTask(taskId);
        break;
    }
    // the rings: three ellipses that turn, each its own way, and go as the light goes
    for (i = 0; i < 3; i++)
    {
        static const u8 sWide[] = {56, 40, 62}, sHigh[] = {22, 60, 34};
        static const s8 sTurn[] = {3, -2, 1};
        struct Sprite *ring = &gSprites[sRingSprites[i]];

        if (sRingSprites[i] == MAX_SPRITES)
            continue;
        if (tPhase >= 2 && (tPhase > 2 || tTime > 20))
        {
            DestroySprite(ring);
            sRingSprites[i] = MAX_SPRITES;
            continue;
        }
        ring->invisible = tPhase == 0 && tTime < 24;
        Stretch(RING_MATRIX + i, sWide[i], sHigh[i], 40 * i + tAngle * sTurn[i] / 2);
    }
}

u8 KuroniaEvo_Burst(u8 preSprite, u8 postSprite)
{
    u8 taskId = CreateTask(Task_Burst, 0);
    u32 i;

    for (i = 0; i < 3; i++)
        sRingSprites[i] = MAX_SPRITES;
    gTasks[taskId].tPre = preSprite;
    gTasks[taskId].tPost = postSprite;
    return taskId;
}
