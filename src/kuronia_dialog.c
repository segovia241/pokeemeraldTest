#include "global.h"
#include "kuronia_dialog.h"
#include "gpu_regs.h"
#include "main.h"
#include "menu.h"

// The map seen through the message box.
//
// The console has one blending for the whole screen, and the map already uses it: for the shadows of the clouds, the fog, the rain. So the box takes it
// only while its own lines are being drawn: at the end of the line above, the registers change; at the end of the last one, the game's are back.
// The box adds a fifth of what is behind to its black. White letters cannot get any whiter, so they stay as they are.

#define BAND_TOP     116
#define BEHIND       3       // of 16

static EWRAM_DATA u8 sBandBg = 0;        // the layer the band is on: 0 on the map, the party menu's own elsewhere

static void HBlankCB_Band(void)
{
    u32 line = REG_VCOUNT;

    if (line == BAND_TOP - 1)
    {
        REG_BLDCNT = (BLDCNT_TGT1_BG0 << sBandBg) | BLDCNT_EFFECT_BLEND
                   | ((BLDCNT_TGT2_BG0 | BLDCNT_TGT2_BG1 | BLDCNT_TGT2_BG2 | BLDCNT_TGT2_BG3) & ~(BLDCNT_TGT2_BG0 << sBandBg)) | BLDCNT_TGT2_OBJ | BLDCNT_TGT2_BD;
        REG_BLDALPHA = BLDALPHA_BLEND(16, BEHIND);
        REG_WININ |= WININ_WIN0_CLR;
        REG_WINOUT |= WINOUT_WIN01_CLR | WINOUT_WINOBJ_CLR;
    }
    else if (line == DISPLAY_HEIGHT - 1)
    {
        REG_BLDCNT = GetGpuReg(REG_OFFSET_BLDCNT);
        REG_BLDALPHA = GetGpuReg(REG_OFFSET_BLDALPHA);
        REG_WININ = GetGpuReg(REG_OFFSET_WININ);
        REG_WINOUT = GetGpuReg(REG_OFFSET_WINOUT);
        gMain.hblankCallback = NULL;        // until the next frame of the map asks for it
    }
}

static bool32 IsBandOnScreen(u32 bg, u32 tile, u32 palette, u32 row)
{
    const u16 *map = (const u16 *)BG_SCREEN_ADDR((*(vu16 *)(REG_ADDR_BG0CNT + bg * 2) >> 8) & 0x1F);

    return map[row * 32] == ((tile + 7) | (palette << 12));
}

// Called at every frame of a screen that shows the band on the layer `bg`, drawn with the frame's tiles at `tile` and the colors `palette`.
// The interrupt has to be turned on here: what a handler changes in REG_IE is undone when it ends.
// `row` is the layer's row of the band's first line of letters.
void KuroniaDialog_UpdateOn(u32 bg, u32 tile, u32 palette, u32 row)
{
    static EWRAM_DATA bool8 sOn = FALSE;
    bool32 on = IsBandOnScreen(bg, tile, palette, row);

    if (on && !(REG_IE & INTR_FLAG_HBLANK))
        EnableInterrupts(INTR_FLAG_HBLANK);
    else if (!on && sOn)
        DisableInterrupts(INTR_FLAG_HBLANK);
    sOn = on;
}

// Called at every vertical blank of that screen
void KuroniaDialog_VBlankOn(u32 bg, u32 tile, u32 palette, u32 row)
{
    if (gMain.hblankCallback == NULL && IsBandOnScreen(bg, tile, palette, row))
    {
        sBandBg = bg;
        gMain.hblankCallback = HBlankCB_Band;
    }
}

// The map's
void KuroniaDialog_Update(void)
{
    KuroniaDialog_UpdateOn(0, DLG_WINDOW_BASE_TILE_NUM, DLG_WINDOW_PALETTE_NUM, 15);
}

void KuroniaDialog_VBlank(void)
{
    KuroniaDialog_VBlankOn(0, DLG_WINDOW_BASE_TILE_NUM, DLG_WINDOW_PALETTE_NUM, 15);
}
