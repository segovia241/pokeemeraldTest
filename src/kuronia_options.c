#include "global.h"
#include "kuronia_options.h"
#include "kuronia_gfx.h"
#include "kuronia_lang.h"
#include "bg.h"
#include "gpu_regs.h"
#include "main.h"
#include "menu.h"
#include "menu_helpers.h"
#include "m4a.h"
#include "pokemon.h"
#include "palette.h"
#include "rtc.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "text_window.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// See kuronia_options.h.

// The screen's palette: the save screen's (tools/kuronia/save_screen.py)
enum { C_NONE, C_BACK, C_BOX, C_BACK2, C_SLANT, C_MARK_A, C_MARK_B, C_PANEL, C_BAND, C_EDGE, C_WHITE, C_SOFT, C_LIT, C_LIT_BAND, C_LIT_EDGE, C_SHADOW };
enum { OPT_TEXT_SPEED, OPT_BATTLE_SCENE, OPT_BATTLE_STYLE, OPT_SOUND, OPT_BUTTON_MODE, OPT_FONT, OPT_LANGUAGE, OPT_COUNT, ROW_CARDS = OPT_COUNT };

#define PAL_SCREEN  13
#define TAG_ICON    0xD7B2
#define MAX_CHOICES 3

static const u32 sBackdropGfx[] = INCBIN_U32("graphics/kuronia/options/backdrop.4bpp");
static const u16 sBackdropPal[] = INCBIN_U16("graphics/kuronia/save/backdrop.gbapal");
static const u32 sIconGfx[] = INCBIN_U32("graphics/kuronia/pause/options.4bpp");       // its second half is the lit one
static const u16 sIconPal[] = INCBIN_U16("graphics/kuronia/pause/pause_chosen.gbapal");

// Global so that the translations' tables can name them (translations/*.txt).
const u8 gKOptionsText_Title[] = _("Options");
const u8 gKOptionsText_TextSpeed[] = _("Text Speed");
const u8 gKOptionsText_BattleScene[] = _("Battle Scene");
const u8 gKOptionsText_BattleStyle[] = _("Battle Style");
const u8 gKOptionsText_Sound[] = _("Sound");
const u8 gKOptionsText_ButtonMode[] = _("Button Mode");
const u8 gKOptionsText_Frame[] = _("Font");
const u8 gKOptionsText_FontEmerald[] = _("Classic");     // Emerald's own
const u8 gKOptionsText_FontNarrow[] = _("Narrow");
const u8 gKOptionsText_FontSmall[] = _("Small");
const u8 gKOptionsText_Language[] = _("Language");
const u8 gKOptionsText_Slow[] = _("Slow");
const u8 gKOptionsText_Mid[] = _("Mid");
const u8 gKOptionsText_Fast[] = _("Fast");
const u8 gKOptionsText_On[] = _("On");
const u8 gKOptionsText_Off[] = _("Off");
const u8 gKOptionsText_Shift[] = _("Shift");
const u8 gKOptionsText_Set[] = _("Set");
const u8 gKOptionsText_Mono[] = _("Mono");
const u8 gKOptionsText_Stereo[] = _("Stereo");
const u8 gKOptionsText_Normal[] = _("Normal");
const u8 gKOptionsText_LR[] = _("LR");
const u8 gKOptionsText_LEqualsA[] = _("L=A");
const u8 gKOptionsText_Type[] = _("Type {STR_VAR_1}");
const u8 gKOptionsText_English[] = _("English");
const u8 gKOptionsText_Spanish[] = _("Español");
const u8 gKOptionsText_HelpTextSpeed[] = _("How fast the letters of a message appear.");
const u8 gKOptionsText_HelpBattleScene[] = _("Whether moves show their animations.");
const u8 gKOptionsText_HelpBattleStyle[] = _("Shift: change Pokémon when a foe faints.");
const u8 gKOptionsText_HelpSound[] = _("How music and sounds are played.");
const u8 gKOptionsText_HelpButtonMode[] = _("What the L and R buttons do.");
const u8 gKOptionsText_HelpFrame[] = _("The typeface of the message boxes.");
const u8 gKOptionsText_HelpLanguage[] = _("The language of the menus.");
const u8 gKOptionsText_HelpCards[] = _("Keep these options?");
const u8 gKOptionsText_Save[] = _("Save changes");
const u8 gKOptionsText_Discard[] = _("Back without saving");
const u8 gKOptionsText_HintChange[] = _("Change");
const u8 gKOptionsText_HintChoose[] = _("Choose");
const u8 gKOptionsText_HintBack[] = _("Back");
const u8 gKOptionsText_KeyA[] = _("A");
const u8 gKOptionsText_KeyB[] = _("B");

static const u8 *const sNames[OPT_COUNT] =
{
    gKOptionsText_TextSpeed, gKOptionsText_BattleScene, gKOptionsText_BattleStyle, gKOptionsText_Sound,
    gKOptionsText_ButtonMode, gKOptionsText_Frame, gKOptionsText_Language,
};
static const u8 *const sHelp[OPT_COUNT + 1] =
{
    gKOptionsText_HelpTextSpeed, gKOptionsText_HelpBattleScene, gKOptionsText_HelpBattleStyle, gKOptionsText_HelpSound,
    gKOptionsText_HelpButtonMode, gKOptionsText_HelpFrame, gKOptionsText_HelpLanguage, gKOptionsText_HelpCards,
};
// An option's choices by its value; none for the frame, which has many and shows only the one in use
static const u8 *const sChoices[OPT_COUNT][MAX_CHOICES] =
{
    [OPT_TEXT_SPEED] = {gKOptionsText_Slow, gKOptionsText_Mid, gKOptionsText_Fast},
    [OPT_BATTLE_SCENE] = {gKOptionsText_On, gKOptionsText_Off},
    [OPT_BATTLE_STYLE] = {gKOptionsText_Shift, gKOptionsText_Set},
    [OPT_SOUND] = {gKOptionsText_Mono, gKOptionsText_Stereo},
    [OPT_BUTTON_MODE] = {gKOptionsText_Normal, gKOptionsText_LR, gKOptionsText_LEqualsA},
    [OPT_FONT] = {gKOptionsText_FontEmerald, gKOptionsText_FontNarrow, gKOptionsText_FontSmall},
    [OPT_LANGUAGE] = {gKOptionsText_English, gKOptionsText_Spanish},
};
static const u8 sCounts[OPT_COUNT] = {3, 2, 2, 2, 3, 3, 2};

static const struct BgTemplate sBgTemplate = { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 1 };
static const struct WindowTemplate sWindows[] =
{
    { .bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = PAL_SCREEN, .baseBlock = 1 },
    DUMMY_WIN_TEMPLATE
};
static const struct OamData sIconOam = { .shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 0 };
static const struct SpriteTemplate sIconTemplate =
{
    .tileTag = TAG_ICON, .paletteTag = TAG_ICON, .oam = &sIconOam, .anims = gDummySpriteAnimTable,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};

static EWRAM_DATA struct
{
    u8 values[OPT_COUNT];
    u8 saved[OPT_COUNT];
    u8 row;
    u8 card;            // 0 save the changes, 1 go back without saving
    u8 languageWas;
    bool8 leaving;
} sO = {0};

static void Rect(u32 color, s32 x, s32 y, s32 width, s32 height)
{
    KuroniaFillRect(0, color, x, y, width, height);
}

static void Print(u32 font, s32 x, s32 y, u32 color, const u8 *text)
{
    u8 colors[3] = {TEXT_COLOR_TRANSPARENT, color, C_SHADOW};

    AddTextPrinterParameterized3(0, font, x, y, colors, TEXT_SKIP_DRAW, text);
}

// The window's pixels from tile row `first` on, `count` rows of them, as the backdrop has them.
static void Restore(u32 first, u32 count)
{
    CpuFastCopy((const u8 *)sBackdropGfx + first * 30 * 32, gWindows[0].tileData + first * 30 * 32, count * 30 * 32);
}

static bool32 Changed(void)
{
    u32 i;

    for (i = 0; i < OPT_COUNT; i++)
    {
        if (sO.values[i] != sO.saved[i])
            return TRUE;
    }
    return FALSE;
}

static const u8 *ChoiceText(u32 option, u32 value)
{
    if (option == OPT_COUNT)    // once the frame's row, with a number for a choice; no row is like that now
    {
        ConvertIntToDecimalStringN(gStringVar1, value + 1, STR_CONV_MODE_LEFT_ALIGN, 2);
        StringExpandPlaceholders(gStringVar4, gKOptionsText_Type);
        return gStringVar4;
    }
    return sChoices[option][value];
}

// A pill: a rectangle with its corners off
static void Pill(u32 color, s32 x, s32 y, s32 width, s32 height)
{
    Rect(color, x + 1, y, width - 2, height);
    Rect(color, x, y + 1, width, height - 2);
}

static void DrawHead(void)
{
    u8 text[16];
    u8 *end;

    Restore(0, 3);
    Print(FONT_NARROW, 36, 3, C_WHITE, gKOptionsText_Title);
    RtcCalcLocalTime();
    end = ConvertIntToDecimalStringN(text, gLocalTime.hours, STR_CONV_MODE_LEFT_ALIGN, 3);
    *end++ = CHAR_COLON;
    ConvertIntToDecimalStringN(end, gLocalTime.minutes, STR_CONV_MODE_LEADING_ZEROS, 2);
    Print(FONT_SMALL, 234 - GetStringWidth(FONT_SMALL, text, 0), 5, C_SOFT, text);
}

static void DrawHelp(void)
{
    const u8 *text = sHelp[sO.row];

    Rect(C_BOX, 7, 29, 226, 13);
    Print(GetStringWidth(FONT_SMALL, text, 0) <= 220 ? FONT_SMALL : FONT_SMALL_NARROW, 11, 29, C_WHITE, text);
}

static void DrawRows(void)
{
    u32 option, value;

    Rect(C_PANEL, 6, 47, 228, 78);
    for (option = 0; option < OPT_COUNT; option++)
    {
        s32 y = 48 + option * 11, x = 100, row;
        bool32 on = option == sO.row;

        if (on)     // a row with pointed ends, as the bag's list has them
        {
            for (row = 0; row < 12; row++)
            {
                s32 inset = row < 6 ? 5 - row : row - 6;

                Rect(C_LIT, 8 + inset, y + row, 224 - 2 * inset, 1);
                if (row == 0 || row == 11)
                {
                    Rect(C_LIT_EDGE, 8 + inset, y + row, 224 - 2 * inset, 1);
                }
                else
                {
                    Rect(C_LIT_EDGE, 8 + inset, y + row, 1, 1);
                    Rect(C_LIT_EDGE, 231 - inset, y + row, 1, 1);
                }
            }
        }
        Print(FONT_SMALL, 16, y - 1, on ? C_WHITE : C_SOFT, sNames[option]);
        if (option == OPT_COUNT)
        {
            const u8 *text = ChoiceText(option, sO.values[option]);

            Pill(on ? C_SLANT : C_LIT, x - 4, y + 2, GetStringWidth(FONT_SMALL, text, 0) + 8, 9);
            Print(FONT_SMALL, x, y - 1, C_WHITE, text);
            continue;
        }
        for (value = 0; value < sCounts[option]; value++)
        {
            const u8 *text = sChoices[option][value];
            s32 width = GetStringWidth(FONT_SMALL, text, 0);
            bool32 lit = value == sO.values[option];

            if (lit)
                Pill(on ? C_SLANT : C_LIT, x - 4, y + 2, width + 8, 9);
            Print(FONT_SMALL, x, y - 1, lit ? C_WHITE : C_SOFT, text);
            x += width + 12;
        }
    }
}

// One of the two cards under the panel: its upper right corner cut off, lit when the pad is on it.
static void Card(u32 index, const u8 *text)
{
    bool32 chosen = sO.row == ROW_CARDS && index == sO.card;
    s32 x = 5 + index * 117, y = 128, w = 113, h = 14, row;
    u32 fill = chosen ? C_LIT : C_BOX, edge = chosen ? C_LIT_EDGE : C_EDGE;

    for (row = 0; row < h; row++)
    {
        s32 right = x + w - 1 - (row < 5 ? 5 - row : 0);

        if (row == 0 || row == h - 1)
        {
            Rect(edge, x, y + row, right - x + 1, 1);
        }
        else
        {
            Rect(chosen && row < 5 ? C_LIT_BAND : fill, x, y + row, right - x + 1, 1);
            Rect(edge, x, y + row, 1, 1);
            Rect(edge, right, y + row, 1, 1);
        }
    }
    Print(FONT_SMALL_NARROW, x + (w - GetStringWidth(FONT_SMALL_NARROW, text, 0)) / 2, y, chosen ? C_WHITE : C_SOFT, text);
}

static s32 Hint(s32 x, const u8 *key, const u8 *what)
{
    s32 width = (key != NULL ? GetStringWidth(FONT_SMALL, key, 0) : 12) + 6;

    Pill(C_EDGE, x, 148, width, 10);
    if (key != NULL)
    {
        Print(FONT_SMALL, x + 3, 146, C_WHITE, key);
    }
    else        // left and right: two arrowheads
    {
        s32 i;

        for (i = 0; i < 4; i++)
        {
            Rect(C_WHITE, x + 3 + i, 153 - i, 1, 1 + 2 * i);
            Rect(C_WHITE, x + width - 4 - i, 153 - i, 1, 1 + 2 * i);
        }
    }
    Print(FONT_SMALL, x + width + 4, 146, C_SOFT, what);
    return x + width + GetStringWidth(FONT_SMALL, what, 0) + 14;
}

// The options, the cards and the foot. The foot's rows of tiles go back to the backdrop first: the panel's last
// rows are in them too.
static void DrawBody(void)
{
    s32 x = 10;

    Restore(15, 5);
    DrawRows();
    Card(0, gKOptionsText_Save);
    Card(1, gKOptionsText_Discard);
    x = Hint(x, NULL, gKOptionsText_HintChange);
    if (sO.row == ROW_CARDS)
        x = Hint(x, gKOptionsText_KeyA, gKOptionsText_HintChoose);
    Hint(x, gKOptionsText_KeyB, gKOptionsText_HintBack);
}

static void DrawAll(void)
{
    DrawHead();
    DrawHelp();
    DrawBody();
    CopyWindowToVram(0, COPYWIN_GFX);
}

static void Leave(bool32 save)
{
    if (save)
    {
        gSaveBlock2Ptr->optionsTextSpeed = sO.values[OPT_TEXT_SPEED];
        gSaveBlock2Ptr->optionsBattleSceneOff = sO.values[OPT_BATTLE_SCENE];
        gSaveBlock2Ptr->optionsBattleStyle = sO.values[OPT_BATTLE_STYLE];
        gSaveBlock2Ptr->optionsSound = sO.values[OPT_SOUND];
        gSaveBlock2Ptr->optionsButtonMode = sO.values[OPT_BUTTON_MODE];
        gSaveBlock2Ptr->kuroniaDialogFont = sO.values[OPT_FONT];
        gKuroniaLanguage = KLANG_ENGLISH + sO.values[OPT_LANGUAGE];
        gSaveBlock2Ptr->kuroniaLanguage = gKuroniaLanguage;
        SetPokemonCryStereo(gSaveBlock2Ptr->optionsSound);
    }
    else
    {
        gKuroniaLanguage = sO.languageWas;
    }
    sO.leaving = TRUE;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
}

static void Task_KuroniaOptions(u8 taskId)
{
    if (sO.leaving)
    {
        if (!gPaletteFade.active)
        {
            DestroyTask(taskId);
            ResetSpriteData();
            FreeAllSpritePalettes();
            FreeAllWindowBuffers();
            SetMainCallback2(gMain.savedCallback);
        }
        return;
    }
    if (gPaletteFade.active)
        return;
    if (JOY_NEW(DPAD_UP) || JOY_NEW(DPAD_DOWN))
    {
        s32 step = JOY_NEW(DPAD_UP) ? -1 : 1;

        sO.row = (sO.row + ROW_CARDS + 1 + step) % (ROW_CARDS + 1);
        if (sO.row == ROW_CARDS)
            sO.card = 0;
        PlaySE(SE_SELECT);
        DrawHelp();
        DrawBody();
        CopyWindowToVram(0, COPYWIN_GFX);
    }
    else if (JOY_NEW(DPAD_LEFT) || JOY_NEW(DPAD_RIGHT))
    {
        s32 step = JOY_NEW(DPAD_LEFT) ? -1 : 1;

        PlaySE(SE_SELECT);
        if (sO.row == ROW_CARDS)
        {
            sO.card ^= 1;
            DrawBody();
        }
        else
        {
            u32 count = sCounts[sO.row];

            sO.values[sO.row] = (sO.values[sO.row] + count + step) % count;
            if (sO.row == OPT_LANGUAGE)
            {
                // The screen's own texts change at once, to be seen before saving
                gKuroniaLanguage = KLANG_ENGLISH + sO.values[OPT_LANGUAGE];
                DrawAll();
                return;
            }
            DrawBody();
        }
        CopyWindowToVram(0, COPYWIN_GFX);
    }
    else if (JOY_NEW(A_BUTTON))
    {
        if (sO.row == ROW_CARDS)
        {
            PlaySE(SE_SELECT);
            Leave(sO.card == 0);
        }
    }
    else if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        if (Changed() && sO.row != ROW_CARDS)
        {
            // Something has changed: to the cards, to say whether to keep it
            sO.row = ROW_CARDS;
            sO.card = 0;
            DrawHelp();
            DrawBody();
            CopyWindowToVram(0, COPYWIN_GFX);
        }
        else
        {
            Leave(FALSE);
        }
    }
}

static void CB2_KuroniaOptionsRun(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB_KuroniaOptions(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

void CB2_KuroniaOptions(void)
{
    struct SpriteSheet icon = { (const u8 *)sIconGfx + 32 * 32 / 2, 32 * 32 / 2, TAG_ICON };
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
    InitBgsFromTemplates(0, &sBgTemplate, 1);
    ResetAllBgsCoordinates();
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    LoadPalette(sBackdropPal, BG_PLTT_ID(PAL_SCREEN), PLTT_SIZE_4BPP);
    PutWindowTilemap(0);
    ScheduleBgCopyTilemapToVram(0);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);

    memset(&sO, 0, sizeof(sO));
    sO.values[OPT_TEXT_SPEED] = min(gSaveBlock2Ptr->optionsTextSpeed, 2);
    sO.values[OPT_BATTLE_SCENE] = gSaveBlock2Ptr->optionsBattleSceneOff;
    sO.values[OPT_BATTLE_STYLE] = gSaveBlock2Ptr->optionsBattleStyle;
    sO.values[OPT_SOUND] = gSaveBlock2Ptr->optionsSound;
    sO.values[OPT_BUTTON_MODE] = min(gSaveBlock2Ptr->optionsButtonMode, 2);
    sO.values[OPT_FONT] = min(gSaveBlock2Ptr->kuroniaDialogFont, 2);
    sO.values[OPT_LANGUAGE] = gKuroniaLanguage == KLANG_SPANISH ? 1 : 0;
    for (i = 0; i < OPT_COUNT; i++)
        sO.saved[i] = sO.values[i];
    sO.languageWas = gKuroniaLanguage;

    LoadSpritePaletteWithTag(sIconPal, TAG_ICON);
    LoadSpriteSheet(&icon);
    CreateSprite(&sIconTemplate, 15, 13, 0);
    Restore(0, 20);
    DrawAll();
    CopyWindowToVram(0, COPYWIN_FULL);
    CreateTask(Task_KuroniaOptions, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    gPaletteFade.bufferTransferDisabled = FALSE;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_KuroniaOptions);
    SetMainCallback2(CB2_KuroniaOptionsRun);
}
