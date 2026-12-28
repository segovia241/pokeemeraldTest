#include "global.h"
#include "kuronia_evolution.h"
#include "kuronia_dialog.h"
#include "battle.h"
#include "bg.h"
#include "main.h"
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
#include "pokemon.h"
#include "constants/battle.h"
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
static const u32 sAurora_Gfx[] = INCGFX_U32("graphics/kuronia/evolution/aurora.png", ".4bpp");
static const u32 sAurora_Map[] = INCBIN_U32("graphics/kuronia/evolution/aurora.bin");
#define AURORA_PALETTE 11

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
    sFlecksLight = 0;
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

// The first layer is the flecks; the second, the aurora (Noom, 28 Dec 2026: "el fondo de evolucion hay que hacerlo medio animado como auroras
// boreales"): a curtain of rays that drifts sideways while its light runs along it, which is its palette changing (Aurora()).
static void LoadFlecks(void)
{
    CpuCopy32(sFlecks_Gfx, (void *)(BG_CHAR_ADDR(1) + FLECK_TILE_A * TILE_SIZE_4BPP), 16 * TILE_SIZE_4BPP);
    CpuCopy32(sAurora_Gfx, (void *)(BG_CHAR_ADDR(1) + FLECK_TILE_B * TILE_SIZE_4BPP), KEVO_AURORA_TILES * TILE_SIZE_4BPP);
    LoadPalette(sFlecks_Pal, BG_PLTT_ID(FLECK_PALETTE), PLTT_SIZE_4BPP);
    SetBgAttribute(1, BG_ATTR_SCREENSIZE, 0);
    SetBgAttribute(2, BG_ATTR_SCREENSIZE, 0);
    PutFlecks(GetBgAttribute(1, BG_ATTR_MAPBASEINDEX), FLECK_TILE_A, 0x1234, 4);
    CpuCopy32(sAurora_Map, (void *)BG_SCREEN_ADDR(GetBgAttribute(2, BG_ATTR_MAPBASEINDEX)), BG_SCREEN_SIZE);
}

// Each of the aurora's fifteen colors is one of its three (violet, teal, green) at one of five moments of a slow beat
static void Aurora(u32 time)
{
    u32 zone, phase;

    for (zone = 0; zone < 3; zone++)
    {
        for (phase = 0; phase < 5; phase++)
        {
            s32 light = 13 + Sin((time + phase * 51) & 0xFF, 10);      // of 32
            u16 color = RGB(sKEvoAurora[zone][0] * light / 32, sKEvoAurora[zone][1] * light / 32, sKEvoAurora[zone][2] * light / 32);
            u32 index = BG_PLTT_ID(AURORA_PALETTE) + 1 + zone * 5 + phase;

            gPlttBufferUnfaded[index] = color;
            if (!gPaletteFade.active)
                gPlttBufferFaded[index] = color;
        }
    }
}

// 0: none. 1: a few, slow. 2: many, fast.
void KuroniaEvo_Flecks(u32 level)
{
    sFlecksLevel = level;
    SetBgAttribute(1, BG_ATTR_PRIORITY, 2);
    SetBgAttribute(2, BG_ATTR_PRIORITY, 2);
    // both are added to the room; and so is the wave of the change, a sprite, over whatever is under it
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG1 | BLDCNT_TGT1_BG2 | BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_ALL);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(sFlecksLight, 16));
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG2_ON);
    if (level == 0)
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG1_ON);
    else
        SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG1_ON);
}

void KuroniaEvo_Update(void)
{
    static EWRAM_DATA u16 sY1 = 0, sTime = 0, sDrift = 0;
    u32 light = sFlecksLevel == 2 ? 12 : sFlecksLevel == 1 ? 8 : 6;

    KuroniaDialog_UpdateOn(0, BAND_TILE, 0, BAND_ROW + 1);
    sTime++;
    // the scene shows every layer when it begins, and sets the mixing as the battle has it
    if (sFlecksLevel == 0 && (GetGpuReg(REG_OFFSET_DISPCNT) & DISPCNT_BG1_ON))
        KuroniaEvo_Flecks(0);
    // While the shape changes the light beats, as the flecks hurry
    if (sFlecksLevel == 2 && sNow == KEVO_FULL && FindTaskIdByFunc(Task_Glow) == TASK_NONE && !gPaletteFade.active)
    {
        u32 t = (sY1 >> 5) & 31;

        Blend(KEVO_FULL, KEVO_PEAK, t < 16 ? t : 31 - t);
    }
    sY1 += sFlecksLevel == 2 ? 20 : 9;      // sixteenths of a pixel a frame
    gBattle_BG1_X = 0;
    gBattle_BG1_Y = sY1 >> 4;
    sDrift += sFlecksLevel == 2 ? 8 : 3;      // sixteenths of a pixel a frame
    gBattle_BG2_X = sDrift >> 4;
    gBattle_BG2_Y = -6 + Sin((sTime / 2) & 0xFF, 3);
    Aurora(sTime * 3);
    if (sFlecksLight != light && (sTime & 3) == 0)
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
// The change itself (Noom, 28 Dec 2026, the third of previews/menu/evolucion_sprite_boceto.png: "no juega con el front sprite de la especie
// como hacen todas las generaciones"). The Pokemon's own picture is what changes: it turns to light, with an outline of light that follows
// its shape; waves of light go out from that shape; and it becomes the other one in stripes, line by line.
//
// One sheet of 64x64 holds the shape of light: the old picture's rows, then more and more of the new one's. The shape is a sprite of that
// sheet all in white; its outline, eight more of it a pixel or two aside in cyan, under it; a wave, one more, grown and added to the room.

#define TAG_LIGHT     0xD7E0
#define TAG_STAR      0xD7E4
#define TAG_SHAPE     0xD7E5
#define TAG_OUTLINE   0xD7E6
#define TAG_WAVE      0xD7E7
#define WAVE_MATRIX   28
#define SHAPE_X       120
#define SHAPE_Y       64
#define STRIPE        4          // the stripes' pitch, in lines

static const u32 sStars_Gfx[] = INCGFX_U32("graphics/kuronia/evolution/stars.png", ".4bpp");
static const u16 sLight_Pal[] = INCGFX_U16("graphics/kuronia/evolution/light.pal", ".gbapal");

static EWRAM_DATA u8 sShapeSprites[10] = {0};      // the shape, its outline's eight, the wave
static EWRAM_DATA u8 sWavePalette = 0;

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

    CreateSprite(&sTemplate, SHAPE_X - 64 + r % 128, 22 + (r >> 8) % 76, 2);
}

// The sheet of the shape: of every STRIPE lines, the first `lines` are the new picture's and the rest the old one's
static void Stripes(u32 lines)
{
    const u32 *old = (const u32 *)gMonSpritesGfxPtr->spritesGfx[B_POSITION_OPPONENT_LEFT];
    const u32 *new = (const u32 *)gMonSpritesGfxPtr->spritesGfx[B_POSITION_OPPONENT_RIGHT];
    u32 *dest = (u32 *)(OBJ_VRAM0 + GetSpriteTileStartByTag(TAG_SHAPE) * TILE_SIZE_4BPP);
    u32 i;

    for (i = 0; i < 64 * 8; i++)        // a word is a row of a tile
        dest[i] = (i % STRIPE) < lines ? new[i] : old[i];
}

static void LoadShape(void)
{
    static const struct OamData sOam = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
    static const struct SpriteSheet sStars = {sStars_Gfx, sizeof(sStars_Gfx), TAG_STAR};
    static const struct SpritePalette sLight = {sLight_Pal, TAG_LIGHT};
    static const s8 sAside[8][2] = {{2, 0}, {-2, 0}, {0, 2}, {0, -2}, {1, 1}, {1, -1}, {-1, 1}, {-1, -1}};
    struct SpriteSheet sheet = {gMonSpritesGfxPtr->spritesGfx[B_POSITION_OPPONENT_LEFT], 64 * TILE_SIZE_4BPP, TAG_SHAPE};
    struct SpriteTemplate template = {.tileTag = TAG_SHAPE, .paletteTag = TAG_SHAPE, .oam = &sOam, .anims = gDummySpriteAnimTable,
                                      .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy};
    u32 i, index;

    if (IndexOfSpritePaletteTag(TAG_LIGHT) == 0xFF)
    {
        LoadSpriteSheet(&sStars);
        LoadSpritePalette(&sLight);
    }
    LoadSpriteSheet(&sheet);
    index = AllocSpritePalette(TAG_SHAPE);
    FillPalette(RGB_WHITE, OBJ_PLTT_ID(index), PLTT_SIZE_4BPP);
    index = AllocSpritePalette(TAG_OUTLINE);
    FillPalette(RGB(14, 30, 31), OBJ_PLTT_ID(index), PLTT_SIZE_4BPP);
    sWavePalette = AllocSpritePalette(TAG_WAVE);
    FillPalette(RGB_BLACK, OBJ_PLTT_ID(sWavePalette), PLTT_SIZE_4BPP);

    sShapeSprites[0] = CreateSprite(&template, SHAPE_X, SHAPE_Y, 4);
    template.paletteTag = TAG_OUTLINE;
    for (i = 0; i < 8; i++)
        sShapeSprites[1 + i] = CreateSprite(&template, SHAPE_X + sAside[i][0], SHAPE_Y + sAside[i][1], 5);
    template.paletteTag = TAG_WAVE;
    sShapeSprites[9] = CreateSprite(&template, SHAPE_X, SHAPE_Y, 6);
    if (sShapeSprites[9] != MAX_SPRITES)
    {
        struct Sprite *wave = &gSprites[sShapeSprites[9]];

        wave->oam.affineMode = ST_OAM_AFFINE_DOUBLE;
        wave->oam.matrixNum = WAVE_MATRIX;
        wave->oam.objMode = ST_OAM_OBJ_BLEND;
        wave->affineAnimPaused = TRUE;
        CalcCenterToCornerVec(wave, wave->oam.shape, wave->oam.size, ST_OAM_AFFINE_DOUBLE);
        SetOamMatrix(WAVE_MATRIX, 0x100, 0, 0, 0x100);
    }
    for (i = 0; i < 10; i++)
    {
        if (sShapeSprites[i] != MAX_SPRITES)
            gSprites[sShapeSprites[i]].invisible = TRUE;
    }
}

static void ShowShape(bool32 shape, bool32 outline)
{
    u32 i;

    for (i = 0; i < 9; i++)
    {
        if (sShapeSprites[i] != MAX_SPRITES)
            gSprites[sShapeSprites[i]].invisible = i == 0 ? !shape : !outline;
    }
}

static void FreeShape(void)
{
    u32 i;

    for (i = 0; i < 10; i++)
    {
        if (sShapeSprites[i] != MAX_SPRITES)
            DestroySprite(&gSprites[sShapeSprites[i]]);
        sShapeSprites[i] = MAX_SPRITES;
    }
    FreeSpriteTilesByTag(TAG_SHAPE);
    FreeSpritePaletteByTag(TAG_SHAPE);
    FreeSpritePaletteByTag(TAG_OUTLINE);
    FreeSpritePaletteByTag(TAG_WAVE);
}

// A wave of light going out from the shape: `t` of 32. It is added to the room, so it goes as its color goes to black.
static void Wave(u32 t)
{
    struct Sprite *wave = &gSprites[sShapeSprites[9]];
    u32 scale = 0x100 + t * 5, fade = 31 - min(t, 31);
    u16 color = RGB(fade * 10 / 31, fade * 26 / 31, fade * 28 / 31);

    if (sShapeSprites[9] == MAX_SPRITES)
        return;
    wave->invisible = t >= 30;
    SetOamMatrix(WAVE_MATRIX, 0x10000 / scale, 0, 0, 0x10000 / scale);
    FillPalette(color, OBJ_PLTT_ID(sWavePalette), PLTT_SIZE_4BPP);
}

#define tPre     data[0]
#define tPost    data[1]
#define tTime    data[2]
#define tPhase   data[3]
#define tStopped data[8]        // as the scene's own task has it: B was held

static void Task_Wrap(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    tTime++;
    if (tStopped)
    {
        // back to how it was: the scene fades the Pokemon in from white by itself
        FreeShape();
        gSprites[tPre].invisible = FALSE;
        DestroyTask(taskId);
        return;
    }
    switch (tPhase)
    {
    case 0:     // stars, and the Pokemon turns to light
        BlendPalette(OBJ_PLTT_ID(1), 16, min(tTime / 3, 16), RGB_WHITE);
        if (tTime % 9 == 1)
            Star();
        if (tTime == 1)
            PlaySE(SE_M_MEGA_KICK);
        if (tTime >= 56)
        {
            // from here on it is the shape of light, with its outline
            gSprites[tPre].invisible = TRUE;
            ShowShape(TRUE, TRUE);
            tTime = 0;
            tPhase++;
        }
        break;
    case 1:     // waves go out from its shape, each sooner than the last
        Wave(tTime % 40);
        if (tTime % 40 == 1)
            PlaySE(SE_M_BUBBLE_BEAM2);
        if (tTime % 13 == 5)
            Star();
        if (tTime >= 120)
            DestroyTask(taskId);
        break;
    }
}

static void Task_Burst(u8 taskId);

// ---------------------------------------------------------------------------------------------------------------------------------------
// The sixth of that sheet, for Noom to see it moving (28 Dec 2026: "me habias propuesto la numero 6 de motas, quiero verlo"): the flecks
// of the room gather into the Pokemon, which turns to light as it takes them in; it bursts into flecks, and the new one is there.
// KEVO_STYLE chooses between the two.

#define KEVO_STYLE    2          // 2: Black 2 and White 2's pieces (below); 3: outline, waves and stripes; 6: flecks
#define TAG_FLECK     0xD7E8
#define FLECKS_MAX    26

static EWRAM_DATA u8 sFlecks = 0;       // how many there are now

#define sTime  data[0]
#define sFromX data[1]
#define sFromY data[2]
#define sLast  data[3]
#define sOut   data[4]

static void SpriteCB_Fleck(struct Sprite *sprite)
{
    s32 t = ++sprite->sTime, last = sprite->sLast, k = last - t, far;

    if (t >= last)
    {
        sFlecks--;
        DestroySprite(sprite);
        return;
    }
    // slow far from the Pokemon and fast by it, either way
    far = sprite->sOut ? 256 - k * k * 256 / (last * last) : k * k * 256 / (last * last);
    sprite->x2 = sprite->sFromX * far / 256;
    sprite->y2 = sprite->sFromY * far / 256;
    sprite->invisible = sprite->sOut && k < 8 && (t & 1);
}

// A fleck from `far` pixels away to somewhere inside the Pokemon, or from it that far out
static void Fleck(u32 far, u32 last, bool32 out)
{
    static const u32 sGfx[] = {0, 0x00011000, 0x00111100, 0x01111110, 0x01111110, 0x00111100, 0x00011000, 0,
                               0, 0, 0x00011000, 0x00111100, 0x00111100, 0x00011000, 0, 0};
    static const struct SpriteSheet sSheet = {sGfx, sizeof(sGfx), TAG_FLECK};
    static const struct OamData sOam = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
    static const union AnimCmd sBig[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
    static const union AnimCmd sSmall[] = {ANIMCMD_FRAME(1, 1), ANIMCMD_END};
    static const union AnimCmd *const sAnims[] = {sBig, sSmall};
    struct SpriteTemplate template = {.tileTag = TAG_FLECK, .paletteTag = TAG_OUTLINE, .oam = &sOam, .anims = sAnims,
                                      .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCB_Fleck};
    u32 r = Random(), angle = r & 0xFF;
    u8 id;

    if (sFlecks >= FLECKS_MAX)
        return;
    if (GetSpriteTileStartByTag(TAG_FLECK) == 0xFFFF)
        LoadSpriteSheet(&sSheet);
    if (r & 0x100)
        template.paletteTag = TAG_SHAPE;        // some white, some cyan
    id = CreateSprite(&template, SHAPE_X - 12 + (r >> 9) % 24, SHAPE_Y - 14 + (r >> 4) % 30, 1);
    if (id == MAX_SPRITES)
        return;
    sFlecks++;
    far += (r >> 12) % 24;
    gSprites[id].sFromX = Cos(angle, far);
    gSprites[id].sFromY = Sin(angle, far * 3 / 4);
    gSprites[id].sLast = last + (r >> 6) % 8;
    gSprites[id].sOut = out;
    StartSpriteAnim(&gSprites[id], (r >> 3) & 1);
    SpriteCB_Fleck(&gSprites[id]);
}

static void Task_Gather(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    tTime++;
    if (tStopped)
    {
        FreeShape();
        gSprites[tPre].invisible = FALSE;
        DestroyTask(taskId);
        return;
    }
    switch (tPhase)
    {
    case 0:     // they come from all over the room, more and more; it takes their light
        if (tTime == 1)
            PlaySE(SE_M_MEGA_KICK);
        if (tTime % (tTime < 50 ? 4 : 2) == 0)
            Fleck(70, 26, FALSE);
        if (tTime > 30)
            BlendPalette(OBJ_PLTT_ID(1), 16, min((tTime - 30) / 5, 16), RGB_WHITE);
        if (tTime >= 112)
        {
            gSprites[tPre].invisible = TRUE;
            ShowShape(TRUE, TRUE);
            tTime = 0;
            tPhase++;
        }
        break;
    case 1:     // all light: the last ones, from near, and it trembles
        Fleck(34, 14, FALSE);
        gSprites[sShapeSprites[0]].x2 = tTime > 30 && (tTime & 2) ? 1 : 0;
        if (tTime % 24 == 1)
            PlaySE(SE_M_BUBBLE_BEAM2);
        if (tTime >= 60)
        {
            gSprites[sShapeSprites[0]].x2 = 0;
            DestroyTask(taskId);
        }
        break;
    }
}

#define SHAPE_MATRIX 27
#define SMALL        60         // the ball of light it draws into, of 256

static void ShapeSize(u32 size)
{
    struct Sprite *shape = &gSprites[sShapeSprites[0]];

    if (sShapeSprites[0] == MAX_SPRITES)
        return;
    if (size >= 256)
    {
        shape->oam.affineMode = ST_OAM_AFFINE_OFF;
        return;
    }
    shape->oam.affineMode = ST_OAM_AFFINE_NORMAL;
    shape->oam.matrixNum = SHAPE_MATRIX;
    shape->affineAnimPaused = TRUE;
    SetOamMatrix(SHAPE_MATRIX, 0x10000 / size, 0, 0, 0x10000 / size);
}

// Noom, 28 Dec 2026: "pasa muy rapido de un front sprite a otro, es casi instantaneo y rompe misterio". So the shape of light draws into a
// small ball, which beats for a while taking flecks in, and what it is now is only seen as it grows again.
static void Task_Scatter(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    u32 i;

    tTime++;
    switch (tPhase)
    {
    case 0:     // it draws into a ball of light
        if (tTime == 1)
        {
            PlaySE(SE_M_PETAL_DANCE);
            ShowShape(TRUE, FALSE);
        }
        ShapeSize(256 - (256 - SMALL) * tTime / 48);
        if (tTime % 3 == 0)
            Fleck(30, 14, FALSE);
        if (tTime >= 48)
        {
            Stripes(STRIPE);        // unseen: from here on it is the new one's shape
            tTime = 0;
            tPhase++;
        }
        break;
    case 1:     // the ball beats, faster and faster
        ShapeSize(SMALL + Sin(tTime * (tTime < 60 ? 8 : 16), 10));
        if (tTime % 2 == 0)
            Fleck(44, 16, FALSE);
        if (tTime % 32 == 1)
            PlaySE(SE_M_BUBBLE_BEAM2);
        if (tTime == 70)
            KuroniaEvo_Glow(KEVO_PEAK);
        if (tTime >= 96)
        {
            tTime = 0;
            tPhase++;
        }
        break;
    case 2:     // it grows into the new shape
        ShapeSize(SMALL + (256 - SMALL) * tTime / 56);
        if (tTime >= 56)
        {
            ShapeSize(256);
            ShowShape(TRUE, TRUE);
            PlaySE(SE_SHINY);
            sFlecks = 0;        // those still coming are near their end
            for (i = 0; i < FLECKS_MAX - 4; i++)
                Fleck(48 + (i & 3) * 14, 34, TRUE);
            tTime = 0;
            tPhase++;
        }
        break;
    case 3:     // the new shape, in light: it bursts into flecks
        Wave(tTime);
        if (tTime % 5 == 0)
            Fleck(40, 24, TRUE);
        if (tTime >= 64)
        {
            BlendPalette(OBJ_PLTT_ID(2), 16, 16, RGB_WHITE);
            gSprites[tPost].oam.priority = 1;
            gSprites[tPost].subpriority = 3;
            gSprites[tPost].invisible = FALSE;
            ShowShape(FALSE, TRUE);
            KuroniaEvo_Glow(KEVO_CALM);
            tTime = 0;
            tPhase++;
        }
        break;
    case 4:     // its color comes back, slowly
        BlendPalette(OBJ_PLTT_ID(2), 16, 16 - min(tTime / 6, 16), RGB_WHITE);
        if (tTime == 40)
            ShowShape(FALSE, FALSE);
        if (tTime % 8 == 1 && tTime < 80)
            Star();
        if (tTime >= 104 && sFlecks == 0)
        {
            FreeShape();
            FreeSpriteTilesByTag(TAG_FLECK);
            DestroyTask(taskId);
        }
        break;
    }
}

// ---------------------------------------------------------------------------------------------------------------------------------------
// Black 2 and White 2's, as Tessera has it (addons/tessera_pokebw2/evolution/t_bw2_evolution_pieces.gd; Noom, 28 Dec 2026: "vamos a usar la
// de pokebw2 que tiene tessera/kuronia"). The Pokemon turns white and breaks into pieces that take their colors back, fly up two a frame
// into a helix that spins faster and faster, turn white there, give way to the new form's a pair at a time from the middle rows out, and
// fly back home two a frame from the last; then the new form shows white and takes its colors.
//
// There the sprite is 96 pixels cut in 18 by 18; here it is 64 cut in its 8 by 8 tiles, and a piece is that tile of the Pokemon's own
// picture, drawn straight into the OAM buffer after the sprites (the game's sprites are 64 at most, and a piece needs none of what they do).

#define PIECE_FLIGHT   26        // frames from home to the helix, or back
#define SPIN_WHITE     31
#define SPIN_SWAP      70        // the first pair changes
#define SPIN_SWAP_EACH 3
#define SPIN_SLOW      200
#define SPIN_END       240
#define SPIN_NO_STOP   60        // B stops it until here
#define FIRST_OAM      64

enum { PIECES_DONE, PIECES_WHITEN, PIECES_SHOW, PIECES_GATHER, PIECES_SPIN, PIECES_RETURN, PIECES_HOME, PIECES_LIGHT, PIECES_COLOR };

static EWRAM_DATA u8 sPieceRank[64] = {0};      // which it is among those that have something drawn, or 0xFF
static EWRAM_DATA u8 sPieceCount = 0;
static EWRAM_DATA u8 sPiecesTask = 0;
static EWRAM_DATA u8 sPiecesPhase = 0;
static EWRAM_DATA u16 sAngle = 0;
static EWRAM_DATA s16 sAngleSpeed = 0;

static bool32 TileDrawn(u32 tile)
{
    const u32 *rows = (const u32 *)(OBJ_VRAM0 + tile * TILE_SIZE_4BPP);
    u32 i;

    for (i = 0; i < 8; i++)
    {
        if (rows[i] != 0)
            return TRUE;
    }
    return FALSE;
}

// Where a piece is in the helix now: its upper left corner from the Pokemon's middle, and whether it is on the near side
static bool32 InHelix(u32 piece, s32 *x, s32 *y)
{
    u32 row = piece / 8, column = piece % 8;
    u32 index = (column % 4) * 4 + (row % 2) * 2 + column / 4;        // of 16 a turn; four turns
    s32 height = 38 - (row / 2) * 19 - index * 19 / 16;
    s32 radius = 18 + 68 * height * height / 5929;                    // wide at both ends
    u32 angle = (index * 16 + (sAngle >> 8)) & 0xFF;

    *x = Cos(angle, radius) - 4;
    *y = -height - 4;
    return Sin(angle, 64) >= 0;
}

#define tSwapped data[4]

static void DrawPieces(s16 *data)
{
    struct OamData *near = &gMain.oamBuffer[FIRST_OAM], *far = &gMain.oamBuffer[127];
    u32 piece, oldTile = gSprites[tPre].oam.tileNum, newTile = gSprites[tPost].oam.tileNum;

    for (piece = 0; piece < 64; piece++)
    {
        s32 homeX = (piece % 8) * 8 - 32, homeY = (piece / 8) * 8 - 32, x = homeX, y = homeY, flight = -1;
        u32 row = piece / 8, column = piece % 8, rank = sPieceRank[piece];
        bool32 isNear = TRUE, isNew;
        struct OamData *oam;

        if (rank == 0xFF)
            continue;
        if (sPiecesPhase == PIECES_GATHER)
            flight = tTime - rank / 2;
        else if (sPiecesPhase == PIECES_SPIN)
            flight = PIECE_FLIGHT;
        else if (sPiecesPhase == PIECES_RETURN)
            flight = PIECE_FLIGHT - (tTime - (sPieceCount - 1 - rank) / 2);
        if (flight > 0)
        {
            s32 w = min(flight, PIECE_FLIGHT) * 256 / PIECE_FLIGHT;

            w = w * w * (768 - 2 * w) / 65536;        // slow as it leaves and as it arrives
            isNear = InHelix(piece, &x, &y);
            x = homeX + (x - homeX) * w / 256;
            y = homeY + (y - homeY) * w / 256;
            if (flight < PIECE_FLIGHT)
                isNear = TRUE;
        }
        // from the middle rows out, a pair at a time
        isNew = (row < 4 ? (3 - row) * 8 + (7 - column) : (row - 4) * 8 + column) < (u32)tSwapped;
        oam = isNear ? near++ : far--;
        *oam = gDummyOamData;
        oam->x = SHAPE_X + x;
        oam->y = SHAPE_Y + y;
        oam->priority = 1;
        oam->tileNum = (isNew ? newTile : oldTile) + piece;
        oam->paletteNum = gSprites[isNew ? tPost : tPre].oam.paletteNum;
    }
    // the sprites' own pass clears only the entries it may use
    while (near <= far)
        *near++ = gDummyOamData;
}

static void ClearPieces(void)
{
    u32 i;

    for (i = FIRST_OAM; i < 128; i++)
        gMain.oamBuffer[i] = gDummyOamData;
}

static void PiecesWhite(s16 *data, u32 white)
{
    BlendPalette(OBJ_PLTT_ID(gSprites[tPre].oam.paletteNum), 16, min(white, 16), RGB_WHITE);
    BlendPalette(OBJ_PLTT_ID(gSprites[tPost].oam.paletteNum), 16, min(white, 16), RGB_WHITE);
}

static void LoadStars(void)
{
    static const struct SpriteSheet sStars = {sStars_Gfx, sizeof(sStars_Gfx), TAG_STAR};
    static const struct SpritePalette sLight = {sLight_Pal, TAG_LIGHT};

    if (IndexOfSpritePaletteTag(TAG_LIGHT) == 0xFF)
    {
        LoadSpriteSheet(&sStars);
        LoadSpritePalette(&sLight);
    }
}

static void Task_Pieces(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    u32 piece;

    tTime++;
    switch (sPiecesPhase)
    {
    case PIECES_WHITEN:     // the Pokemon turns white
        BlendPalette(OBJ_PLTT_ID(gSprites[tPre].oam.paletteNum), 16, min(tTime, 16), RGB_WHITE);
        if (tTime == 1)
            PlaySE(SE_M_MEGA_KICK);
        if (tTime >= 16 + 8)
        {
            // the pieces: every tile either form has something in
            sPieceCount = 0;
            for (piece = 0; piece < 64; piece++)
            {
                if (TileDrawn(gSprites[tPre].oam.tileNum + piece) || TileDrawn(gSprites[tPost].oam.tileNum + piece))
                    sPieceRank[piece] = sPieceCount++;
                else
                    sPieceRank[piece] = 0xFF;
            }
            gSprites[tPre].invisible = TRUE;
            sAngle = 0;
            sAngleSpeed = 0x600;
            tSwapped = 0;
            tTime = 0;
            sPiecesPhase = PIECES_SHOW;
        }
        return;
    case PIECES_SHOW:       // in pieces, which take their colors back
        BlendPalette(OBJ_PLTT_ID(gSprites[tPre].oam.paletteNum), 16, 16 - min(tTime / 2, 16), RGB_WHITE);
        if (tTime >= 32)
        {
            tTime = 0;
            sPiecesPhase = PIECES_GATHER;
        }
        break;
    case PIECES_GATHER:     // they fly up into the helix, two a frame
        sAngle += sAngleSpeed;
        if (tTime % 6 == 0)
            PlaySE(SE_M_BUBBLE);
        if (tTime >= sPieceCount / 2 + PIECE_FLIGHT)
        {
            tTime = 0;
            sPiecesPhase = PIECES_SPIN;
        }
        break;
    case PIECES_SPIN:       // faster and faster; white; the new form's, a pair at a time; slower
        sAngle += sAngleSpeed;
        if (tTime <= 100)
            sAngleSpeed += 0x20;
        if (tTime >= SPIN_SLOW && tTime < SPIN_END)
            sAngleSpeed -= 0x20;
        if (tTime <= SPIN_WHITE)
            PiecesWhite(data, tTime / 2 + 1);
        if (tTime == SPIN_NO_STOP)
            KuroniaEvo_Glow(KEVO_PEAK);
        if (tTime >= SPIN_SWAP && tTime % SPIN_SWAP_EACH == 0 && tSwapped < 32)
            tSwapped++;
        if (tTime % 24 == 1)
            PlaySE(SE_M_BUBBLE_BEAM2);
        if (tTime % 11 == 3)
            Star();
        if (tTime >= SPIN_END)
        {
            tSwapped = 32;
            tTime = 0;
            sPiecesPhase = PIECES_RETURN;
        }
        break;
    case PIECES_RETURN:     // home again, two a frame from the last
        sAngle += sAngleSpeed;
        if (tTime % 6 == 0)
            PlaySE(SE_M_BUBBLE);
        if (tTime >= sPieceCount / 2 + PIECE_FLIGHT)
        {
            tTime = 0;
            sPiecesPhase = PIECES_HOME;
        }
        break;
    case PIECES_HOME:       // the new shape, white and whole
        if (tTime >= 30)
        {
            PlaySE(SE_SHINY);
            tTime = 0;
            sPiecesPhase = PIECES_LIGHT;
        }
        break;
    case PIECES_LIGHT:      // light all around it
        if (tTime % 4 == 1)
            Star();
        if (tTime >= 24)
        {
            gSprites[tPost].invisible = FALSE;
            ClearPieces();
            KuroniaEvo_Glow(KEVO_CALM);
            tTime = 0;
            sPiecesPhase = PIECES_COLOR;
            return;
        }
        break;
    case PIECES_COLOR:      // the Pokemon itself, which takes its colors
        BlendPalette(OBJ_PLTT_ID(gSprites[tPost].oam.paletteNum), 16, 16 - min(tTime / 3, 16), RGB_WHITE);
        if (tTime % 9 == 1 && tTime < 40)
            Star();
        if (tTime >= 56)
        {
            sPiecesPhase = PIECES_DONE;
            sPiecesTask = TASK_NONE;
            DestroyTask(taskId);
        }
        return;
    }
    DrawPieces(data);
}

// What the scene waits for: the first, until B can no longer stop it (and it tells the pieces when B does); the second, until the end
static void Task_PiecesStart(u8 taskId)
{
    if (gTasks[taskId].tStopped && sPiecesTask != TASK_NONE)
    {
        s16 *data = gTasks[sPiecesTask].data;

        // as the scene expects: the old form again, white, and it fades it in
        BlendPalette(OBJ_PLTT_ID(gSprites[tPre].oam.paletteNum), 16, 16, RGB_WHITE);
        gSprites[tPre].invisible = FALSE;
        ClearPieces();
        DestroyTask(sPiecesTask);
        sPiecesTask = TASK_NONE;
        sPiecesPhase = PIECES_DONE;
        DestroyTask(taskId);
    }
    else if (sPiecesPhase == PIECES_DONE || sPiecesPhase > PIECES_SPIN || (sPiecesPhase == PIECES_SPIN && gTasks[sPiecesTask].tTime >= SPIN_NO_STOP))
    {
        DestroyTask(taskId);
    }
}

static void Task_PiecesEnd(u8 taskId)
{
    if (sPiecesPhase == PIECES_DONE)
        DestroyTask(taskId);
}

static u8 StartPieces(u8 preSprite, u8 postSprite)
{
    LoadStars();
    sPiecesTask = CreateTask(Task_Pieces, 1);
    gTasks[sPiecesTask].tPre = preSprite;
    gTasks[sPiecesTask].tPost = postSprite;
    sPiecesPhase = PIECES_WHITEN;
    return CreateTask(Task_PiecesStart, 0);
}

u8 KuroniaEvo_Wrap(u8 preSprite, u8 postSprite)
{
    u8 taskId;

    if (KEVO_STYLE == 2)
        return StartPieces(preSprite, postSprite);
    taskId = CreateTask(KEVO_STYLE == 6 ? Task_Gather : Task_Wrap, 0);
    LoadShape();
    sFlecks = 0;
    gTasks[taskId].tPre = preSprite;
    gTasks[taskId].tPost = postSprite;
    return taskId;
}

static void Task_Burst(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    tTime++;
    switch (tPhase)
    {
    case 0:     // it becomes the other one in stripes
        if (tTime == 1)
        {
            PlaySE(SE_M_PETAL_DANCE);
            KuroniaEvo_Glow(KEVO_PEAK);
        }
        if (tTime % 14 == 0)
            Stripes(tTime / 14);
        Wave(tTime % 28);
        // the stripes tremble while they change
        gSprites[sShapeSprites[0]].x2 = (tTime & 2) ? 1 : 0;
        if (tTime >= 14 * STRIPE)
        {
            gSprites[sShapeSprites[0]].x2 = 0;
            tTime = 0;
            tPhase++;
        }
        break;
    case 1:     // the new shape, in light: two waves
        Wave(tTime % 32);
        if (tTime % 32 == 1)
            PlaySE(SE_SHINY);
        if (tTime % 7 == 2)
            Star();
        if (tTime >= 64)
        {
            // the Pokemon itself again, pale, in place of the shape
            BlendPalette(OBJ_PLTT_ID(2), 16, 16, RGB_WHITE);
            gSprites[tPost].oam.priority = 1;        // over its outline
            gSprites[tPost].subpriority = 3;
            gSprites[tPost].invisible = FALSE;
            ShowShape(FALSE, TRUE);
            KuroniaEvo_Glow(KEVO_CALM);
            tTime = 0;
            tPhase++;
        }
        break;
    case 2:     // its color comes back; the outline goes
        BlendPalette(OBJ_PLTT_ID(2), 16, 16 - min(tTime / 3, 16), RGB_WHITE);
        if (tTime == 20)
            ShowShape(FALSE, FALSE);
        if (tTime % 8 == 1 && tTime < 40)
            Star();
        if (tTime >= 56)
        {
            FreeShape();
            DestroyTask(taskId);
        }
        break;
    }
}

u8 KuroniaEvo_Burst(u8 preSprite, u8 postSprite)
{
    u8 taskId;

    if (KEVO_STYLE == 2)
        return CreateTask(Task_PiecesEnd, 0);
    taskId = CreateTask(KEVO_STYLE == 6 ? Task_Scatter : Task_Burst, 0);

    gTasks[taskId].tPre = preSprite;
    gTasks[taskId].tPost = postSprite;
    return taskId;
}
