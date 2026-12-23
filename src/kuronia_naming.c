#include "global.h"
#include "kuronia_naming.h"
#include "battle.h"
#include "bg.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "gpu_regs.h"
#include "main.h"
#include "menu.h"
#include "menu_helpers.h"
#include "pokemon_storage_system.h"
#include "walda_phrase.h"
#include "naming_screen.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/event_objects.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// See kuronia_naming.h. The art comes from tools/kuronia/naming_screen.py.

// The window's palette (graphics/kuronia/naming/ui.pal); 1-7 are the keys' own colors.
enum { C_NONE, C_INK = 8, C_PALE, C_DARK, C_BAR, C_BAR_LIT, C_TAB_ON, C_TEAL, C_FILL };
enum { PAGE_UPPER, PAGE_LOWER, PAGE_SYMBOLS, PAGE_COUNT };
enum { FOOT_DELETE = PAGE_COUNT, FOOT_OK, FOOT_COUNT };     // the lower row: a tab per page, then these two

#define COLUMNS  13
#define ROWS     5
#define ROW_FOOT ROWS
#define KEY_X    16
#define KEY_Y    36
#define KEY_W    16
#define KEY_H    20
#define FOOT_Y   138
#define NAME_X   100
#define NAME_W   136
#define MAX_TEXT 16
#define TAG_CORNER 0xD7C0
#define TAG_PC     0xD7C1

static const u32 sBackdropGfx[] = INCBIN_U32("graphics/kuronia/naming/backdrop_tiles.4bpp");
static const u16 sBackdropMap[] = INCBIN_U16("graphics/kuronia/naming/backdrop.bin");
static const u16 sBackdropPal[] = INCBIN_U16("graphics/kuronia/naming/backdrop.gbapal");
static const u32 sKeysGfx[] = INCBIN_U32("graphics/kuronia/naming/keys.4bpp");         // 32x24: a key, a lit key
static const u16 sUiPal[] = INCBIN_U16("graphics/kuronia/naming/ui.gbapal");
static const u32 sCornerGfx[] = INCBIN_U32("graphics/kuronia/naming/corner.4bpp");
static const u16 sCornerPal[] = INCBIN_U16("graphics/kuronia/naming/corner.gbapal");
static const u32 sPcGfx[] = INCBIN_U32("graphics/kuronia/naming/pc.4bpp");
static const u16 sPcPal[] = INCBIN_U16("graphics/kuronia/naming/pc.gbapal");

// Global so that the translations' tables can name them (translations/*.txt).
const u8 gKNamingText_Player[] = _("Your name?");
const u8 gKNamingText_Rival[] = _("Rival's name?");
const u8 gKNamingText_Box[] = _("Box's name?");
const u8 gKNamingText_Mon[] = _("{STR_VAR_1}'s nickname?");
const u8 gKNamingText_Walda[] = _("Tell him the words.");
const u8 gKNamingText_Code[] = _("Enter code:");
const u8 gKNamingText_Delete[] = _("Delete");
const u8 gKNamingText_Ok[] = _("OK");

// Tessera's pages, with what this game's font has of them. A space is a blank key, which writes a space.
static const u8 sPages[PAGE_COUNT][ROWS][COLUMNS + 1] =
{
    [PAGE_UPPER]   = {_("ABCDEFGHIJ ,."), _("KLMNÑOPQRS '-"), _("TUVWXYZ    ¿?"), _("ÁÉÍÓÚÜ     ¡!"), _("0123456789   ")},
    [PAGE_LOWER]   = {_("abcdefghij ,."), _("klmnñopqrs '-"), _("tuvwxyz    ¿?"), _("áéíóúü     ¡!"), _("0123456789   ")},
    [PAGE_SYMBOLS] = {_(",.:;!?¡¿ ♂♀  "), _("“”‘’()…·~    "), _("%+-×/=&<>    "), _("ºª¥_         "), _("             ")},
};
static const u8 sTabLabels[PAGE_COUNT][4] = {_("ABC"), _("abc"), _("!?…")};
static const struct { const u8 *prompt; u8 maxChars; bool8 keepsText; } sAsks[] =
{
    [NAMING_SCREEN_PLAYER]     = {gKNamingText_Player, PLAYER_NAME_LENGTH, FALSE},
    [NAMING_SCREEN_BOX]        = {gKNamingText_Box, BOX_NAME_LENGTH, FALSE},
    [NAMING_SCREEN_CAUGHT_MON] = {gKNamingText_Mon, POKEMON_NAME_LENGTH, FALSE},
    [NAMING_SCREEN_NICKNAME]   = {gKNamingText_Mon, POKEMON_NAME_LENGTH, FALSE},
    [NAMING_SCREEN_WALDA]      = {gKNamingText_Walda, WALDA_PHRASE_LENGTH, TRUE},
    [NAMING_SCREEN_CODE]       = {gKNamingText_Code, CODE_NAME_LENGTH, FALSE},
    [NAMING_SCREEN_RIVAL]      = {gKNamingText_Rival, PLAYER_NAME_LENGTH, FALSE},
};
static const struct { u8 x, width; } sFoot[FOOT_COUNT] = { {16, 25}, {42, 25}, {68, 25}, {124, 50}, {175, 50} };

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 0 },
    { .bg = 1, .charBaseIndex = 2, .mapBaseIndex = 30, .priority = 1 },
};
static const struct WindowTemplate sWindows[] =
{
    { .bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = 1, .baseBlock = 1 },
    DUMMY_WIN_TEMPLATE
};
static const struct OamData sCornerOam = { .shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 0 };
static const union AnimCmd sCornerAnim0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sCornerAnim1[] = { ANIMCMD_FRAME(0, 1, .hFlip = TRUE), ANIMCMD_END };
static const union AnimCmd sCornerAnim2[] = { ANIMCMD_FRAME(0, 1, .vFlip = TRUE), ANIMCMD_END };
static const union AnimCmd sCornerAnim3[] = { ANIMCMD_FRAME(0, 1, .hFlip = TRUE, .vFlip = TRUE), ANIMCMD_END };
static const union AnimCmd *const sCornerAnims[] = { sCornerAnim0, sCornerAnim1, sCornerAnim2, sCornerAnim3 };
static const struct SpriteTemplate sCornerTemplate =
{
    .tileTag = TAG_CORNER, .paletteTag = TAG_CORNER, .oam = &sCornerOam, .anims = sCornerAnims,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};
static const struct OamData sPcOam = { .shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 0 };
static const struct SpriteTemplate sPcTemplate =
{
    .tileTag = TAG_PC, .paletteTag = TAG_PC, .oam = &sPcOam, .anims = gDummySpriteAnimTable,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};

static EWRAM_DATA struct
{
    u8 text[MAX_TEXT + 1];
    u8 *dest;
    MainCallback returnCallback;
    u32 personality;
    u16 species;        // or the player's gender
    u8 ask;
    u8 maxChars;
    u8 length;
    u8 page;
    u8 row, column;     // on the lower row, `column` is which of its five
    u8 lastColumn;      // the column left to reach the lower row: going back up returns to it
    u8 corners[4];
    u8 pulse;
    bool8 leaving;
} sN = {0};

static void Text(u8 font, s32 x, s32 y, u8 color, const u8 *string)
{
    u8 colors[3] = {TEXT_COLOR_TRANSPARENT, color, TEXT_COLOR_TRANSPARENT};

    AddTextPrinterParameterized3(0, font, x, y, colors, TEXT_SKIP_DRAW, string);
}

static void Capsule(s32 x, s32 y, s32 width, s32 height, u8 fill, u8 edge)
{
    FillWindowPixelRect(0, PIXEL_FILL(edge), x + 2, y, width - 4, height);
    FillWindowPixelRect(0, PIXEL_FILL(edge), x, y + 2, width, height - 4);
    FillWindowPixelRect(0, PIXEL_FILL(edge), x + 1, y + 1, width - 2, height - 2);
    FillWindowPixelRect(0, PIXEL_FILL(fill), x + 2, y + 1, width - 4, height - 2);
    FillWindowPixelRect(0, PIXEL_FILL(fill), x + 1, y + 2, width - 2, height - 4);
}

static void DrawKey(u32 row, u32 column)
{
    bool32 lit = (sN.row == row && sN.column == column);
    s32 x = KEY_X + column * KEY_W, y = KEY_Y + row * KEY_H;
    u8 text[2] = {sPages[sN.page][row][column], EOS};

    BlitBitmapRectToWindow(0, (const u8 *)sKeysGfx, lit ? 16 : 0, 0, 32, 24, x, y, KEY_W, KEY_H);
    if (text[0] != CHAR_SPACE)
        Text(FONT_NORMAL, x + (KEY_W - GetStringWidth(FONT_NORMAL, text, 0)) / 2, y + 2, lit ? C_DARK : C_INK, text);
}

static void DrawFoot(void)
{
    u32 i;

    for (i = 0; i < FOOT_COUNT; i++)
    {
        bool32 on = (sN.row == ROW_FOOT && sN.column == i);
        const u8 *label = i == FOOT_DELETE ? gKNamingText_Delete : i == FOOT_OK ? gKNamingText_Ok : sTabLabels[i];
        u8 font = GetFontIdToFit(label, FONT_SMALL, 0, sFoot[i].width - 4);

        FillWindowPixelRect(0, PIXEL_FILL(C_NONE), sFoot[i].x, FOOT_Y, sFoot[i].width, KEY_H);
        if (i < PAGE_COUNT)
            Capsule(sFoot[i].x, FOOT_Y, sFoot[i].width - 1, KEY_H, i == sN.page ? C_TAB_ON : C_FILL, i == sN.page ? C_INK : C_TEAL);
        else
            Capsule(sFoot[i].x, FOOT_Y, sFoot[i].width - 1, KEY_H, on ? C_PALE : C_FILL, C_PALE);
        Text(font, sFoot[i].x + (sFoot[i].width - 1 - GetStringWidth(font, label, 0)) / 2, FOOT_Y + 3,
             (on && i >= PAGE_COUNT) ? C_DARK : (i < PAGE_COUNT && i != sN.page) ? C_PALE : C_INK, label);
    }
}

// The prompt, how much is written, and one bar per character with what is written over them.
static void DrawHead(void)
{
    u8 text[32];
    u8 *end;
    u32 i, pitch = min(16, NAME_W / sN.maxChars);

    FillWindowPixelRect(0, PIXEL_FILL(C_NONE), NAME_X - 2, 0, DISPLAY_WIDTH - NAME_X + 2, 34);
    StringCopy(gStringVar4, sAsks[sN.ask].prompt);      // the copy is the translation, where there is one
    StringExpandPlaceholders(text, gStringVar4);
    Text(GetFontIdToFit(text, FONT_SMALL, 0, 108), NAME_X, 0, C_INK, text);
    end = ConvertIntToDecimalStringN(text, sN.length, STR_CONV_MODE_LEFT_ALIGN, 2);
    *end++ = CHAR_SLASH;
    ConvertIntToDecimalStringN(end, sN.maxChars, STR_CONV_MODE_LEFT_ALIGN, 2);
    Text(FONT_SMALL, DISPLAY_WIDTH - 4 - GetStringWidth(FONT_SMALL, text, 0), 0, C_PALE, text);
    for (i = 0; i < sN.maxChars; i++)
    {
        s32 x = NAME_X + i * pitch;

        FillWindowPixelRect(0, PIXEL_FILL(i == sN.length ? C_BAR_LIT : C_BAR), x, 29, pitch - 3, 2);
        if (i < sN.length)
        {
            text[0] = sN.text[i];
            text[1] = EOS;
            Text(FONT_NORMAL, x + (pitch - 3 - GetStringWidth(FONT_NORMAL, text, 0)) / 2, 13, C_INK, text);
        }
    }
}

static void DrawAll(void)
{
    u32 row, column;

    FillWindowPixelBuffer(0, PIXEL_FILL(C_NONE));
    DrawHead();
    for (row = 0; row < ROWS; row++)
        for (column = 0; column < COLUMNS; column++)
            DrawKey(row, column);
    // the brackets at the keys' sides
    FillWindowPixelRect(0, PIXEL_FILL(C_PALE), 9, 44, 1, 106);
    FillWindowPixelRect(0, PIXEL_FILL(C_PALE), 230, 44, 1, 106);
    FillWindowPixelRect(0, PIXEL_FILL(C_PALE), 10, 42, 3, 1);
    FillWindowPixelRect(0, PIXEL_FILL(C_PALE), 10, 151, 3, 1);
    FillWindowPixelRect(0, PIXEL_FILL(C_PALE), 227, 42, 3, 1);
    FillWindowPixelRect(0, PIXEL_FILL(C_PALE), 227, 151, 3, 1);
    DrawFoot();
    CopyWindowToVram(0, COPYWIN_GFX);
}

static void PlaceCorners(void)
{
    s32 x, y, width, height, out = (sN.pulse / 24) % 2;
    u32 i;

    if (sN.row == ROW_FOOT)
        x = sFoot[sN.column].x, y = FOOT_Y, width = sFoot[sN.column].width - 1, height = KEY_H;
    else
        x = KEY_X + sN.column * KEY_W, y = KEY_Y + sN.row * KEY_H, width = KEY_W, height = KEY_H;
    for (i = 0; i < 4; i++)
    {
        struct Sprite *sprite = &gSprites[sN.corners[i]];

        sprite->x = (i % 2) ? x + width + 1 - 4 + out : x - 2 + 4 - out;
        sprite->y = (i / 2) ? y + height + 1 - 4 + out : y - 2 + 4 - out;
    }
}

static void MoveTo(u32 row, u32 column)
{
    u32 oldRow = sN.row, oldColumn = sN.column;

    sN.row = row;
    sN.column = column;
    if (oldRow != ROW_FOOT)
        DrawKey(oldRow, oldColumn);
    if (row != ROW_FOOT)
        DrawKey(row, column);
    DrawFoot();
    CopyWindowToVram(0, COPYWIN_GFX);
    sN.pulse = 0;
    PlaceCorners();
    PlaySE(SE_SELECT);
}

static void SetPage(u32 page)
{
    sN.page = page % PAGE_COUNT;
    DrawAll();
    PlaySE(SE_WIN_OPEN);
}

static void Write(u8 character)
{
    if (sN.length >= sN.maxChars)
    {
        PlaySE(SE_FAILURE);
        return;
    }
    sN.text[sN.length++] = character;
    sN.text[sN.length] = EOS;
    DrawHead();
    CopyWindowToVram(0, COPYWIN_GFX);
    PlaySE(SE_SELECT);
    if (sN.length == sN.maxChars)       // full: to OK, as the game does
        MoveTo(ROW_FOOT, FOOT_OK);
}

static void Delete(void)
{
    if (sN.length == 0)
        return;
    sN.text[--sN.length] = EOS;
    DrawHead();
    CopyWindowToVram(0, COPYWIN_GFX);
    PlaySE(SE_BALL);
}

// What was written goes to the caller's buffer, unless nothing was: then the buffer keeps what it had (a species'
// name for a nickname, the default for a player).
static void Accept(void)
{
    while (sN.length > 0 && sN.text[sN.length - 1] == CHAR_SPACE)
        sN.text[--sN.length] = EOS;
    if (sN.length > 0)
        StringCopy(sN.dest, sN.text);
    sN.leaving = TRUE;
    PlaySE(SE_SELECT);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
}

static u32 FootUnder(u32 column)
{
    return column < 2 ? 0 : column < 4 ? 1 : column < 7 ? 2 : column < 10 ? FOOT_DELETE : FOOT_OK;
}

static void HandleInput(void)
{
    if (JOY_NEW(A_BUTTON))
    {
        if (sN.row != ROW_FOOT)
            Write(sPages[sN.page][sN.row][sN.column]);
        else if (sN.column < PAGE_COUNT)
            SetPage(sN.column);
        else if (sN.column == FOOT_DELETE)
            Delete();
        else
            Accept();
    }
    else if (JOY_NEW(B_BUTTON))
        Delete();
    else if (JOY_NEW(SELECT_BUTTON) || JOY_NEW(R_BUTTON))
        SetPage(sN.page + 1);
    else if (JOY_NEW(L_BUTTON))
        SetPage(sN.page + PAGE_COUNT - 1);
    else if (JOY_NEW(START_BUTTON))
        MoveTo(ROW_FOOT, FOOT_OK);
    else if (JOY_REPEAT(DPAD_UP) || JOY_REPEAT(DPAD_DOWN))
    {
        s32 row = sN.row + (JOY_REPEAT(DPAD_UP) ? -1 : 1);

        if (row < 0)
            row = ROW_FOOT;
        else if (row > ROW_FOOT)
            row = 0;
        if (row == ROW_FOOT)
        {
            sN.lastColumn = sN.column;
            MoveTo(ROW_FOOT, FootUnder(sN.column));
        }
        else if (sN.row == ROW_FOOT)
            MoveTo(row, FootUnder(sN.lastColumn) == sN.column ? sN.lastColumn : sFoot[sN.column].x / KEY_W);
        else
            MoveTo(row, sN.column);
    }
    else if (JOY_REPEAT(DPAD_LEFT) || JOY_REPEAT(DPAD_RIGHT))
    {
        s32 count = sN.row == ROW_FOOT ? FOOT_COUNT : COLUMNS;

        MoveTo(sN.row, (sN.column + count + (JOY_REPEAT(DPAD_LEFT) ? -1 : 1)) % count);
    }
}

static void Leave(void)
{
    MainCallback callback = sN.returnCallback;

    if (sN.ask == NAMING_SCREEN_PLAYER)
        SeedRngAndSetTrainerId();
    if (sN.ask == NAMING_SCREEN_CAUGHT_MON && CalculatePlayerPartyCount() < PARTY_SIZE)
        callback = BattleMainCB2;
    FreeAllWindowBuffers();
    ResetSpriteData();
    FreeAllSpritePalettes();
    SetMainCallback2(callback);
}

static void CB2_KNaming(void)
{
    if (sN.leaving)
    {
        if (!gPaletteFade.active)
        {
            Leave();
            return;
        }
    }
    else if (!gPaletteFade.active)
    {
        HandleInput();
        sN.pulse++;
        PlaceCorners();
    }
    RunTasks();
    RunTextPrinters();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB_KNaming(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

// The picture of what is named, on the banner.
static void CreatePicture(void)
{
    u8 spriteId;

    switch (sN.ask)
    {
    case NAMING_SCREEN_PLAYER:
        spriteId = CreateObjectGraphicsSprite(GetRivalAvatarGraphicsIdByStateIdAndGender(PLAYER_AVATAR_STATE_NORMAL, (enum Gender)sN.species), SpriteCallbackDummy, 46, 16, 0);
        break;
    case NAMING_SCREEN_RIVAL:
        spriteId = CreateObjectGraphicsSprite(GetRivalAvatarGraphicsIdByStateIdAndGender(PLAYER_AVATAR_STATE_NORMAL, (enum Gender)(sN.species ^ 1)), SpriteCallbackDummy, 46, 16, 0);
        break;
    case NAMING_SCREEN_WALDA:
        spriteId = CreateObjectGraphicsSprite(OBJ_EVENT_GFX_MAN_1, SpriteCallbackDummy, 46, 16, 0);
        break;
    case NAMING_SCREEN_CODE:
        spriteId = CreateObjectGraphicsSprite(OBJ_EVENT_GFX_MYSTERY_GIFT_MAN, SpriteCallbackDummy, 46, 16, 0);
        break;
    case NAMING_SCREEN_CAUGHT_MON:
    case NAMING_SCREEN_NICKNAME:
        LoadMonIconPalettes();
        spriteId = CreateMonIcon(sN.species, SpriteCallbackDummy, 46, 16, 0, sN.personality);
        break;
    default:
        {
            struct SpriteSheet sheet = {(const u8 *)sPcGfx, sizeof(sPcGfx), TAG_PC};
            struct SpritePalette palette = {sPcPal, TAG_PC};

            LoadSpriteSheet(&sheet);
            LoadSpritePalette(&palette);
            spriteId = CreateSprite(&sPcTemplate, 46, 17, 0);
        }
        break;
    }
    if (spriteId < MAX_SPRITES)
        gSprites[spriteId].oam.priority = 0;
}

static void CB2_KNamingInit(void)
{
    struct SpriteSheet sheet = {(const u8 *)sCornerGfx, sizeof(sCornerGfx), TAG_CORNER};
    struct SpritePalette palette = {sCornerPal, TAG_CORNER};
    u16 *map;
    u32 i;

    SetVBlankHBlankCallbacksToNull();
    ResetVramOamAndBgCntRegs();
    ClearScheduledBgCopiesToVram();
    ScanlineEffect_Stop();
    ResetPaletteFade();
    gPaletteFade.bufferTransferDisabled = TRUE;
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetTasks();
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    ResetAllBgsCoordinates();
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    LoadPalette(sBackdropPal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
    LoadPalette(sUiPal, BG_PLTT_ID(1), PLTT_SIZE_4BPP);
    CpuCopy32(sBackdropGfx, (void *)BG_CHAR_ADDR(2), sizeof(sBackdropGfx));
    map = (u16 *)BG_SCREEN_ADDR(30);
    for (i = 0; i < 30 * 20; i++)
        map[(i / 30) * 32 + i % 30] = sBackdropMap[i];
    LoadSpriteSheet(&sheet);
    LoadSpritePalette(&palette);
    for (i = 0; i < 4; i++)
    {
        sN.corners[i] = CreateSprite(&sCornerTemplate, 0, 0, 0);
        StartSpriteAnim(&gSprites[sN.corners[i]], i);
    }
    if (sN.ask == NAMING_SCREEN_CAUGHT_MON || sN.ask == NAMING_SCREEN_NICKNAME)
        StringCopy(gStringVar1, GetSpeciesName(sN.species));
    CreatePicture();
    PutWindowTilemap(0);
    DrawAll();
    PlaceCorners();
    ScheduleBgCopyTilemapToVram(0);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    ShowBg(1);
    gPaletteFade.bufferTransferDisabled = FALSE;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_KNaming);
    SetMainCallback2(CB2_KNaming);
}

void KNaming_Open(u8 templateNum, u8 *destBuffer, u16 monSpeciesOrPlayerGender, u16 monGender, u32 monPersonality, MainCallback returnCallback)
{
    memset(&sN, 0, sizeof(sN));
    sN.ask = templateNum < ARRAY_COUNT(sAsks) ? templateNum : NAMING_SCREEN_PLAYER;
    sN.dest = destBuffer;
    sN.returnCallback = returnCallback;
    sN.species = monSpeciesOrPlayerGender;
    sN.personality = monPersonality;
    sN.maxChars = min(sAsks[sN.ask].maxChars, MAX_TEXT);
    if (sAsks[sN.ask].keepsText)
    {
        StringCopyN(sN.text, destBuffer, sN.maxChars);
        sN.text[sN.maxChars] = EOS;
        sN.length = StringLength(sN.text);
    }
    if (templateNum == NAMING_SCREEN_PLAYER)
        StartTimer1();
    SetMainCallback2(CB2_KNamingInit);
}
