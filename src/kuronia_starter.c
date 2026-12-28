#include "global.h"
#include "kuronia_challenge.h"
#include "kuronia_dex.h"
#include "constants/characters.h"
#include "kuronia_starter.h"
#include "kuronia_gfx.h"
#include "kuronia_lang.h"
#include "kuronia_bag.h"
#include "bg.h"
#include "decompress.h"
#include "event_data.h"
#include "gpu_regs.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "palette.h"
#include "pokedex.h"
#include "pokemon.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "starter_choose.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// See kuronia_starter.h. The sketch is tools/title_mock/ui_mocks.py's "inicial".

#include "data/kuronia_starter_field.h"

#define COUNT       3
#define TAG_PICS    0x7C00      // and the two after it
#define TAG_OUTLINE 0x7C03
#define TAG_TYPE    0x7C04
#define PIC_TILES   64
#define NUM_TYPE_CHIPS  21      // a language's, in type_chips.png
#define CARD_WIDTH  98
#define SLIDE       8           // frames that a change of choice takes

enum { PAL_FIELD, PAL_CARD };
enum { WIN_CARD, WIN_BAR };
enum { C_NONE, C_HEAD, C_ACCENT, C_SOFT, C_WHITE, C_DARK };

const u8 gKStarterText_Choose[] = _("Birch is in trouble! Choose one!");
const u8 gKStarterText_Confirm[] = _("Do you choose {STR_VAR_1}?");
// The Pokédex's categories, which have no translation of their own, without the word "Pokémon"
const u8 gKStarterText_Category1[] = _("Wood Gecko");
const u8 gKStarterText_Category2[] = _("Chick");
const u8 gKStarterText_Category3[] = _("Mud Fish");

static const u16 sTypeChipsPal[] = INCBIN_U16("graphics/kuronia/summary/type_chips.gbapal");
static const u32 sTypeChipsGfx[] = INCBIN_U32("graphics/kuronia/summary/type_chips.4bpp");

struct KStarter
{
    u16 fieldMap[BG_SCREEN_SIZE / 2], menuMap[BG_SCREEN_SIZE / 2];
    u8 chosen;
    u8 slide;               // frames left of it
    u8 picIds[COUNT];
    s16 from[COUNT];
    u8 outlineIds[4];
    u8 typeId;
    u16 outlineTile, typeTile;
};

static EWRAM_DATA struct KStarter *sStarter = NULL;

// Where each one stands, by which is chosen: the middle of its strip at its height.
static const u8 sPicX[COUNT][COUNT] = {{58, 147, 209}, {31, 120, 209}, {31, 93, 182}};
#define PIC_Y_CHOSEN    67
#define PIC_Y           70

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 1 },
    { .bg = 1, .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 0 },
    { .bg = 2, .charBaseIndex = 2, .mapBaseIndex = 29, .priority = 3 },
};

static const struct WindowTemplate sWindows[] =
{
    [WIN_CARD] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 13, .width = 30, .height = 5, .paletteNum = PAL_CARD, .baseBlock = 0x27 },
    [WIN_BAR] = { .bg = 0, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = PAL_CARD, .baseBlock = 0xBD },
    DUMMY_WIN_TEMPLATE,
};

static const struct OamData sOamPic = { .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2 };
static const struct OamData sOamType = { .shape = SPRITE_SHAPE(32x16), .size = SPRITE_SIZE(32x16), .priority = 1 };
static const struct SpriteTemplate sPicTemplate = { .tileTag = TAG_PICS, .paletteTag = TAG_PICS, .oam = &sOamPic, .anims = gDummySpriteAnimTable, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy };
static const struct SpriteTemplate sTypeTemplate = { .tileTag = TAG_TYPE, .paletteTag = TAG_TYPE, .oam = &sOamType, .anims = gDummySpriteAnimTable, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy };

static void Task_Choose(u8 taskId);

static void SetColor(u32 index, u16 color)
{
    gPlttBufferUnfaded[index] = color;
    if (!gPaletteFade.active)
        gPlttBufferFaded[index] = color;
}

// t of 256 parts of b
static u16 Mix(u16 a, u16 b, u32 t)
{
    u32 r = (GET_R(a) * (256 - t) + GET_R(b) * t) >> 8, g = (GET_G(a) * (256 - t) + GET_G(b) * t) >> 8, bl = (GET_B(a) * (256 - t) + GET_B(b) * t) >> 8;

    return RGB(r, g, bl);
}

static u32 *ObjTiles(u32 tile)
{
    return (u32 *)(OBJ_VRAM0 + tile * TILE_SIZE_4BPP);
}

static void Print(u8 windowId, u32 font, s32 x, s32 y, u32 color, const u8 *text)
{
    u8 colors[3] = {TEXT_COLOR_TRANSPARENT, color, C_DARK};

    AddTextPrinterParameterized4(windowId, font, x, y, 0, 0, colors, TEXT_SKIP_DRAW, text);
}

static void DrawBar(const u8 *text)
{
    FillWindowPixelBuffer(WIN_BAR, PIXEL_FILL(0));
    Print(WIN_BAR, GetFontIdToFit(text, FONT_NORMAL, 0, 224), 8, 1, C_WHITE, text);
    CopyWindowToVram(WIN_BAR, COPYWIN_GFX);
}

static s32 CardX(void)
{
    return sPicX[sStarter->chosen][sStarter->chosen] - CARD_WIDTH / 2;
}

static void HideCard(void)
{
    u32 i;

    FillWindowPixelBuffer(WIN_CARD, PIXEL_FILL(0));
    CopyWindowToVram(WIN_CARD, COPYWIN_GFX);
    gSprites[sStarter->typeId].invisible = TRUE;
    for (i = 0; i < 4; i++)
        gSprites[sStarter->outlineIds[i]].invisible = TRUE;
}

// Name, category and type of the chosen one, and its outline.
static void ShowCard(void)
{
    static const u8 *const sCategories[COUNT] = {gKStarterText_Category1, gKStarterText_Category2, gKStarterText_Category3};
    static const s8 sAround[4][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
    u32 species = GetStarterPokemon(sStarter->chosen), type = GetSpeciesType(species, 0), i;
    struct Sprite *pic = &gSprites[sStarter->picIds[sStarter->chosen]];
    const u32 *src = ObjTiles(pic->oam.tileNum);
    u32 *dest = ObjTiles(sStarter->outlineTile);
    s32 x = CardX();

    for (i = 0; i < PIC_TILES * 8; i++)
        dest[i] = (src[i] | src[i] >> 1 | src[i] >> 2 | src[i] >> 3) & 0x11111111;
    for (i = 0; i < 4; i++)
    {
        gSprites[sStarter->outlineIds[i]].x = pic->x + sAround[i][0];
        gSprites[sStarter->outlineIds[i]].y = pic->y + sAround[i][1];
        gSprites[sStarter->outlineIds[i]].invisible = FALSE;
    }

    FillWindowPixelBuffer(WIN_CARD, PIXEL_FILL(0));
    KuroniaCard(WIN_CARD, x, 0, CARD_WIDTH, 34, 15, C_HEAD, C_DARK, C_ACCENT);
    Print(WIN_CARD, FONT_NORMAL, x + 7, 0, C_WHITE, GetSpeciesName(species));
    {
        // in a Randomlocke the three are other species (kuronia_challenge.h): the category is the species' own
        const u8 *category = sCategories[sStarter->chosen];

        if (KChallenge_Random())
        {
            category = KuroniaSpeciesText(SpeciesToNationalPokedexNum(species), KDEX_NAME);
            if (category == NULL)
                category = GetSpeciesCategory(species);
            else if (category[0] == CHAR_P && category[7] == CHAR_SPACE)     // "Pokémon Luminiscente": its kind alone, as the three of always have it
                category += 8;
        }

        Print(WIN_CARD, GetFontIdToFit(category, FONT_SMALL, 0, 52), x + 7, 18, C_SOFT, category);
    }
    CopyWindowToVram(WIN_CARD, COPYWIN_GFX);

    if (type >= NUM_TYPE_CHIPS)
        type = TYPE_NORMAL;
    if (gKuroniaLanguage != KLANG_SPANISH)
        type += NUM_TYPE_CHIPS;
    CpuCopy32(&sTypeChipsGfx[type * 64], ObjTiles(sStarter->typeTile), 8 * TILE_SIZE_4BPP);
    gSprites[sStarter->typeId].x = x + 61 + 16;
    gSprites[sStarter->typeId].y = 104 + 17 + 8;
    gSprites[sStarter->typeId].invisible = FALSE;
}

// The ground, and everyone's colors: only the chosen one has all of its own.
static void DrawGround(void)
{
    u32 i, j;
    u16 type = sTypeColors[sStarter->chosen];

    CpuCopy16(sFieldMaps[sStarter->chosen], sStarter->fieldMap, sizeof(sFieldMaps[0]));
    ScheduleBgCopyTilemapToVram(2);
    for (i = 0; i < 16; i++)
        SetColor(BG_PLTT_ID(PAL_FIELD) + i, sFieldPals[sStarter->chosen][i]);
    SetColor(BG_PLTT_ID(PAL_CARD) + C_HEAD, Mix(RGB(1, 1, 3), type, 115));
    SetColor(BG_PLTT_ID(PAL_CARD) + C_ACCENT, Mix(type, RGB_WHITE, 141));
    SetColor(OBJ_PLTT_ID(IndexOfSpritePaletteTag(TAG_OUTLINE)) + 1, Mix(type, RGB_WHITE, 205));
    for (i = 0; i < COUNT; i++)
    {
        const u16 *palette = GetMonSpritePalFromSpecies(GetStarterPokemon(i), FALSE, FALSE);
        u32 place = OBJ_PLTT_ID(gSprites[sStarter->picIds[i]].oam.paletteNum);

        for (j = 1; j < 16; j++)
            SetColor(place + j, i == sStarter->chosen ? palette[j] : Mix(palette[j], RGB_BLACK, 128));
        gSprites[sStarter->picIds[i]].subpriority = (i == sStarter->chosen) ? 1 : 8;
    }
}

static void PlacePics(void)
{
    u32 i;

    for (i = 0; i < COUNT; i++)
    {
        struct Sprite *sprite = &gSprites[sStarter->picIds[i]];
        s32 to = sPicX[sStarter->chosen][i];

        sprite->x = to + (sStarter->from[i] - to) * sStarter->slide / SLIDE;
        sprite->y = (i == sStarter->chosen) ? PIC_Y_CHOSEN : PIC_Y;
    }
}

static void Task_Leave(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    FreeAllWindowBuffers();
    Free(sStarter);
    sStarter = NULL;
    DestroyTask(taskId);
    SetMainCallback2(gMain.savedCallback);
}

static void Task_Confirm(u8 taskId)
{
    switch (Menu_ProcessInputNoWrapClearOnChoose())
    {
    case 0:
        KuroniaDim_Off();
        gSpecialVar_Result = sStarter->chosen;
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_Leave;
        break;
    case 1:
    case MENU_B_PRESSED:
        PlaySE(SE_SELECT);
        KuroniaDim_Off();
        DrawBar(gKStarterText_Choose);
        gTasks[taskId].func = Task_Choose;
        break;
    }
}

static void Ask(u8 taskId)
{
    struct WindowTemplate window = { .bg = 1, .tilemapLeft = 24, .tilemapTop = 13, .width = 5, .height = 4, .paletteNum = 15, .baseBlock = 0x200 };

    if (sStarter->chosen == COUNT - 1)
        window.tilemapLeft = 1;         // its card is at the right
    PlaySE(SE_SELECT);
    PlayCry_Normal(GetStarterPokemon(sStarter->chosen), 0);
    StringCopy(gStringVar1, GetSpeciesName(GetStarterPokemon(sStarter->chosen)));
    StringExpandPlaceholders(gStringVar4, gKStarterText_Confirm);
    DrawBar(gStringVar4);
    KuroniaDim(BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ, 0, 144);
    CreateYesNoMenu(&window, 1, 13, 0);
    gTasks[taskId].func = Task_Confirm;
}

static void Change(s32 step)
{
    s32 to = sStarter->chosen + step;
    u32 i;

    if (to < 0 || to >= COUNT)
        return;
    PlaySE(SE_SELECT);
    for (i = 0; i < COUNT; i++)
        sStarter->from[i] = gSprites[sStarter->picIds[i]].x;
    HideCard();
    sStarter->chosen = to;
    sStarter->slide = SLIDE;
    DrawGround();
}

static void Task_Choose(u8 taskId)
{
    if (sStarter->slide != 0)
    {
        sStarter->slide--;
        PlacePics();
        if (sStarter->slide == 0)
            ShowCard();
        return;
    }
    if (gPaletteFade.active)
        return;
    if (JOY_NEW(A_BUTTON))
        Ask(taskId);
    else if (JOY_NEW(DPAD_LEFT))
        Change(-1);
    else if (JOY_NEW(DPAD_RIGHT))
        Change(1);
}

static void CB2_KStarter(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB_KStarter(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

void CB2_KStarter_Open(void)
{
    static const u16 sCardColors[] = {RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(17, 19, 22), RGB(31, 31, 31), RGB(1, 1, 2)};
    static const u16 sBlank[16] = {0};
    void *buffer;
    struct SpriteSheet sheet;
    struct SpritePalette palette;
    struct SpriteTemplate template = sPicTemplate;
    u32 i;

    SetVBlankHBlankCallbacksToNull();
    ResetVramOamAndBgCntRegs();
    ClearScheduledBgCopiesToVram();
    ScanlineEffect_Stop();
    ResetPaletteFade();
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetTasks();

    sStarter = AllocZeroed(sizeof(*sStarter));
    sStarter->chosen = 1;
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    SetBgTilemapBuffer(1, sStarter->menuMap);
    SetBgTilemapBuffer(2, sStarter->fieldMap);
    ResetAllBgsCoordinates();
    LoadBgTiles(2, sFieldTiles, sizeof(sFieldTiles), 0);
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    KBag_LoadFrames();          // the yes and no's letters
    LoadPalette(sCardColors, BG_PLTT_ID(PAL_CARD), sizeof(sCardColors));
    PutWindowTilemap(WIN_CARD);
    PutWindowTilemap(WIN_BAR);

    buffer = Alloc(MON_PIC_SIZE * MAX_MON_PIC_FRAMES);
    for (i = 0; i < COUNT; i++)
    {
        LoadSpecialPokePic(buffer, GetStarterPokemon(i), 0, TRUE);
        sheet.data = buffer;
        sheet.size = PIC_TILES * TILE_SIZE_4BPP;
        sheet.tag = TAG_PICS + i;
        LoadSpriteSheet(&sheet);
        palette.data = sBlank;
        palette.tag = TAG_PICS + i;
        LoadSpritePalette(&palette);
        template.tileTag = template.paletteTag = TAG_PICS + i;
        sStarter->picIds[i] = CreateSprite(&template, 0, 0, 8);
    }
    sheet.data = buffer;        // only to have the tiles
    sheet.tag = TAG_OUTLINE;
    sStarter->outlineTile = LoadSpriteSheet(&sheet);
    palette.tag = TAG_OUTLINE;
    LoadSpritePalette(&palette);
    template.tileTag = template.paletteTag = TAG_OUTLINE;
    for (i = 0; i < 4; i++)
        sStarter->outlineIds[i] = CreateSprite(&template, 0, 0, 2);
    Free(buffer);
    sheet.data = sTypeChipsGfx;
    sheet.size = 8 * TILE_SIZE_4BPP;
    sheet.tag = TAG_TYPE;
    sStarter->typeTile = LoadSpriteSheet(&sheet);
    palette.data = sTypeChipsPal;
    palette.tag = TAG_TYPE;
    LoadSpritePalette(&palette);
    sStarter->typeId = CreateSprite(&sTypeTemplate, 0, 0, 0);

    DrawGround();
    PlacePics();
    ShowCard();
    DrawBar(gKStarterText_Choose);
    ScheduleBgCopyTilemapToVram(0);
    ScheduleBgCopyTilemapToVram(1);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    ShowBg(1);
    ShowBg(2);
    CreateTask(Task_Choose, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_KStarter);
    SetMainCallback2(CB2_KStarter);
}
