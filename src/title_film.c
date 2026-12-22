#include "global.h"
#include "main.h"
#include "palette.h"
#include "gpu_regs.h"
#include "task.h"
#include "sprite.h"
#include "scanline_effect.h"
#include "sound.h"
#include "m4a.h"
#include "main_menu.h"
#include "title_film.h"
#include "constants/songs.h"
#include "constants/rgb.h"
#include "data/title_film.h"

// The title screen as a film. The screen is in the 256-color bitmap mode, which
// has two pages: each new frame is copied from the cartridge straight onto the
// page that is not being shown, and the pages are swapped in the next VBlank.
// Frames are stored as they go to the screen, so showing one is a single copy
// and the film keeps its speed. From its end it repeats from TITLE_FILM_LOOP_START.

#define FRAME_SIZE (DISPLAY_WIDTH * DISPLAY_HEIGHT)
#define PALETTE_SIZE (256 * 2)
#define PAGE_0 ((void *)VRAM)
#define PAGE_1 ((void *)(VRAM + 0xA000))
#define DISPCNT_PAGE_1 0x0010

extern const u8 gTitleFilm[];

static EWRAM_DATA u16 sFrame = 0;
static EWRAM_DATA u8 sWait = 0;
static EWRAM_DATA u8 sShownPage = 0;
static EWRAM_DATA bool8 sSwapPages = FALSE;
static EWRAM_DATA bool8 sLeaving = FALSE;

static void CB2_TitleFilm(void);

static void VBlankCB_TitleFilm(void)
{
    if (sSwapPages)
    {
        sShownPage ^= 1;
        REG_DISPCNT = DISPCNT_MODE_4 | DISPCNT_BG2_ON | (sShownPage ? DISPCNT_PAGE_1 : 0);
        sSwapPages = FALSE;
    }
    TransferPlttBuffer();
}

static void DrawFrame(u32 frame)
{
    const u8 *src = gTitleFilm + PALETTE_SIZE + frame * FRAME_SIZE;

    if (sShownPage)
    {
        DmaCopy16(3, src, PAGE_0, FRAME_SIZE);
    }
    else
    {
        DmaCopy16(3, src, PAGE_1, FRAME_SIZE);
    }
    sSwapPages = TRUE;
}

void CB2_InitTitleFilm(void)
{
    SetVBlankCallback(NULL);
    SetHBlankCallback(NULL);
    ScanlineEffect_Stop();
    ResetTasks();
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetPaletteFade();
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDALPHA, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    DmaFill16(3, 0, (void *)VRAM, VRAM_SIZE);
    DmaFill32(3, 0, (void *)OAM, OAM_SIZE);
    CpuCopy16(gTitleFilm, gPlttBufferUnfaded, PALETTE_SIZE);
    CpuCopy16(gTitleFilm, gPlttBufferFaded, PALETTE_SIZE);

    // The bitmap is the scaled layer: show it at its own size
    REG_BG2PA = 0x100;
    REG_BG2PB = 0;
    REG_BG2PC = 0;
    REG_BG2PD = 0x100;
    REG_BG2X = 0;
    REG_BG2Y = 0;

    sWait = 0;
    sShownPage = 0;
    sSwapPages = FALSE;
    sLeaving = FALSE;
    DmaCopy16(3, gTitleFilm + PALETTE_SIZE, PAGE_0, FRAME_SIZE);
    sFrame = 1;

    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_4 | DISPCNT_BG2_ON);
    m4aSongNumStart(MUS_TITLE);
    SetVBlankCallback(VBlankCB_TitleFilm);
    SetMainCallback2(CB2_TitleFilm);
}

static void CB2_TitleFilm(void)
{
    if (sLeaving)
    {
        if (!UpdatePaletteFade())
        {
            SetMainCallback2(CB2_InitMainMenu);
            return;
        }
    }
    else if (JOY_NEW(A_BUTTON | START_BUTTON))
    {
        sLeaving = TRUE;
        FadeOutBGM(4);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    }

    if (++sWait >= TITLE_FILM_VBLANKS_PER_FRAME)
    {
        sWait = 0;
        DrawFrame(sFrame);
        if (++sFrame >= TITLE_FILM_FRAMES)
            sFrame = TITLE_FILM_LOOP_START;
    }
}
