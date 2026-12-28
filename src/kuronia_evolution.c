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
