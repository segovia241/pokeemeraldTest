#include "global.h"
#include "battle.h"
#include "battle_controllers.h"
#include "bg.h"
#include "item.h"
#include "item_icon.h"
#include "kuronia_battle_mega.h"
#include "kuronia_battle_status.h"
#include "menu.h"
#include "palette.h"
#include "sprite.h"
#include "string_util.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"
#include "data/kuronia_battle_mega.h"

// Tessera's toggle of a battle mechanic (addons/tessera_pokebw2/battle/scene/move_menu.tscn, Top/Mega), fitted to
// this screen: the bar is 14 tall from y 3, centered, on the three tile rows above the move plates of the move
// menu's page. It is a window of 16x3 tiles drawn here pixel by pixel: the bar (its ends and as much middle as the
// words need), the words, and around the bar and the stone three rings one pixel thick each.
// The stone's icon is a sprite (it has its own sixteen colors) and is only there while the page is seen.
//
// Off, the bar is grey and still. On, it is tinted cyan and the rings light one after another outwards and fade:
// a ring that is not lit is not drawn (its pixels are clear), so each step of that writes the rings' pixels again.
// Colors (BG palette 10, the status menu's, which is never open with the moves): 1 to 5 the bar, 6 and 7 the
// words and their shadow, 8 to 10 a ring from faint to bright.

#define PAGE_ROW        40
#define WINDOW_COLUMN   7
#define WINDOW_WIDTH    128
#define WINDOW_HEIGHT   24
#define BAR_Y           3
#define MEGA_PAL        10
#define MEGA_TILES      0x2D0               // 48 tiles nothing else of the battle uses
#define TAG_MEGA_STONE  0xD7F7
#define MAX_RING_PIXELS 1200
#define STEPS           24                  // of four frames each

enum { C_WORD = 6, C_INK, C_RING };

const u8 gKBattle_MegaEvolve[] = _("Mega Evolve");

static EWRAM_DATA u8 sWindow = 0;
static EWRAM_DATA u8 sIcon = 0;
static EWRAM_DATA bool8 sDrawn = FALSE;             // the window shows what sShown, sOn and sStone say
static EWRAM_DATA bool8 sShown = FALSE;
static EWRAM_DATA bool8 sOn = FALSE;
static EWRAM_DATA u16 sStone = 0;
static EWRAM_DATA s16 sIconX = 0;
static EWRAM_DATA u16 sIconStone = 0;             // the stone whose icon the sprite is
static EWRAM_DATA u16 sClock = 0;
static EWRAM_DATA u8 sLevels[3] = {0};              // how bright each ring is drawn now, 0 to 3
static EWRAM_DATA u16 sRingCount = 0;
static EWRAM_DATA u16 sRingPixels[MAX_RING_PIXELS] = {0};       // place (y * 128 + x) and, from bit 12, the ring (0 to 2)
static EWRAM_DATA u8 sShape[WINDOW_HEIGHT][WINDOW_WIDTH] = {0};

void KuroniaMega_BattleStart(void)
{
    sWindow = WINDOW_NONE;
    sIcon = MAX_SPRITES;
    sDrawn = FALSE;
    sShown = FALSE;
}

void KuroniaMega_Invalidate(void)
{
    sDrawn = FALSE;
}

static void Put(s32 x, s32 y, u32 color)
{
    u8 *byte = (u8 *)GetWindowAttribute(sWindow, WINDOW_TILE_DATA) + ((y >> 3) * (WINDOW_WIDTH / 8) + (x >> 3)) * 32 + (y & 7) * 4 + ((x & 7) >> 1);

    if (x & 1)
        *byte = (*byte & 0x0F) | (color << 4);
    else
        *byte = (*byte & 0xF0) | color;
}

static void DestroyIcon(void)
{
    if (sIcon < MAX_SPRITES)
    {
        DestroySprite(&gSprites[sIcon]);
        FreeSpriteTilesByTag(TAG_MEGA_STONE);
        FreeSpritePaletteByTag(TAG_MEGA_STONE);
    }
    sIcon = MAX_SPRITES;
}

static void LoadColors(void)
{
    u16 colors[16] = {0};
    u32 i;

    for (i = 0; i < 5; i++)
    {
        u32 r = GET_R(sMegaBarColors[i]), g = GET_G(sMegaBarColors[i]), b = GET_B(sMegaBarColors[i]);
        colors[1 + i] = sOn ? RGB(r / 2, g, b) : RGB(r * 18 / 25, g * 18 / 25, b * 18 / 25);        // Tessera's: (0.5, 1, 1) on, 0.72 off
    }
    colors[C_WORD] = RGB(31, 31, 31);
    colors[C_INK] = RGB(1, 1, 1);
    colors[C_RING] = RGB(5, 12, 13);
    colors[C_RING + 1] = RGB(11, 22, 23);
    colors[C_RING + 2] = RGB(19, 31, 31);
    LoadPalette(colors, BG_PLTT_ID(MEGA_PAL), sizeof(colors));
}

// The rings: the pixels one, two and three away from the bar's and the stone's shape.
static void FindRings(void)
{
    s32 x, y, ring, dx, dy;

    sRingCount = 0;
    for (ring = 1; ring <= 3; ring++)       // sShape: 1 the shape, 2 to 4 the rings
    {
        for (y = 0; y < WINDOW_HEIGHT; y++)
        {
            for (x = 0; x < WINDOW_WIDTH; x++)
            {
                if (sShape[y][x] != 0)
                    continue;
                for (dy = -1; dy <= 1 && sShape[y][x] == 0; dy++)
                {
                    for (dx = -1; dx <= 1; dx++)
                    {
                        if (y + dy >= 0 && y + dy < WINDOW_HEIGHT && x + dx >= 0 && x + dx < WINDOW_WIDTH && sShape[y + dy][x + dx] == ring)
                        {
                            sShape[y][x] = 0x80;        // not yet a neighbor for others of this ring
                            break;
                        }
                    }
                }
            }
        }
        for (y = 0; y < WINDOW_HEIGHT; y++)
        {
            for (x = 0; x < WINDOW_WIDTH; x++)
            {
                if (sShape[y][x] != 0x80)
                    continue;
                sShape[y][x] = ring + 1;
                if (sRingCount < MAX_RING_PIXELS)
                    sRingPixels[sRingCount++] = (y * WINDOW_WIDTH + x) | ((ring - 1) << 12);
            }
        }
    }
}

static void DrawRings(const u8 *levels)
{
    u32 i;

    for (i = 0; i < sRingCount; i++)
    {
        u32 place = sRingPixels[i] & 0xFFF, level = levels[sRingPixels[i] >> 12];
        Put(place % WINDOW_WIDTH, place / WINDOW_WIDTH, level == 0 ? 0 : C_RING + level - 1);
    }
    memcpy(sLevels, levels, sizeof(sLevels));
}

static void Draw(void)
{
    static const struct WindowTemplate sTemplate = {.bg = 0, .tilemapLeft = WINDOW_COLUMN, .tilemapTop = PAGE_ROW, .width = WINDOW_WIDTH / 8, .height = WINDOW_HEIGHT / 8, .paletteNum = MEGA_PAL, .baseBlock = MEGA_TILES};
    static const u8 sTextColors[] = {0, C_WORD, C_INK};
    s32 x, y, width, left, fontId;

    sDrawn = TRUE;
    sLevels[0] = sLevels[1] = sLevels[2] = 0;
    sRingCount = 0;
    if (!sShown || GetBgTilemapBuffer(0) == NULL)
    {
        DestroyIcon();
        if (sWindow != WINDOW_NONE)
        {
            ClearWindowTilemap(sWindow);
            RemoveWindow(sWindow);
            sWindow = WINDOW_NONE;
            CopyBgTilemapBufferToVram(0);
        }
        return;
    }
    if (sWindow == WINDOW_NONE)
        sWindow = AddWindow(&sTemplate);
    if (sWindow == WINDOW_NONE)
    {
        sShown = FALSE;
        return;
    }
    LoadColors();
    FillWindowPixelBuffer(sWindow, PIXEL_FILL(0));
    fontId = GetFontIdToFit(gKBattle_MegaEvolve, FONT_NORMAL, 0, 88);
    width = 12 + GetStringWidth(fontId, gKBattle_MegaEvolve, 0) + 20;
    if (width > WINDOW_WIDTH - 6)
        width = WINDOW_WIDTH - 6;
    left = (WINDOW_WIDTH - width) / 2;

    memset(sShape, 0, sizeof(sShape));
    for (y = 0; y < MEGA_BAR_HEIGHT; y++)
    {
        for (x = 0; x < width; x++)
        {
            u32 color = x < MEGA_BAR_END ? sMegaBarLeft[y][x] : x >= width - MEGA_BAR_END ? sMegaBarRight[y][x - (width - MEGA_BAR_END)] : sMegaBarMiddle[y];
            if (color != 0)
            {
                Put(left + x, BAR_Y + y, color);
                sShape[BAR_Y + y][left + x] = 1;
            }
        }
    }
    sIconX = left + width - 15;         // the stone, 14x14, on the bar's right end
    if (sStone != ITEM_NONE)
    {
        for (y = 0; y < 14; y++)
        {
            for (x = 0; x < 14; x++)
            {
                if (sMegaStoneShape[y] & (1u << x))
                    sShape[BAR_Y + y][sIconX + x] = 1;
            }
        }
    }
    AddTextPrinterParameterized4(sWindow, fontId, left + 12, BAR_Y - 1, 0, 0, sTextColors, TEXT_SKIP_DRAW, gKBattle_MegaEvolve);
    if (sOn)
        FindRings();
    PutWindowTilemap(sWindow);
    CopyWindowToVram(sWindow, COPYWIN_FULL);
    if (sIcon < MAX_SPRITES && sIconStone != sStone)
        DestroyIcon();                  // another stone: KuroniaMega_Frame makes its icon
}

void KuroniaMega_Set(bool32 shown, bool32 on, enum Item stone)
{
    if (sDrawn && sShown == shown && (!shown || (sOn == on && sStone == stone)))
        return;
    sShown = shown;
    sOn = on;
    sStone = stone;
    Draw();
}

void KuroniaMega_Frame(void)
{
    bool32 seen = sShown && sWindow != WINDOW_NONE && gBattle_BG0_Y == DISPLAY_HEIGHT * 2 && !gKuroniaStatusOpen;

    if (!seen)
    {
        DestroyIcon();
        return;
    }
    if (!sDrawn)        // about to be drawn again (the move menu was): the icon stays meanwhile
        return;
    if (sIcon >= MAX_SPRITES && sStone != ITEM_NONE && IndexOfSpritePaletteTag(TAG_NONE) != 0xFF)
    {
        sIcon = AddItemIconSprite(TAG_MEGA_STONE, TAG_MEGA_STONE, sStone);
        sIconStone = sStone;
        if (sIcon < MAX_SPRITES)
        {
            gSprites[sIcon].oam.priority = 0;
            gSprites[sIcon].subpriority = 0;
        }
    }
    if (sIcon < MAX_SPRITES)
    {
        // an item's icon is drawn from (5, 5) of its 32x32 sprite
        gSprites[sIcon].x = WINDOW_COLUMN * 8 + sIconX - 5 + 16;
        gSprites[sIcon].y = BAR_Y - 5 + 16;
        gSprites[sIcon].oam.objMode = ST_OAM_OBJ_BLEND;        // out of the scene's darkening, as the band's edge
    }

    if (sOn && sRingCount != 0)
    {
        u8 levels[3];
        s32 ring, step;

        sClock++;
        if (sClock % 4 != 0)
            return;
        step = (sClock / 4) % STEPS;
        for (ring = 0; ring < 3; ring++)        // a crest goes from the bar outwards: each ring is bright as it passes
        {
            s32 away = step * 150 + 200 - (ring + 1) * 1000, light;

            if (away < 0)
                away = -away;
            light = 1000 - away * 10 / 11;
            levels[ring] = light > 660 ? 3 : light > 330 ? 2 : light > 0 ? 1 : 0;
        }
        if (memcmp(levels, sLevels, sizeof(levels)) != 0)
        {
            DrawRings(levels);
            CopyWindowToVram(sWindow, COPYWIN_GFX);
        }
    }
}
