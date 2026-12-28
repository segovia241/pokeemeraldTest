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

static void HBlankCB_Band(void)
{
    u32 line = REG_VCOUNT;

    if (line == BAND_TOP - 1)
    {
        REG_BLDCNT = BLDCNT_TGT1_BG0 | BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_BG1 | BLDCNT_TGT2_BG2 | BLDCNT_TGT2_BG3 | BLDCNT_TGT2_OBJ | BLDCNT_TGT2_BD;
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

static bool32 IsBandOnScreen(void)
{
    const u16 *map = (const u16 *)BG_SCREEN_ADDR((REG_BG0CNT >> 8) & 0x1F);

    return map[15 * 32] == ((DLG_WINDOW_BASE_TILE_NUM + 7) | (DLG_WINDOW_PALETTE_NUM << 12));
}

// Called at every frame of the map. The interrupt has to be turned on here: what a handler changes in REG_IE is undone when it ends.
void KuroniaDialog_Update(void)
{
    static EWRAM_DATA bool8 sOn = FALSE;
    bool32 on = IsBandOnScreen();

    if (on && !(REG_IE & INTR_FLAG_HBLANK))
        EnableInterrupts(INTR_FLAG_HBLANK);
    else if (!on && sOn)
        DisableInterrupts(INTR_FLAG_HBLANK);
    sOn = on;
}

// Called at every vertical blank of the map
void KuroniaDialog_VBlank(void)
{
    if (gMain.hblankCallback == NULL && IsBandOnScreen())
        gMain.hblankCallback = HBlankCB_Band;
}
