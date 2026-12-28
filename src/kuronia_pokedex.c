#include "global.h"
#include "bg.h"
#include "decompress.h"
#include "gpu_regs.h"
#include "international_string_util.h"
#include "kuronia_gfx.h"
#include "kuronia_pokedex.h"
#include "kuronia_summary.h"
#include "main.h"
#include "menu.h"
#include "palette.h"
#include "pokedex.h"
#include "pokedex_common.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "trainer_pokemon_sprites.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// See include/kuronia_pokedex.h. How the screen is put together:
//
//   layer 2     all that never changes, one picture: the red, the strip, the five bands and frames, the left side. Its tiles carry
//               two palettes: 0 the list's, 1 the left side's, loaded for the chosen one's first type (grey if it was never seen)
//   layer 0     four windows of letters: the strip, the left side's data, the rows, the bar (palettes 2 and 3)
//   layer 1     START's menu, when open (palette 15, the game's text box's)
//   sprites     the chosen one's picture, the Pokédex's own (it is the one that slides into the entry's page), with four copies of it
//               in one flat color a pixel to each side: its edge; a shadow if the species floats in battle; five icons at three
//               quarters of their size, the first and last blended half away; the types' chips
//
// The rows do not scroll: they are redrawn with the entries around the chosen one.

extern struct PokedexView *sPokedexView;

#include "data/kuronia_dex_list.h"

static const u8 sBg_Gfx[] = INCGFX_U8("graphics/kuronia/dex_list/bg.png", ".4bpp");
static const u16 sBg_Map[] = INCBIN_U16("graphics/kuronia/dex_list/bg.bin");
static const u16 sBg_Pal[] = INCGFX_U16("graphics/kuronia/dex_list/bg.pal", ".gbapal");
static const u8 sBall_Gfx[] = INCGFX_U8("graphics/kuronia/dex_list/ball.png", ".4bpp");
static const u8 sSpot_Gfx[] = INCGFX_U8("graphics/kuronia/dex_list/spot.png", ".4bpp");

const u8 gKDexText_Seen[] = _("Seen");
const u8 gKDexText_Caught[] = _("Caught");
const u8 gKDexText_NoData[] = _("No data");
const u8 gKDexText_Menu[] = _("Menu");
const u8 gKDexText_Search[] = _("Search");
const u8 gKDexText_BackToList[] = _("Back to list");
const u8 gKDexText_ListTop[] = _("List top");
const u8 gKDexText_ListBottom[] = _("List bottom");
const u8 gKDexText_BackToDex[] = _("Back to Pokédex");
const u8 gKDexText_Close[] = _("Close Pokédex");

#define ROWS            5
#define ROW_X           96      // the middle row's frame; the others stand off it
#define ROW_Y           16
#define ROW_PITCH       26
#define PIC_X           44      // the picture's center
#define PIC_Y           70      // ten lower than the first sketch (Noom, 28 Dec): nearer its data

enum { PAL_LIST, PAL_SIDE, PAL_TEXT, PAL_DATA };
// the text's palette (tools/kuronia/dex_list_screen.py): letters, their faded twins for the first and last row, the marks, the bar
enum { T_NONE, T_WHITE, T_SOFT, T_GOLD, T_UNSEEN, T_SHADOW, T_WHITE_F, T_SOFT_F, T_UNSEEN_F, T_BALL_RED, T_DARK };
enum { D_NONE, D_WHITE, D_SOFT, D_SHADOW, D_GREY };
enum { WIN_STRIP, WIN_LEFT, WIN_ROWS, WIN_BAR };

#define TAG_CHIPS       0x4B20
#define TAG_SPOT        0x4B21
#define OBJ_PAL_EDGE    1       // of the picture's own palettes (0 to 7, the Pokédex's): the list uses only the first
#define OBJ_PAL_SPOT    2
#define ICON_MATRIX     31
#define MENU_TILES      561

static const u8 sRowOff[ROWS] = {16, 5, 0, 5, 16};
static const u8 sText_Dashes[] = _("-----");
static const u8 sText_Question[] = _("?");

static const struct WindowTemplate sWindows[] =
{
    // 560 tiles in all; START's menu takes up to 182 more (five choices) and layer 0's map begins at tile 768
    [WIN_STRIP] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 22, .height = 2, .paletteNum = PAL_TEXT, .baseBlock = 1},
    [WIN_LEFT] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 4, .width = 12, .height = 14, .paletteNum = PAL_DATA, .baseBlock = 45},
    [WIN_ROWS] = {.bg = 0, .tilemapLeft = 12, .tilemapTop = 2, .width = 18, .height = 16, .paletteNum = PAL_TEXT, .baseBlock = 213},
    [WIN_BAR] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = PAL_TEXT, .baseBlock = 501},
    DUMMY_WIN_TEMPLATE
};

static EWRAM_DATA u8 sIconIds[ROWS] = {0};
static EWRAM_DATA u8 sEdgeIds[4] = {0};
static EWRAM_DATA u8 sChipIds[2] = {0};
static EWRAM_DATA u8 sSpotId = 0;
static EWRAM_DATA u16 sChipTile = 0;
static EWRAM_DATA u8 sMenuWindow = 0;
static EWRAM_DATA bool8 sMenuOpen = FALSE;
static EWRAM_DATA bool8 sSpritesReady = FALSE;

static const struct OamData sOam_32x16 = {.shape = SPRITE_SHAPE(32x16), .size = SPRITE_SIZE(32x16), .priority = 2};
static const struct OamData sOam_64x64 = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2};
static const struct SpriteTemplate sChipTemplate =
{
    .tileTag = TAG_CHIPS, .paletteTag = TAG_CHIPS, .oam = &sOam_32x16, .anims = gDummySpriteAnimTable,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};
static const struct SpriteTemplate sEdgeTemplate =      // made on the chips' sheet only to have one: its tiles become the picture's
{
    .tileTag = TAG_CHIPS, .paletteTag = TAG_CHIPS, .oam = &sOam_64x64, .anims = gDummySpriteAnimTable,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};
static const struct SpriteTemplate sSpotTemplate =
{
    .tileTag = TAG_SPOT, .paletteTag = TAG_CHIPS, .oam = &sOam_32x16, .anims = gDummySpriteAnimTable,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};

static void NoSprite(u8 *id)
{
    if (*id < MAX_SPRITES)
        DestroySprite(&gSprites[*id]);
    *id = MAX_SPRITES;
}

// An icon has to go the icons' own way: what it knows of its tiles is not there any more once it is made.
static void NoIcon(u8 *id)
{
    if (*id < MAX_SPRITES)
        FreeAndDestroyMonIconSprite(&gSprites[*id]);
    *id = MAX_SPRITES;
}

void KuroniaDexList_LoadBgs(void)
{
    u32 i;

    LoadBgTiles(2, sBg_Gfx, sizeof(sBg_Gfx), 0);
    CopyToBgTilemapBuffer(2, sBg_Map, sizeof(sBg_Map), 0);
    FillBgTilemapBufferRect_Palette0(3, 0, 0, 0, 32, 32);
    ChangeBgX(2, 0, BG_COORD_SET);
    ChangeBgY(2, 0, BG_COORD_SET);
    SetGpuReg(REG_OFFSET_BG2VOFS, 0);
    LoadPalette(sBg_Pal, BG_PLTT_ID(PAL_LIST), PLTT_SIZE_4BPP);
    LoadPalette(sKDexUnseen.pal, BG_PLTT_ID(PAL_SIDE), PLTT_SIZE_4BPP);
    LoadPalette(sKDexTextPal, BG_PLTT_ID(PAL_TEXT), PLTT_SIZE_4BPP);
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    for (i = WIN_STRIP; i <= WIN_BAR; i++)
    {
        FillWindowPixelBuffer(i, PIXEL_FILL(0));
        PutWindowTilemap(i);
    }
    sMenuOpen = FALSE;
    sSpritesReady = FALSE;
}

void KuroniaDexList_LoadSprites(void)
{
    static const struct SpriteSheet sChipSheet = {sSpot_Gfx, 2 * 8 * TILE_SIZE_4BPP, TAG_CHIPS};     // the spot's picture only to have the tiles: Show() writes the chips
    static const struct SpriteSheet sSpotSheet = {sSpot_Gfx, sizeof(sSpot_Gfx), TAG_SPOT};
    struct SpritePalette palette = {KuroniaTypeChip_Palette(), TAG_CHIPS};
    u32 i;

    LoadMonIconPalettes();
    sChipTile = LoadSpriteSheet(&sChipSheet);
    LoadSpriteSheet(&sSpotSheet);
    LoadSpritePalette(&palette);
    for (i = 0; i < ROWS; i++)
        sIconIds[i] = MAX_SPRITES;
    for (i = 0; i < 4; i++)
        sEdgeIds[i] = MAX_SPRITES;
    for (i = 0; i < 2; i++)
    {
        sChipIds[i] = CreateSprite(&sChipTemplate, 0, 0, 0);
        if (sChipIds[i] < MAX_SPRITES)
        {
            gSprites[sChipIds[i]].oam.tileNum = sChipTile + i * 8;
            gSprites[sChipIds[i]].sheetTileStart = sChipTile + i * 8;
            gSprites[sChipIds[i]].invisible = TRUE;
        }
    }
    sSpotId = CreateSprite(&sSpotTemplate, PIC_X, PIC_Y + 30, 8);
    if (sSpotId < MAX_SPRITES)
    {
        gSprites[sSpotId].oam.paletteNum = OBJ_PAL_SPOT;
        gSprites[sSpotId].oam.objMode = ST_OAM_OBJ_BLEND;
        gSprites[sSpotId].invisible = TRUE;
    }
    FillPalette(RGB_BLACK, OBJ_PLTT_ID(OBJ_PAL_SPOT), PLTT_SIZE_4BPP);
    SetOamMatrix(ICON_MATRIX, 0x155, 0, 0, 0x155);      // three quarters of the size
    sSpritesReady = TRUE;
}

void KuroniaDexList_Registers(void)
{
    SetGpuReg(REG_OFFSET_WININ, 0);
    SetGpuReg(REG_OFFSET_WINOUT, 0);
    // what a blended sprite (a faded icon, the shadow) lets through: the picture behind it
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT2_BG2 | BLDCNT_TGT2_BD);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(7, 9));
    SetGpuReg(REG_OFFSET_BLDY, 0);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_OBJ_ON);
    // START's menu (layer 1) opens over the rows' letters (layer 0)
    SetBgAttribute(0, BG_ATTR_PRIORITY, 1);
    SetBgAttribute(1, BG_ATTR_PRIORITY, 0);
    ShowBg(0);
    ShowBg(1);
    ShowBg(2);
    HideBg(3);
}

static void Print(u32 windowId, u32 font, s32 x, s32 y, u32 color, u32 shadow, const u8 *text)
{
    u8 colors[3] = {0, color, shadow};

    AddTextPrinterParameterized3(windowId, font, x, y, colors, TEXT_SKIP_DRAW, text);
}

// "0258", or the region's number in its Pokédex
static void NumberOf(u8 *dest, u32 entry)
{
    u32 dexNum = sPokedexView->pokedexList[entry].dexNum;

    if (sPokedexView->dexMode == DEX_MODE_HOENN)
        dexNum = NationalToRegionalOrder(dexNum);
    ConvertIntToDecimalStringN(dest, dexNum, STR_CONV_MODE_LEADING_ZEROS, 4);
}

static bool32 Listed(s32 entry)
{
    return entry >= 0 && entry < sPokedexView->pokemonListCount && sPokedexView->pokedexList[entry].dexNum != 0xFFFF;
}

static void DrawStrip(void)
{
    u8 *text = gStringVar4;
    s32 x;

    FillWindowPixelBuffer(WIN_STRIP, PIXEL_FILL(0));
    text = StringCopy(gStringVar4, gKDexText_Seen);
    *text++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(text, sPokedexView->seenCount, STR_CONV_MODE_LEFT_ALIGN, 4);
    Print(WIN_STRIP, FONT_SMALL, 8, 1, T_WHITE, T_NONE, gStringVar4);
    x = 8 + GetStringWidth(FONT_SMALL, gStringVar4, 0) + 14;
    text = StringCopy(gStringVar4, gKDexText_Caught);
    *text++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(text, sPokedexView->ownCount, STR_CONV_MODE_LEFT_ALIGN, 4);
    Print(WIN_STRIP, FONT_SMALL, x, 1, T_WHITE, T_NONE, gStringVar4);
    CopyWindowToVram(WIN_STRIP, COPYWIN_FULL);
}

static void DrawBar(void)
{
    static const struct KuroniaKeyColors sColors = {T_SOFT, T_WHITE, T_NONE};
    s32 right;

    KuroniaBar(WIN_BAR, T_DARK, T_GOLD);
    right = KuroniaKeyRight(WIN_BAR, KBAR_RIGHT, KBAR_KEY_Y, &sColors, gKKeyText_B, gKKeyText_Back);
    right = KuroniaKeyRight(WIN_BAR, right, KBAR_KEY_Y, &sColors, gKKeyText_Select, gKDexText_Search);
    KuroniaKeyRight(WIN_BAR, right, KBAR_KEY_Y, &sColors, gKKeyText_Start, gKDexText_Menu);
    CopyWindowToVram(WIN_BAR, COPYWIN_FULL);
}

static void DrawRows(u32 selected)
{
    u8 number[8];
    s32 j;

    FillWindowPixelBuffer(WIN_ROWS, PIXEL_FILL(0));
    for (j = 0; j < ROWS; j++)
    {
        s32 entry = selected + j - ROWS / 2, x = sRowOff[j], y = j * ROW_PITCH;
        bool32 faded = (j == 0 || j == ROWS - 1), on = (j == ROWS / 2);
        struct PokedexListItem *item;
        const u8 *name;
        u32 font;

        NoIcon(&sIconIds[j]);
        if (!Listed(entry))
            continue;
        item = &sPokedexView->pokedexList[entry];
        NumberOf(number, entry);
        Print(WIN_ROWS, FONT_SMALL, x + 49, y + 4, on ? T_GOLD : faded ? T_SOFT_F : T_SOFT, faded ? T_NONE : T_SHADOW, number);
        if (item->seen)
        {
            enum Species species = NationalPokedexNumToSpeciesForm(item->dexNum);

            name = GetSpeciesName(species);
            font = GetFontIdToFit(name, FONT_SMALL, 0, 144 - (x + 75) - 3);
            Print(WIN_ROWS, font, x + 75, y + 4, faded ? T_WHITE_F : T_WHITE, faded ? T_NONE : T_SHADOW, name);
            BlitBitmapRectToWindow(WIN_ROWS, sBall_Gfx, (item->owned ? 0 : 16) + (faded ? 32 : 0), 0, 64, 16, x + 37, y + 7, 9, 9);
            if (sSpritesReady)
            {
                sIconIds[j] = CreateMonIcon(species, SpriteCallbackDummy, ROW_X + x + 16, ROW_Y + y + 11, 2, 0);
                if (sIconIds[j] < MAX_SPRITES)
                {
                    struct Sprite *icon = &gSprites[sIconIds[j]];

                    icon->oam.priority = 2;
                    icon->oam.affineMode = ST_OAM_AFFINE_NORMAL;
                    icon->oam.matrixNum = ICON_MATRIX;
                    icon->affineAnimPaused = TRUE;
                    if (faded)
                        icon->oam.objMode = ST_OAM_OBJ_BLEND;
                }
            }
        }
        else
        {
            Print(WIN_ROWS, FONT_SMALL, x + 75, y + 4, faded ? T_UNSEEN_F : T_UNSEEN, T_NONE, sText_Dashes);
            Print(WIN_ROWS, FONT_SMALL, x + 14, y + 4, faded ? T_UNSEEN_F : T_UNSEEN, T_NONE, sText_Question);
        }
    }
    CopyWindowToVram(WIN_ROWS, COPYWIN_FULL);
}

static void SetChip(u32 which, u32 type, s32 x, s32 y)
{
    struct Sprite *sprite;

    if (sChipIds[which] >= MAX_SPRITES)
        return;
    sprite = &gSprites[sChipIds[which]];
    CpuCopy32(KuroniaTypeChip_Tiles(type), (void *)(OBJ_VRAM0 + (sChipTile + which * 8) * TILE_SIZE_4BPP), 8 * TILE_SIZE_4BPP);
    sprite->x = x + 16;
    sprite->y = y + 6;
    sprite->invisible = FALSE;
}

// The left side: the chosen one's picture with its edge, its number and name, its types; its colors are its first type's.
static void DrawChosen(u32 selected)
{
    static const s8 sAround[4][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
    static const u16 sDataPal[] = {[D_WHITE] = RGB(30, 30, 30), [D_SHADOW] = RGB(1, 1, 3), [D_GREY] = RGB(11, 12, 15)};
    struct PokedexListItem *item = &sPokedexView->pokedexList[selected];
    const struct KDexTypeLook *look = &sKDexUnseen;
    enum Species species = SPECIES_NONE;
    u8 number[8];
    s32 x, i;

    for (i = 0; i < MAX_MONS_ON_SCREEN; i++)
        sPokedexView->monSpriteIds[i] = 0xFFFF;
    sPokedexView->selectedMonSpriteId = 0xFFFF;
    for (i = 0; i < 4; i++)
        NoSprite(&sEdgeIds[i]);
    for (i = 0; i < 2; i++)
    {
        if (sChipIds[i] < MAX_SPRITES)
            gSprites[sChipIds[i]].invisible = TRUE;
    }
    if (sSpotId < MAX_SPRITES)
        gSprites[sSpotId].invisible = TRUE;

    FillWindowPixelBuffer(WIN_LEFT, PIXEL_FILL(0));
    if (Listed(selected))
    {
        NumberOf(number, selected);
        if (item->seen)
        {
            species = NationalPokedexNumToSpeciesForm(item->dexNum);
            look = &sKDexTypes[GetSpeciesType(species, 0)];
        }
    }
    LoadPalette(look->pal, BG_PLTT_ID(PAL_SIDE), PLTT_SIZE_4BPP);
    LoadPalette(sDataPal, BG_PLTT_ID(PAL_DATA), sizeof(sDataPal));
    LoadPalette(&look->soft, BG_PLTT_ID(PAL_DATA) + D_SOFT, PLTT_SIZEOF(1));
    if (Listed(selected))
    {
        Print(WIN_LEFT, FONT_SMALL, 7, 81, D_SOFT, D_SHADOW, number);
        x = 7 + GetStringWidth(FONT_SMALL, number, 0) + 6;
        if (species != SPECIES_NONE)
        {
            const u8 *name = GetSpeciesName(species);

            Print(WIN_LEFT, GetFontIdToFit(name, FONT_NARROW, 0, 92 - x), x, 79, D_WHITE, D_SHADOW, name);
        }
        else
        {
            Print(WIN_LEFT, FONT_NARROW, x, 79, D_SOFT, D_SHADOW, gKDexText_NoData);
            Print(WIN_LEFT, FONT_NORMAL, 44 - GetStringWidth(FONT_NORMAL, sText_Question, 0) / 2, 14, D_GREY, D_NONE, sText_Question);
        }
    }
    CopyWindowToVram(WIN_LEFT, COPYWIN_FULL);

    if (species != SPECIES_NONE && sSpritesReady)
    {
        u32 lift = min(gSpeciesInfo[species].enemyMonElevation, 8) / 2;
        u32 spriteId = CreateMonSpriteFromNationalDexNumber(item->dexNum, PIC_X, PIC_Y - lift, 0);

        if (spriteId < MAX_SPRITES)
        {
            struct Sprite *pic = &gSprites[spriteId];

            // as the Pokédex's own list makes them: its other pages take this sprite over
            pic->oam.affineMode = ST_OAM_AFFINE_NORMAL;
            pic->oam.priority = 2;
            pic->subpriority = 4;
            pic->data[0] = 0;
            pic->data[1] = 0;
            pic->data[2] = species;
            pic->callback = SpriteCallbackDummy;
            sPokedexView->monSpriteIds[0] = spriteId;
            sPokedexView->selectedMonSpriteId = spriteId;
            FillPalette(look->outline, OBJ_PLTT_ID(OBJ_PAL_EDGE), PLTT_SIZE_4BPP);
            for (i = 0; i < 4; i++)
            {
                sEdgeIds[i] = CreateSprite(&sEdgeTemplate, PIC_X + sAround[i][0], PIC_Y - lift + sAround[i][1], 6);
                if (sEdgeIds[i] < MAX_SPRITES)
                {
                    gSprites[sEdgeIds[i]].oam.tileNum = pic->oam.tileNum;
                    gSprites[sEdgeIds[i]].sheetTileStart = pic->oam.tileNum;
                    gSprites[sEdgeIds[i]].oam.paletteNum = OBJ_PAL_EDGE;
                }
            }
            // a shadow only for the ones that cast it in battle: with the game's shadows as they are, those that float
            if (gSpeciesInfo[species].enemyMonElevation != 0 && sSpotId < MAX_SPRITES)
                gSprites[sSpotId].invisible = FALSE;
        }
        SetChip(0, GetSpeciesType(species, 0), 7, 127);
        if (GetSpeciesType(species, 1) != GetSpeciesType(species, 0))
            SetChip(1, GetSpeciesType(species, 1), 7 + 34, 127);
    }
}

void KuroniaDexList_Show(u32 selected)
{
    gPaletteFade.bufferTransferDisabled = TRUE;
    DrawStrip();
    DrawBar();
    DrawChosen(selected);
    DrawRows(selected);
    gPaletteFade.bufferTransferDisabled = FALSE;
}

void KuroniaDexList_Leave(void)
{
    u32 i;

    if (!sSpritesReady)
        return;
    for (i = 0; i < ROWS; i++)
        NoIcon(&sIconIds[i]);
    for (i = 0; i < 4; i++)
        NoSprite(&sEdgeIds[i]);
    for (i = 0; i < 2; i++)
        NoSprite(&sChipIds[i]);
    NoSprite(&sSpotId);
    FreeMonIconPalettes();
    FreeSpriteTilesByTag(TAG_CHIPS);
    FreeSpriteTilesByTag(TAG_SPOT);
    FreeSpritePaletteByTag(TAG_CHIPS);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetBgAttribute(0, BG_ATTR_PRIORITY, 0);     // as the Pokédex's other pages have them
    SetBgAttribute(1, BG_ATTR_PRIORITY, 1);
    sSpritesReady = FALSE;
}

s32 KuroniaDexList_Menu(void)
{
    static const u8 *const sMain[] = {gKDexText_BackToList, gKDexText_ListTop, gKDexText_ListBottom, gKDexText_Close};
    static const u8 *const sResults[] = {gKDexText_BackToList, gKDexText_ListTop, gKDexText_ListBottom, gKDexText_BackToDex, gKDexText_Close};
    s32 input;

    if (!sMenuOpen)
    {
        KuroniaDim(BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ, 14, 144);
        if (sPokedexView->isSearchResults)
            sMenuWindow = KuroniaButtonMenu(1, 15, MENU_TILES, sResults, NULL, ARRAY_COUNT(sResults), FALSE);
        else
            sMenuWindow = KuroniaButtonMenu(1, 15, MENU_TILES, sMain, NULL, ARRAY_COUNT(sMain), FALSE);
        sMenuOpen = TRUE;
        DoScheduledBgTilemapCopiesToVram();
        return KDEX_MENU_OPEN;
    }
    KuroniaButtons_Update();
    input = Menu_ProcessInputNoWrap();
    if (input == MENU_NOTHING_CHOSEN && JOY_NEW(START_BUTTON))
    {
        PlaySE(SE_SELECT);
        input = MENU_B_PRESSED;
    }
    DoScheduledBgTilemapCopiesToVram();
    if (input == MENU_NOTHING_CHOSEN)
        return KDEX_MENU_OPEN;
    KuroniaDim_Off();
    ClearStdWindowAndFrameToTransparent(sMenuWindow, FALSE);
    ClearWindowTilemap(sMenuWindow);
    RemoveWindow(sMenuWindow);
    CopyBgTilemapBufferToVram(1);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT2_BG2 | BLDCNT_TGT2_BD);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(7, 9));
    sMenuOpen = FALSE;
    return input == MENU_B_PRESSED ? KDEX_MENU_CLOSED : input;
}
