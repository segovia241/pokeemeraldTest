#include "global.h"
#include "main.h"
#include "bg.h"
#include "window.h"
#include "text.h"
#include "menu.h"
#include "palette.h"
#include "gpu_regs.h"
#include "task.h"
#include "sprite.h"
#include "malloc.h"
#include "scanline_effect.h"
#include "sound.h"
#include "string_util.h"
#include "international_string_util.h"
#include "strings.h"
#include "save.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "pokedex.h"
#include "overworld.h"
#include "region_map.h"
#include "event_data.h"
#include "main_menu.h"
#include "title_screen.h"
#include "kuronia_main_menu.h"
#include "constants/songs.h"
#include "constants/rgb.h"

// The main menu, in the manner of Black 2 / White 2 (graphics written by tools/title_mock/bw2_mock.py --rom).
//
// The saved game is a card across the screen and is itself the first entry (continue): the player's walking
// sprite, name, place, play time, Pokédex, and the team's icons, three by two. Under it NEW GAME and OPTION.
// Without a saved game there are only those two.
//
// This screen only chooses. What the choice does is still the original menu's work: it is told the choice
// (gKuroniaMenuChoice) and started, and it goes straight on to it without showing itself. That menu is also
// what appears when the save file has a problem to report.
//
//   BG1  the picture: one set of tiles per case, and one tile map per state (which entry the cursor is on)
//   BG0  the letters the game writes: name, place, time, Pokédex
//   sprites: the player and the team's icons; they are darkened while the card is not the chosen entry

EWRAM_DATA u8 gKuroniaMenuChoice = KURONIA_MENU_NONE;

static EWRAM_DATA u8 sCursor = 0;           // kept, so coming back from the options the cursor is where it was
static EWRAM_DATA u8 sShown = 0;            // the state whose map is on the screen
static EWRAM_DATA bool8 sHasSave = FALSE;
static EWRAM_DATA u8 sLeaving = 0;          // 0: no; otherwise what follows the fade (LEAVE_*)

#define LEAVE_CHOICE 1
#define LEAVE_BACK   2

#define TAG_PLAYER 0x1100

#define TEXT_PAL 15
enum { COL_CLEAR, COL_WHITE, COL_INK, COL_BLUE, COL_SOFT };

static const u32 sSavedTiles[] = INCBIN_U32("graphics/kuronia_menu/saved_tiles.bin");
static const u16 sSavedMaps[] = INCBIN_U16("graphics/kuronia_menu/saved_maps.bin");
static const u16 sSavedPal[] = INCBIN_U16("graphics/kuronia_menu/saved.pal.bin");
static const u32 sNewTiles[] = INCBIN_U32("graphics/kuronia_menu/new_tiles.bin");
static const u16 sNewMaps[] = INCBIN_U16("graphics/kuronia_menu/new_maps.bin");
static const u16 sNewPal[] = INCBIN_U16("graphics/kuronia_menu/new.pal.bin");
static const u32 sNateGfx[] = INCBIN_U32("graphics/kuronia_menu/nate.4bpp.bin");
static const u16 sNatePal[] = INCBIN_U16("graphics/kuronia_menu/nate.pal.bin");
static const u32 sRosaGfx[] = INCBIN_U32("graphics/kuronia_menu/rosa.4bpp.bin");
static const u16 sRosaPal[] = INCBIN_U16("graphics/kuronia_menu/rosa.pal.bin");

// The letters' colors: lit while the card is the chosen entry, dimmed while it is not
static const u16 sTextColorsLit[] = {RGB_BLACK, RGB(31, 31, 31), RGB(1, 1, 1), RGB(13, 22, 31), RGB(25, 26, 27)};
static const u16 sTextColorsDim[] = {RGB_BLACK, RGB(18, 19, 20), RGB(1, 1, 1), RGB(8, 13, 20), RGB(16, 16, 17)};

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 2, .mapBaseIndex = 30, .screenSize = 0, .paletteMode = 0, .priority = 0, .baseTile = 0},
    {.bg = 1, .charBaseIndex = 0, .mapBaseIndex = 31, .screenSize = 0, .paletteMode = 1, .priority = 1, .baseTile = 0},
};

enum { WIN_WHO, WIN_NUMBERS };
static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN_WHO] = {.bg = 0, .tilemapLeft = 6, .tilemapTop = 2, .width = 9, .height = 4, .paletteNum = TEXT_PAL, .baseBlock = 1},
    [WIN_NUMBERS] = {.bg = 0, .tilemapLeft = 9, .tilemapTop = 6, .width = 6, .height = 4, .paletteNum = TEXT_PAL, .baseBlock = 1 + 9 * 4},
    DUMMY_WIN_TEMPLATE
};

static const u8 sColors_Name[] = {COL_CLEAR, COL_BLUE, COL_INK};
static const u8 sColors_Place[] = {COL_CLEAR, COL_SOFT, COL_INK};
static const u8 sColors_Number[] = {COL_CLEAR, COL_WHITE, COL_INK};

static const struct OamData sOam_Player =
{
    .shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 0,
};
static const struct SpriteTemplate sSpriteTemplate_Player =
{
    .tileTag = TAG_PLAYER, .paletteTag = TAG_PLAYER, .oam = &sOam_Player, .anims = gDummySpriteAnimTable,
    .images = NULL, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};

static void CB2_KuroniaMainMenu(void);

static void VBlankCB_KuroniaMainMenu(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

// Put a state on the screen: its tile map, and the card's letters and sprites lit or dimmed
static void ShowState(u32 state)
{
    const u16 *maps = sHasSave ? sSavedMaps : sNewMaps;
    bool32 cardChosen = sHasSave && state == 0;

    CpuCopy16(&maps[state * 32 * 32], (void *)BG_SCREEN_ADDR(31), 32 * 32 * 2);
    LoadPalette(cardChosen ? sTextColorsLit : sTextColorsDim, BG_PLTT_ID(TEXT_PAL), sizeof(sTextColorsLit));
    SetGpuReg(REG_OFFSET_BLDY, cardChosen ? 0 : 7);
    sShown = state;
}

static void PrintCard(void)
{
    u8 text[32];
    u8 *end;
    u32 dexCount;
    const struct MapHeader *header;

    FillWindowPixelBuffer(WIN_WHO, PIXEL_FILL(COL_CLEAR));
    FillWindowPixelBuffer(WIN_NUMBERS, PIXEL_FILL(COL_CLEAR));

    AddTextPrinterParameterized3(WIN_WHO, FONT_NORMAL, 1, 3, sColors_Name, TEXT_SKIP_DRAW, gSaveBlock2Ptr->playerName);
    header = Overworld_GetMapHeaderByGroupAndId(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);
    GetMapName(text, header->regionMapSectionId, 0);
    AddTextPrinterParameterized3(WIN_WHO, FONT_SMALL, 1, 18, sColors_Place, TEXT_SKIP_DRAW, text);

    end = ConvertIntToDecimalStringN(text, gSaveBlock2Ptr->playTimeHours, STR_CONV_MODE_LEFT_ALIGN, 3);
    *end++ = CHAR_COLON;
    ConvertIntToDecimalStringN(end, gSaveBlock2Ptr->playTimeMinutes, STR_CONV_MODE_LEADING_ZEROS, 2);
    AddTextPrinterParameterized3(WIN_NUMBERS, FONT_SMALL, GetStringRightAlignXOffset(FONT_SMALL, text, 46), 3, sColors_Number, TEXT_SKIP_DRAW, text);

    if (IsNationalPokedexEnabled())
        dexCount = GetNationalPokedexCount(FLAG_GET_CAUGHT);
    else
        dexCount = GetRegionalPokedexCount(FLAG_GET_CAUGHT);
    ConvertIntToDecimalStringN(text, dexCount, STR_CONV_MODE_LEFT_ALIGN, 4);
    AddTextPrinterParameterized3(WIN_NUMBERS, FONT_SMALL, GetStringRightAlignXOffset(FONT_SMALL, text, 46), 14, sColors_Number, TEXT_SKIP_DRAW, text);

    PutWindowTilemap(WIN_WHO);
    PutWindowTilemap(WIN_NUMBERS);
    CopyWindowToVram(WIN_WHO, COPYWIN_FULL);
    CopyWindowToVram(WIN_NUMBERS, COPYWIN_FULL);
}

static void CreateCardSprites(void)
{
    struct SpriteSheet sheet = {(const u8 *)(gSaveBlock2Ptr->playerGender == MALE ? sNateGfx : sRosaGfx), sizeof(sNateGfx), TAG_PLAYER};
    struct SpritePalette palette = {gSaveBlock2Ptr->playerGender == MALE ? sNatePal : sRosaPal, TAG_PLAYER};
    u32 i, count;

    LoadSpriteSheet(&sheet);
    LoadSpritePalette(&palette);
    CreateSprite(&sSpriteTemplate_Player, 14 + 3 + 16, 17 + 16, 0);

    // The team as it was saved
    LoadMonIconPalettes();
    count = gSaveBlock1Ptr->playerPartyCount;
    if (count > PARTY_SIZE)
        count = PARTY_SIZE;
    for (i = 0; i < count; i++)
    {
        struct Pokemon *mon = &gSaveBlock1Ptr->playerParty[i];
        u32 species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);

        if (species != SPECIES_NONE)
            CreateMonIcon(species, SpriteCallbackDummy, 14 + 113 + 16 + (i % 3) * 32, 17 + 12 + (i / 3) * 27, 1, GetMonData(mon, MON_DATA_PERSONALITY));
    }
}

void CB2_InitKuroniaMainMenu(void)
{
    u32 entries;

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
    SetGpuReg(REG_OFFSET_WININ, 0);
    SetGpuReg(REG_OFFSET_WINOUT, 0);
    for (entries = 0; entries < 4; entries++)       // whatever screen was before may have left its layers scrolled
    {
        SetGpuReg(REG_OFFSET_BG0HOFS + entries * 4, 0);
        SetGpuReg(REG_OFFSET_BG0VOFS + entries * 4, 0);
    }
    DmaFill16(3, 0, (void *)VRAM, VRAM_SIZE);
    DmaFill32(3, 0, (void *)OAM, OAM_SIZE);
    DmaFill16(3, 0, (void *)PLTT, PLTT_SIZE);

    sHasSave = (gSaveFileStatus == SAVE_STATUS_OK);
    entries = sHasSave ? 3 : 2;
    if (sCursor >= entries)
        sCursor = 0;
    sLeaving = 0;

    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    InitWindows(sWindowTemplates);
    DeactivateAllTextPrinters();

    if (sHasSave)
    {
        CpuCopy32(sSavedTiles, (void *)BG_CHAR_ADDR(0), sizeof(sSavedTiles));
        LoadPalette(sSavedPal, BG_PLTT_ID(0), sizeof(sSavedPal));
    }
    else
    {
        CpuCopy32(sNewTiles, (void *)BG_CHAR_ADDR(0), sizeof(sNewTiles));
        LoadPalette(sNewPal, BG_PLTT_ID(0), sizeof(sNewPal));
    }

    // only the sprites are darkened, and only while the card is not the chosen entry (ShowState sets how much)
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_OBJ | BLDCNT_EFFECT_DARKEN);
    ShowState(sCursor);
    if (sHasSave)
    {
        PrintCard();
        CreateCardSprites();
    }

    ShowBg(0);
    ShowBg(1);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON | DISPCNT_BG1_ON | DISPCNT_OBJ_ON);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_KuroniaMainMenu);
    SetMainCallback2(CB2_KuroniaMainMenu);
}

static void Leave(u32 how)
{
    sLeaving = how;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
}

static void CB2_KuroniaMainMenu(void)
{
    u32 entries = sHasSave ? 3 : 2;

    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();

    if (sLeaving)
    {
        if (!gPaletteFade.active)
        {
            u32 how = sLeaving;

            FreeMonIconPalettes();
            FreeAllWindowBuffers();
            ResetSpriteData();
            FreeAllSpritePalettes();
            SetGpuReg(REG_OFFSET_BLDCNT, 0);
            SetGpuReg(REG_OFFSET_BLDY, 0);
            if (how == LEAVE_BACK)
            {
                SetMainCallback2(CB2_InitTitleScreen);
            }
            else
            {
                // the original menu does what was chosen
                if (sHasSave)
                    gKuroniaMenuChoice = KURONIA_MENU_CONTINUE + sCursor;
                else
                    gKuroniaMenuChoice = KURONIA_MENU_NEW_GAME + sCursor;
                SetMainCallback2(CB2_InitMainMenu);
            }
        }
        return;
    }
    if (gPaletteFade.active)
        return;

    if (JOY_NEW(A_BUTTON))
    {
        PlaySE(SE_SELECT);
        Leave(LEAVE_CHOICE);
    }
    else if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        Leave(LEAVE_BACK);
    }
    else if (JOY_NEW(DPAD_UP) && sCursor > 0)
    {
        PlaySE(SE_SELECT);
        sCursor--;
    }
    else if (JOY_NEW(DPAD_DOWN) && sCursor < entries - 1)
    {
        PlaySE(SE_SELECT);
        sCursor++;
    }

    if (sShown != sCursor)
        ShowState(sCursor);
}
