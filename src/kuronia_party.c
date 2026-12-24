#include "global.h"
#include "kuronia_party.h"
#include "kuronia_gfx.h"
#include "kuronia_lang.h"
#include "bg.h"
#include "decompress.h"
#include "gpu_regs.h"
#include "malloc.h"
#include "menu.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_animation.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "window.h"
#include "constants/party_menu.h"
#include "constants/rgb.h"

// See kuronia_party.h.

#include "data/kuronia_party_geometry.h"

// The places of the plate's palette (the same as in tools/kuronia/party_screen.py).
enum { C_NONE, C_HEAD, C_ACCENT, C_INNER, C_STATE1, C_STATE2, C_WHITE, C_DARK, C_GREY, C_GREEN, C_GREEN2, C_YELLOW, C_YELLOW2, C_RED, C_RED2, C_BLUE };

// The places of a region palette. Palette p is for the tiles that touch regions p and p + 1: the even one's four
// tones are in 1 to 4 and the odd one's in 5 to 8, so a region's pixels are the same in both palettes it is in.
enum { F_LIGHT, F_BASE, F_DEEP, F_DEEPER, F_TONES };
enum { F_GAP = 9, F_LINE, F_LINE_ON, F_ACCENT, F_SHEEN };

// The foot's palette
enum { FT_BACK = 1, FT_LINE, FT_WHITE = 5, FT_SHADE, FT_CANCEL, FT_CONFIRM = 11 };

static const u16 sPlatePal[] = INCBIN_U16("graphics/kuronia/party/plate.gbapal");
static const u8 sPlateGfx[] ALIGNED(4) = INCBIN_U8("graphics/kuronia/party/plate.4bpp");
static const u8 sBitsGfx[] = INCBIN_U8("graphics/kuronia/party/bits.4bpp");
static const u16 sStripPal[] = INCBIN_U16("graphics/kuronia/party/strip.gbapal");
static const u8 sStripGfx[] = INCBIN_U8("graphics/kuronia/party/strip.4bpp");
static const u16 sFootPal[] = INCBIN_U16("graphics/kuronia/party/foot.gbapal");
static const u8 sButtonsGfx[] = INCBIN_U8("graphics/kuronia/party/buttons.4bpp");
static const u16 sTypeChipsPal[] = INCBIN_U16("graphics/kuronia/summary/type_chips.gbapal");
static const u32 sTypeChipsGfx[] = INCBIN_U32("graphics/kuronia/summary/type_chips.4bpp");
#define NUM_TYPE_CHIPS  21      // a language's, in type_chips.png
static const u32 sMarksGfx[] = INCBIN_U32("graphics/kuronia/party/marks.4bpp");
static const u8 sFrameGfx[] = INCBIN_U8("graphics/kuronia/bag/frame_std.4bpp");
static const u16 sFramePal[] = INCBIN_U16("graphics/kuronia/bag/ui.gbapal");
static const u16 sBlankPal[16] = {0};

#define BITS_W  224
#define BITS_H  40

#define FIELD_TILES     58      // column + 2 * row goes from 0 to 29 + 2 * 14
#define FIELD_ROWS      15
#define FIELD_MAP_ROW   4       // the field's first row in the map; the background is moved 4 pixels up, so it begins at KGEO_TOP
#define LINE_W          480

enum { ANIM_NONE, ANIM_WAIT, ANIM_START, ANIM_PLAY };    // the chosen one's own animation

#define STEPS           8       // frames a region takes to widen

#define PIC_TILES       64
#define TAG_PIC         0x7A00  // + slot: a picture whole; + PARTY_SIZE + slot: the same cut by its region
#define TAG_OUTLINE     0x7A10
#define TAG_MARKS       0x7A11
#define TAG_TYPES       0x7A12

static const u8 sDark[3] = {8, 10, 18};
static const u8 sWhite[3] = {255, 255, 255};
static const u8 sFaintedOn[3] = {150, 28, 34};
static const u8 sFaintedOff[3] = {70, 16, 20};
static const u8 sFaintedStrip[3] = {190, 40, 50};
static const u8 sMarked[3] = {8, 190, 160};
static const u8 sPlateGround[3] = {10, 14, 24};

struct KMon
{
    bool8 present;
    bool8 isEgg;
    bool8 isShiny;
    u8 look;
    u8 types[2];
    u8 spriteId;
    u8 weight;              // 0 to 16: how much of the chosen one it is, now
    u8 weightFrom;
    s8 drop;                // where a battle would stand it: lower by the species' offset, higher by its elevation (the chosen one only)
    bool8 colorsStale;
    u16 picTile;            // in the sprites' tiles: the picture whole, and cut
    u16 cutTile;
    enum Species species;
    u32 personality;
    const u16 *palette;
    s16 cutMin, cutMax, cutX, cutY;     // what the cut picture was last cut by
};

struct KShape               // the cuts and where things stand, by region
{
    s16 cuts[PARTY_SIZE + 1];
    s16 x[PARTY_SIZE];
    s16 y[PARTY_SIZE];
    s16 plateX, plateY;
};

static EWRAM_DATA struct
{
    struct KMon mons[PARTY_SIZE];
    struct KShape from, to, now;
    u16 *map;
    u8 order[PARTY_SIZE];   // the slots that have a Pokemon, in order: one region each
    u8 count;
    u8 chosen;              // a slot, or KPARTY_NONE
    u8 step, steps;
    u8 set;                 // which of the two sets of field tiles is on screen
    bool8 orderStale;
    bool8 stale;            // something to draw anew though nothing moves
    bool8 chosenStale;      // the chosen one's outline and type icons are to be made
    u8 animState;           // the chosen one's own animation (ANIM_*)
    u8 animSlot;
    u8 animCmd;
    u8 animTimer;
    u8 pending;             // a new chosen one waits: 2 its sprites are to be hidden first, 1 it is to begin
    bool8 plateWanted;
    bool8 plateOn;
    u8 outlineIds[4];
    u8 shadowId;
    u8 markId;
    u8 typeIds[2];
    u16 outlineTile, marksTile, typesTile;
    u8 uiPalette;
    s16 shadowMin, shadowMax, shadowX, shadowY;
} sK = {0};

static EWRAM_DATA u8 sLine[2][LINE_W] = {0};    // one row of the field, by t = x + 2y, for even and odd rows (the dither differs)

// --- colors -------------------------------------------------------------------------------------------------------

static void Mix(u8 *out, const u8 *a, const u8 *b, u32 t)       // t of 256 parts of b
{
    u32 i;

    for (i = 0; i < 3; i++)
        out[i] = (a[i] * (256 - t) + b[i] * t) >> 8;
}

static u16 Pack(const u8 *c)
{
    return RGB(c[0] >> 3, c[1] >> 3, c[2] >> 3);
}

static void SetColor(u32 index, u16 color)
{
    gPlttBufferUnfaded[index] = color;
    if (!gPaletteFade.active)
        gPlttBufferFaded[index] = color;
}

static const u8 *TypeColor(const struct KMon *mon)
{
    u32 type = mon->types[0];

    if (mon->look == KPARTY_LOOK_MARKED)
        return sMarked;
    if (type >= ARRAY_COUNT(sTypeColors))
        type = TYPE_NORMAL;
    return sTypeColors[type];
}

// A region's middle tone
static void BaseColor(u8 *out, const struct KMon *mon)
{
    if (mon->look == KPARTY_LOOK_FAINTED)
        Mix(out, sFaintedOff, sFaintedOn, mon->weight * 16);
    else
        Mix(out, sDark, TypeColor(mon), 87 + 97 * mon->weight / 16);        // 0.34 to 0.72 of the type's color
}

static void SetFieldColors(void)
{
    u8 base[3], tone[3];
    u32 region, i;

    for (region = 0; region < sK.count; region++)
    {
        const struct KMon *mon = &sK.mons[sK.order[region]];
        u16 tones[F_TONES];

        BaseColor(base, mon);
        Mix(tone, base, sWhite, 18 + 18 * mon->weight / 16);
        tones[F_LIGHT] = Pack(tone);
        tones[F_BASE] = Pack(base);
        Mix(tone, base, sDark, 67);
        tones[F_DEEP] = Pack(tone);
        Mix(tone, base, sDark, 118);
        tones[F_DEEPER] = Pack(tone);
        for (i = 0; i < F_TONES; i++)
        {
            u32 place = ((region & 1) ? 5 : 1) + i;

            if (region < PARTY_SIZE - 1)
                SetColor(BG_PLTT_ID(region) + place, tones[i]);
            if (region > 0)
                SetColor(BG_PLTT_ID(region - 1) + place, tones[i]);
        }
    }
    for (i = 0; i < PARTY_SIZE - 1; i++)
    {
        SetColor(BG_PLTT_ID(i) + F_GAP, RGB(0, 0, 1));
        SetColor(BG_PLTT_ID(i) + F_LINE, RGB(5, 7, 10));
        SetColor(BG_PLTT_ID(i) + F_LINE_ON, RGB(29, 31, 31));
    }
    if (sK.chosen != KPARTY_NONE)
    {
        const struct KMon *mon = &sK.mons[sK.chosen];
        static const u8 sFaintedAccent[3] = {255, 150, 160};
        u16 accent, sheen;

        BaseColor(base, mon);
        Mix(tone, base, sWhite, 67);
        sheen = Pack(tone);
        Mix(tone, TypeColor(mon), sWhite, 115);
        accent = (mon->look == KPARTY_LOOK_FAINTED) ? Pack(sFaintedAccent) : Pack(tone);
        for (i = 0; i < PARTY_SIZE - 1; i++)
        {
            SetColor(BG_PLTT_ID(i) + F_ACCENT, accent);
            SetColor(BG_PLTT_ID(i) + F_SHEEN, sheen);
        }
        // The sprites' own: the outline, and the shadow's ring (the shadow is half see-through, see KParty_Init)
        Mix(tone, TypeColor(mon), sWhite, 205);
        SetColor(OBJ_PLTT_ID(sK.uiPalette) + 1, mon->look == KPARTY_LOOK_FAINTED ? RGB(31, 25, 25) : Pack(tone));
        Mix(tone, sDark, base, 123);
        SetColor(OBJ_PLTT_ID(sK.uiPalette) + 2, Pack(tone));
        SetColor(OBJ_PLTT_ID(sK.uiPalette) + 3, RGB_BLACK);
    }
}

static void SetStripColors(void)
{
    static const u8 sEdge[3] = {40, 58, 86}, sEdgeOn[3] = {232, 255, 255};
    u32 slot;
    u8 c[3];

    for (slot = 0; slot < PARTY_SIZE; slot++)
    {
        const struct KMon *mon = &sK.mons[slot];
        u32 index = BG_PLTT_ID(KPARTY_PAL_STRIP) + 3 + 2 * slot;

        if (!mon->present)
        {
            SetColor(index, RGB(1, 2, 3));
            SetColor(index + 1, RGB(3, 4, 6));
            continue;
        }
        Mix(c, sDark, mon->look == KPARTY_LOOK_FAINTED ? sFaintedStrip : TypeColor(mon), 77 + 115 * mon->weight / 16);
        SetColor(index, Pack(c));
        Mix(c, sEdge, sEdgeOn, mon->weight * 16);
        SetColor(index + 1, Pack(c));
    }
}

// A picture's own colors, dimmed unless it is the chosen one's (grey if it has fainted).
static void SetPicColors(struct KMon *mon)
{
    u32 i, paletteIndex, weight = mon->weight;

    if (mon->spriteId == SPRITE_NONE || mon->palette == NULL)
        return;
    paletteIndex = OBJ_PLTT_ID(gSprites[mon->spriteId].oam.paletteNum);
    for (i = 1; i < 16; i++)
    {
        u32 color = mon->palette[i];
        s32 r = color & 31, g = (color >> 5) & 31, b = (color >> 10) & 31, r0, g0, b0;

        if (mon->look == KPARTY_LOOK_FAINTED)
            r0 = g0 = b0 = (r + g + b) * 47 >> 8;       // the mean, at 0.55
        else
            r0 = r * 159 >> 8, g0 = g * 159 >> 8, b0 = b * 159 >> 8;    // at 0.62
        r = r0 + (r - r0) * (s32)weight / 16;
        g = g0 + (g - g0) * (s32)weight / 16;
        b = b0 + (b - b0) * (s32)weight / 16;
        SetColor(paletteIndex + i, RGB(r, g, b));
    }
}

// --- the field ----------------------------------------------------------------------------------------------------

// Pixels t0 to t1 - 1 of the row: color `a`, or a checker of `a` and `b`.
static void Fill(s32 t0, s32 t1, u32 a, u32 b)
{
    s32 t;

    if (t0 < 0)
        t0 = 0;
    if (t1 > LINE_W)
        t1 = LINE_W;
    for (t = t0; t < t1; t++)
    {
        if (t & 1)
            sLine[0][t] = a, sLine[1][t] = b;
        else
            sLine[0][t] = b, sLine[1][t] = a;
    }
}

static void DrawLine(void)
{
    u32 region;

    for (region = 0; region < sK.count; region++)
    {
        const struct KMon *mon = &sK.mons[sK.order[region]];
        u32 first = (region & 1) ? 5 : 1;
        s32 t0 = sK.now.cuts[region], width = sK.now.cuts[region + 1] - t0;

        if (region == sK.count - 1)
            width = LINE_W - t0;        // the last one, to the row's end
        #define AT(percent) (t0 + width * (percent) / 100)
        Fill(t0, AT(22 - 6 * mon->weight / 16), first + F_LIGHT, first + F_LIGHT);
        Fill(AT(22 - 6 * mon->weight / 16), AT(52), first + F_BASE, first + F_BASE);
        Fill(AT(52), AT(60), first + F_BASE, first + F_DEEP);
        Fill(AT(60), AT(80), first + F_DEEP, first + F_DEEP);
        Fill(AT(80), AT(86), first + F_DEEP, first + F_DEEPER);
        Fill(AT(86), t0 + width, first + F_DEEPER, first + F_DEEPER);
        if (mon->weight >= 8)           // two fine lines along the chosen one, a plate's sheen
        {
            Fill(AT(25) & ~1, (AT(25) & ~1) + 2, F_SHEEN, F_SHEEN);
            Fill(AT(29) & ~1, (AT(29) & ~1) + 2, F_SHEEN, F_SHEEN);
        }
        #undef AT
    }
    // The cuts: a dark gap with a thin line; beside the chosen one wider, bright, and with a line of its type's color inside
    for (region = 1; region < sK.count; region++)
    {
        s32 t = sK.now.cuts[region];
        bool32 above = sK.mons[sK.order[region - 1]].weight >= 8, below = sK.mons[sK.order[region]].weight >= 8;

        if (above || below)
        {
            Fill(t - 4, t + 6, F_GAP, F_GAP);
            Fill(t, t + 2, F_LINE_ON, F_LINE_ON);
            if (below)
                Fill(t + 6, t + 8, F_ACCENT, F_ACCENT);
            else
                Fill(t - 6, t - 4, F_ACCENT, F_ACCENT);
        }
        else
        {
            Fill(t - 2, t + 4, F_GAP, F_GAP);
            Fill(t, t + 2, F_LINE, F_LINE);
        }
    }
}

// The 58 tiles into the set that is not on screen, then the map onto them.
static void DrawField(void)
{
    u32 base, j, row;
    u32 *dest;
    u8 palettes[FIELD_TILES];

    if (sK.count == 0)
    {
        for (row = 0; row < FIELD_ROWS; row++)
            for (j = 0; j < 30; j++)
                sK.map[(FIELD_MAP_ROW + row) * 32 + j] = 0;
        ScheduleBgCopyTilemapToVram(KPARTY_BG_FIELD);
        return;
    }
    DrawLine();
    sK.set ^= 1;
    base = 1 + sK.set * FIELD_TILES;
    dest = (u32 *)(BG_CHAR_ADDR(2) + base * TILE_SIZE_4BPP);
    for (j = 0; j < FIELD_TILES; j++)
    {
        u32 region = 0;

        for (row = 0; row < 8; row++)
        {
            const u8 *src = &sLine[row & 1][8 * j + 2 * row];

            *dest++ = src[0] | src[1] << 4 | src[2] << 8 | src[3] << 12 | src[4] << 16 | src[5] << 20 | src[6] << 24 | src[7] << 28;
        }
        // The palette of the first region the tile touches; it may touch the next one too
        while (region + 1 < sK.count && sK.now.cuts[region + 1] <= (s32)(8 * j))
            region++;
        if (region + 2 > sK.count)
            region = (sK.count >= 2) ? sK.count - 2 : 0;
        palettes[j] = region;
    }
    for (row = 0; row < FIELD_ROWS; row++)
    {
        u16 *entry = &sK.map[(FIELD_MAP_ROW + row) * 32];

        for (j = 0; j < 30; j++)
            entry[j] = (base + j + 2 * row) | palettes[j + 2 * row] << 12;
    }
    ScheduleBgCopyTilemapToVram(KPARTY_BG_FIELD);
}

// --- sprites ------------------------------------------------------------------------------------------------------

// A picture of `tilesAcross` x `tilesDown` tiles standing with its corner at (x0, y0), keeping only the pixels
// with tMin <= x + 2 * (y - KGEO_TOP) < tMax.
static void Cut(const u32 *src, u32 *dest, u32 tilesAcross, u32 tilesDown, s32 x0, s32 y0, s32 tMin, s32 tMax)
{
    u32 tileRow, row, tile;

    for (tileRow = 0; tileRow < tilesDown; tileRow++)
    {
        for (row = 0; row < 8; row++)
        {
            s32 shift = x0 + 2 * (y0 + (s32)(tileRow * 8 + row) - KGEO_TOP);
            s32 lo = tMin - shift, hi = tMax - shift;       // the pixels of this row to keep
            const u32 *s = src + tileRow * tilesAcross * 8 + row;
            u32 *d = dest + tileRow * tilesAcross * 8 + row;

            for (tile = 0; tile < tilesAcross; tile++, s += 8, d += 8, lo -= 8, hi -= 8)
            {
                if (lo <= 0 && hi >= 8)
                {
                    *d = *s;
                }
                else if (hi <= 0 || lo >= 8 || lo >= hi)
                {
                    *d = 0;
                }
                else
                {
                    u32 mask = 0xFFFFFFFF;

                    if (lo > 0)
                        mask <<= lo * 4;
                    if (hi < 8)
                        mask &= 0xFFFFFFFF >> ((8 - hi) * 4);
                    *d = *s & mask;
                }
            }
        }
    }
}

static u32 *ObjTiles(u32 tile)
{
    return (u32 *)(OBJ_VRAM0 + tile * TILE_SIZE_4BPP);
}

static s32 RegionOf(u32 slot)
{
    u32 i;

    for (i = 0; i < sK.count; i++)
    {
        if (sK.order[i] == slot)
            return i;
    }
    return -1;
}

static void PlaceSprites(void)
{
    u32 region, i;

    for (region = 0; region < sK.count; region++)
    {
        struct KMon *mon = &sK.mons[sK.order[region]];
        struct Sprite *sprite;
        s32 x = sK.now.x[region], y = sK.now.y[region] + mon->drop * mon->weight / 16;

        if (mon->spriteId == SPRITE_NONE)
            continue;
        sprite = &gSprites[mon->spriteId];
        sprite->x = x;
        sprite->y = y;
        sprite->invisible = FALSE;
        if (sK.order[region] == sK.chosen)
        {
            if (sK.animState != ANIM_PLAY)
                sprite->oam.tileNum = mon->picTile;
            sprite->subpriority = 1;
        }
        else
        {
            s32 tMin = sK.now.cuts[region] + 4, tMax = sK.now.cuts[region + 1] - 2;

            if (region == 0)
                tMin = -64;
            if (region == sK.count - 1)
                tMax = KGEO_TMAX + 64;
            if (tMin != mon->cutMin || tMax != mon->cutMax || x != mon->cutX || y != mon->cutY)
            {
                Cut(ObjTiles(mon->picTile), ObjTiles(mon->cutTile), 8, 8, x - 32, y - 32, tMin, tMax);
                mon->cutMin = tMin, mon->cutMax = tMax, mon->cutX = x, mon->cutY = y;
            }
            sprite->oam.tileNum = mon->cutTile;
            sprite->subpriority = 4 + region;
        }
    }

    region = (sK.chosen == KPARTY_NONE) ? -1 : RegionOf(sK.chosen);
    if ((s32)region >= 0 && sK.mons[sK.chosen].spriteId != SPRITE_NONE)
    {
        static const s8 sAround[4][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        struct Sprite *shadow = &gSprites[sK.shadowId];
        s32 x = sK.now.x[region], y = sK.now.y[region], drop = sK.mons[sK.chosen].drop * sK.mons[sK.chosen].weight / 16;
        s32 tMin = sK.now.cuts[region] + 8, tMax = sK.now.cuts[region + 1] - 6;

        for (i = 0; i < 4; i++)
        {
            struct Sprite *sprite = &gSprites[sK.outlineIds[i]];

            sprite->x = x + sAround[i][0];
            sprite->y = y + drop + sAround[i][1];
            sprite->invisible = sK.chosenStale || sK.pending || sK.animState >= ANIM_START;     // not before its tiles are made, nor while it moves
        }
        if (region == 0)
            tMin = -64;
        if (region == sK.count - 1)
            tMax = KGEO_TMAX + 64;
        if (tMin != sK.shadowMin || tMax != sK.shadowMax || x != sK.shadowX || y != sK.shadowY)
        {
            Cut(sMarksGfx, ObjTiles(sK.marksTile), 8, 4, x - 32, y + 11, tMin, tMax);
            sK.shadowMin = tMin, sK.shadowMax = tMax, sK.shadowX = x, sK.shadowY = y;
        }
        shadow->x = x;
        shadow->y = y + 27;
        // The third generation's rule: only those that stand off the ground (an elevation) cast a shadow
        shadow->invisible = sK.mons[sK.chosen].isEgg || gSpeciesInfo[sK.mons[sK.chosen].species].enemyMonElevation == 0;
    }
    else
    {
        for (i = 0; i < 4; i++)
            gSprites[sK.outlineIds[i]].invisible = TRUE;
        gSprites[sK.shadowId].invisible = TRUE;
    }

    if (sK.chosen != KPARTY_NONE)
    {
        u8 x, y;

        KParty_GetIconPos(sK.chosen, &x, &y);
        gSprites[sK.markId].x = x;
        gSprites[sK.markId].y = KGEO_TOP;
        gSprites[sK.markId].invisible = FALSE;
    }
    else
    {
        gSprites[sK.markId].invisible = TRUE;
    }
}

// The chosen one's outline (its picture all in one color, shown four times around it) and its types' icons.
static void MakeChosenSprites(void)
{
    const struct KMon *mon;
    u32 i, count = 0;

    sK.chosenStale = FALSE;
    gSprites[sK.typeIds[0]].invisible = TRUE;
    gSprites[sK.typeIds[1]].invisible = TRUE;
    if (sK.chosen == KPARTY_NONE)
        return;
    mon = &sK.mons[sK.chosen];
    if (mon->spriteId != SPRITE_NONE)
    {
        const u32 *src = ObjTiles(mon->picTile);
        u32 *dest = ObjTiles(sK.outlineTile);

        for (i = 0; i < PIC_TILES * 8; i++)
        {
            u32 word = src[i];

            dest[i] = (word | word >> 1 | word >> 2 | word >> 3) & 0x11111111;
        }
    }
    if (!mon->isEgg)
        count = (mon->types[1] != mon->types[0] && mon->types[1] != TYPE_NONE && mon->types[1] != TYPE_MYSTERY) ? 2 : 1;
    for (i = 0; i < count; i++)
    {
        u32 type = mon->types[i];

        if (type >= NUM_TYPE_CHIPS)
            type = TYPE_NORMAL;
        if (gKuroniaLanguage != KLANG_SPANISH)
            type += NUM_TYPE_CHIPS;
        CpuCopy32(&sTypeChipsGfx[type * 64], ObjTiles(sK.typesTile + i * 8), 8 * TILE_SIZE_4BPP);
        gSprites[sK.typeIds[i]].data[0] = 6 + i * 34 + 16;      // where it is on the plate
        gSprites[sK.typeIds[i]].data[1] = TRUE;
    }
    for (; i < 2; i++)
        gSprites[sK.typeIds[i]].data[1] = FALSE;
}

static void PlaceTypeIcons(void)
{
    u32 i;

    for (i = 0; i < 2; i++)
    {
        struct Sprite *sprite = &gSprites[sK.typeIds[i]];

        sprite->x = sK.now.plateX + sprite->data[0];
        sprite->y = sK.now.plateY + 18 + 8;
        sprite->invisible = !(sprite->data[1] && sK.plateOn && sK.chosen != KPARTY_NONE);
    }
}

// --- the chosen one's animation -----------------------------------------------------------------------------------
// Once its region has widened, the chosen Pokemon does what it does when it enters a battle: its second frame
// (unpacked then into its cut picture's tiles, which the chosen one does not use) and its movement.

static void StopAnim(void)
{
    if (sK.animState >= ANIM_START && sK.mons[sK.animSlot].present && sK.mons[sK.animSlot].spriteId != SPRITE_NONE)
    {
        struct KMon *mon = &sK.mons[sK.animSlot];
        struct Sprite *sprite = &gSprites[mon->spriteId];

        if (sprite->oam.affineMode != ST_OAM_AFFINE_OFF)
        {
            FreeOamMatrix(sprite->oam.matrixNum);
            sprite->oam.affineMode = ST_OAM_AFFINE_OFF;
            sprite->oam.matrixNum = 0;
            CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, ST_OAM_AFFINE_OFF);
        }
        sprite->hFlip = FALSE;
        sprite->x2 = sprite->y2 = 0;
        sprite->callback = SpriteCallbackDummy;
        sprite->oam.tileNum = (sK.animSlot == sK.chosen) ? mon->picTile : mon->cutTile;
        mon->cutMin = mon->cutMax = -1;     // its cut picture is to be made again
        sK.stale = TRUE;
    }
    sK.animState = ANIM_NONE;
}

static void RunAnim(void)
{
    struct KMon *mon;
    struct Sprite *sprite;

    if (sK.animState == ANIM_NONE)
        return;
    if (sK.chosen == KPARTY_NONE || sK.chosen != sK.animSlot || !sK.mons[sK.chosen].present || sK.mons[sK.chosen].spriteId == SPRITE_NONE)
    {
        StopAnim();
        return;
    }
    mon = &sK.mons[sK.chosen];
    sprite = &gSprites[mon->spriteId];
    switch (sK.animState)
    {
    case ANIM_WAIT:
        if (sK.pending == 0 && sK.step >= sK.steps && !sK.orderStale)
        {
            void *buffer;

            if (mon->isEgg || mon->look == KPARTY_LOOK_FAINTED)
            {
                sK.animState = ANIM_NONE;
                break;
            }
            sK.animCmd = 0xFF;      // no second frame
            if (HasTwoFramesAnimation(mon->species) && (buffer = Alloc(MON_PIC_SIZE * MAX_MON_PIC_FRAMES)) != NULL)
            {
                LoadSpecialPokePicIsEgg(buffer, mon->species, mon->personality, TRUE, FALSE);
                CpuCopy32((u8 *)buffer + MON_PIC_SIZE, ObjTiles(mon->cutTile), MON_PIC_SIZE);
                Free(buffer);
                sK.animCmd = 0;
            }
            sK.animTimer = 0;
            sK.animState = ANIM_START;
        }
        break;
    case ANIM_START:
        {
            u32 i;

            for (i = 0; i < ARRAY_COUNT(sprite->data); i++)
                sprite->data[i] = 0;
            sprite->data[1] = TRUE;     // not mirrored
            for (i = 0; i < 4; i++)
                gSprites[sK.outlineIds[i]].invisible = TRUE;    // the outline is the first frame's
            StartMonSummaryAnimation(sprite, gSpeciesInfo[mon->species].frontAnimId);
            sK.animState = ANIM_PLAY;
        }
        __attribute__((fallthrough));
    case ANIM_PLAY:
        if (sK.animCmd != 0xFF)
        {
            // The frames, by the species' own list
            if (sK.animTimer != 0)
            {
                sK.animTimer--;
            }
            else
            {
                const union AnimCmd *cmd = &gSpeciesInfo[mon->species].frontAnimFrames[1][sK.animCmd];

                if (cmd->type < 0)
                {
                    sK.animCmd = 0xFF;
                    sprite->oam.tileNum = mon->picTile;
                }
                else
                {
                    sprite->oam.tileNum = cmd->frame.imageValue ? mon->cutTile : mon->picTile;
                    sK.animTimer = cmd->frame.duration ? cmd->frame.duration - 1 : 0;
                    sK.animCmd++;
                }
            }
        }
        if (sK.animCmd == 0xFF && sprite->callback == SpriteCallbackDummy)
            StopAnim();     // both done
        break;
    }
}

// --- the whole ----------------------------------------------------------------------------------------------------

static void Redraw(void)
{
    u32 slot;
    bool32 transferWasOff = gPaletteFade.bufferTransferDisabled;

    gPaletteFade.bufferTransferDisabled = TRUE;     // should a frame end in the middle of this, no half of the new colors is shown

    SetFieldColors();
    SetStripColors();
    for (slot = 0; slot < PARTY_SIZE; slot++)
    {
        struct KMon *mon = &sK.mons[slot];

        if (mon->present && (mon->colorsStale || mon->weight != mon->weightFrom || sK.step <= 1))
        {
            SetPicColors(mon);
            mon->colorsStale = FALSE;
        }
    }
    DrawField();
    if (sK.chosenStale)
        MakeChosenSprites();
    PlaceSprites();
    sK.stale = FALSE;
    gPaletteFade.bufferTransferDisabled = transferWasOff;
}

static void SetTarget(bool32 atOnce)
{
    s32 region = (sK.chosen == KPARTY_NONE) ? -1 : RegionOf(sK.chosen);
    const struct KGeometry *geo;
    u32 i;

    if (sK.count == 0)
        return;
    geo = &sGeometry[sK.count - 1][region < 0 ? sK.count : (u32)region];
    sK.from = sK.now;
    for (i = 0; i <= PARTY_SIZE; i++)
        sK.to.cuts[i] = geo->cuts[i];
    for (i = 0; i < PARTY_SIZE; i++)
    {
        sK.to.x[i] = geo->x[i];
        sK.to.y[i] = geo->y[i];
        sK.mons[i].weightFrom = sK.mons[i].weight;
    }
    if (region >= 0)
    {
        sK.to.plateX = geo->plateX;
        sK.to.plateY = geo->plateY;
        if (!sK.plateOn)        // it was not there: it does not slide in from where it last was
            sK.from.plateX = sK.to.plateX, sK.from.plateY = sK.to.plateY;
    }
    sK.step = 0;
    sK.steps = atOnce ? 1 : STEPS;
}

static void RecomputeOrder(void)
{
    u32 slot;

    sK.count = 0;
    for (slot = 0; slot < PARTY_SIZE; slot++)
    {
        if (sK.mons[slot].present)
            sK.order[sK.count++] = slot;
        sK.mons[slot].cutMin = sK.mons[slot].cutMax = -1;
    }
    if (sK.chosen != KPARTY_NONE && !sK.mons[sK.chosen].present)
        sK.chosen = KPARTY_NONE;
    sK.orderStale = FALSE;
    sK.chosenStale = TRUE;
    SetTarget(TRUE);
}

void KParty_Update(void)
{
    u32 i;
    bool32 plateOn;

    if (sK.map == NULL)
        return;
    if (sK.orderStale)
    {
        sK.pending = 0;
        RecomputeOrder();
    }
    if (sK.pending == 2)
    {
        for (i = 0; i < 4; i++)
            gSprites[sK.outlineIds[i]].invisible = TRUE;
        gSprites[sK.typeIds[0]].data[1] = gSprites[sK.typeIds[1]].data[1] = FALSE;
        sK.pending = 1;
    }
    else if (sK.pending == 1)
    {
        sK.pending = 0;
        sK.chosenStale = TRUE;
        SetTarget(FALSE);
        if (sK.chosen != KPARTY_NONE)
        {
            sK.animState = ANIM_WAIT;
            sK.animSlot = sK.chosen;
        }
    }
    if (sK.step < sK.steps)
    {
        u32 left = sK.steps - sK.step - 1;
        s32 eased = 256 - (s32)(left * left * 256) / (sK.steps * sK.steps);     // quick at first, then slower

        sK.step++;
        #define LERP(field) sK.now.field = sK.from.field + (sK.to.field - sK.from.field) * eased / 256
        for (i = 0; i <= PARTY_SIZE; i++)
        {
            LERP(cuts[i]);
            sK.now.cuts[i] &= ~1;       // even, so a cut is a clean line
        }
        for (i = 0; i < PARTY_SIZE; i++)
        {
            struct KMon *mon = &sK.mons[i];
            s32 target = (i == sK.chosen) ? 16 : 0;

            LERP(x[i]);
            LERP(y[i]);
            mon->weight = mon->weightFrom + (target - (s32)mon->weightFrom) * eased / 256;
        }
        LERP(plateX);
        LERP(plateY);
        #undef LERP
        Redraw();
        for (i = 0; i < PARTY_SIZE; i++)
        {
            if (sK.step == sK.steps)
                sK.mons[i].weightFrom = sK.mons[i].weight;
        }
    }
    else if (sK.stale || sK.chosenStale)
    {
        Redraw();
    }

    RunAnim();

    plateOn = sK.plateWanted && sK.chosen != KPARTY_NONE;
    if (plateOn != sK.plateOn)
    {
        sK.plateOn = plateOn;
        if (plateOn)
            ShowBg(KPARTY_BG_PLATE);
        else
            HideBg(KPARTY_BG_PLATE);
    }
    PlaceTypeIcons();
}

void KParty_VBlank(void)
{
    if (sK.map == NULL)
        return;
    SetGpuReg(REG_OFFSET_BG0HOFS, (-sK.now.plateX) & 0x1FF);
    SetGpuReg(REG_OFFSET_BG0VOFS, (-sK.now.plateY) & 0x1FF);
}

static const struct OamData sOamPic = { .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2 };
static const struct OamData sOamShadow = { .shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 2, .objMode = ST_OAM_OBJ_BLEND };
static const struct OamData sOamMark = { .shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1 };
static const struct OamData sOamType = { .shape = SPRITE_SHAPE(32x16), .size = SPRITE_SIZE(32x16), .priority = 1 };

#define TEMPLATE(tiles, colors, oamData) { .tileTag = tiles, .paletteTag = colors, .oam = &oamData, .anims = gDummySpriteAnimTable, \
                                           .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy }
static const struct SpriteTemplate sPicTemplates[PARTY_SIZE] =
{
    TEMPLATE(TAG_PIC + PARTY_SIZE + 0, TAG_PIC + 0, sOamPic), TEMPLATE(TAG_PIC + PARTY_SIZE + 1, TAG_PIC + 1, sOamPic),
    TEMPLATE(TAG_PIC + PARTY_SIZE + 2, TAG_PIC + 2, sOamPic), TEMPLATE(TAG_PIC + PARTY_SIZE + 3, TAG_PIC + 3, sOamPic),
    TEMPLATE(TAG_PIC + PARTY_SIZE + 4, TAG_PIC + 4, sOamPic), TEMPLATE(TAG_PIC + PARTY_SIZE + 5, TAG_PIC + 5, sOamPic),
};
static const struct SpriteTemplate sShadowTemplate = TEMPLATE(TAG_MARKS, TAG_MARKS, sOamShadow);
static const struct SpriteTemplate sMarkTemplate = TEMPLATE(TAG_MARKS, TAG_MARKS, sOamMark);
static const struct SpriteTemplate sOutlineTemplate = TEMPLATE(TAG_OUTLINE, TAG_MARKS, sOamPic);
static const struct SpriteTemplate sTypeTemplate = TEMPLATE(TAG_TYPES, TAG_TYPES, sOamType);

static u8 MakeSprite(const struct SpriteTemplate *template, u32 subpriority)
{
    u8 spriteId = CreateSprite(template, 0, -64, subpriority);

    if (spriteId == MAX_SPRITES)
        return SPRITE_NONE;
    gSprites[spriteId].invisible = TRUE;
    return spriteId;
}

void KParty_Init(u16 *fieldTilemap)
{
    struct SpriteSheet sheet;
    struct SpritePalette palette;
    u32 i;

    memset(&sK, 0, sizeof(sK));
    sK.map = fieldTilemap;
    sK.chosen = KPARTY_NONE;
    sK.plateWanted = TRUE;
    for (i = 0; i < PARTY_SIZE; i++)
        sK.mons[i].spriteId = SPRITE_NONE;

    // The field: nothing yet; its background stands 4 pixels up
    CpuFill32(0, (void *)BG_CHAR_ADDR(2), (1 + 2 * FIELD_TILES) * TILE_SIZE_4BPP);
    memset(fieldTilemap, 0, BG_SCREEN_SIZE);
    ChangeBgY(KPARTY_BG_FIELD, 4 << 8, BG_COORD_SET);
    SetColor(0, RGB(1, 1, 2));
    ScheduleBgCopyTilemapToVram(KPARTY_BG_FIELD);

    // The plate (and the place the others' data is drawn in)
    LoadPalette(sPlatePal, BG_PLTT_ID(KPARTY_PAL_PLATE), PLTT_SIZE_4BPP);
    LoadPalette(sPlatePal, BG_PLTT_ID(KPARTY_PAL_SCRATCH), PLTT_SIZE_4BPP);
    FillWindowPixelBuffer(KPARTY_WIN_PLATE, PIXEL_FILL(0));
    FillWindowPixelBuffer(KPARTY_WIN_SCRATCH, PIXEL_FILL(0));
    PutWindowTilemap(KPARTY_WIN_PLATE);
    CopyWindowToVram(KPARTY_WIN_PLATE, COPYWIN_FULL);
    HideBg(KPARTY_BG_PLATE);

    // Strip and foot
    LoadPalette(sStripPal, BG_PLTT_ID(KPARTY_PAL_STRIP), PLTT_SIZE_4BPP);
    FillWindowPixelBuffer(KPARTY_WIN_STRIP, PIXEL_FILL(0));
    BlitBitmapToWindow(KPARTY_WIN_STRIP, sStripGfx, 0, 0, 240, 32);
    PutWindowTilemap(KPARTY_WIN_STRIP);
    CopyWindowToVram(KPARTY_WIN_STRIP, COPYWIN_FULL);
    LoadPalette(sFootPal, BG_PLTT_ID(KPARTY_PAL_FOOT), PLTT_SIZE_4BPP);        // its first two are the bar's
    KParty_DrawFoot(FALSE, FALSE, NULL);

    // Sprites. The shadow under the chosen picture is half see-through over the field: black gives 5/16 of the
    // field's color, and its ring's color (set with the field's) adds to that.
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT2_BG1);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(8, 5));
    palette.data = sBlankPal;
    palette.tag = TAG_MARKS;
    sK.uiPalette = LoadSpritePalette(&palette);
    palette.data = sTypeChipsPal;
    palette.tag = TAG_TYPES;
    LoadSpritePalette(&palette);
    sheet.data = sMarksGfx;
    sheet.size = sizeof(sMarksGfx);
    sheet.tag = TAG_MARKS;
    sK.marksTile = LoadSpriteSheet(&sheet);
    sheet.data = sTypeChipsGfx;         // only to have the tiles: they are written over
    sheet.size = PIC_TILES * TILE_SIZE_4BPP;
    sheet.tag = TAG_OUTLINE;
    sK.outlineTile = LoadSpriteSheet(&sheet);
    sheet.size = 16 * TILE_SIZE_4BPP;
    sheet.tag = TAG_TYPES;
    sK.typesTile = LoadSpriteSheet(&sheet);

    sK.shadowId = MakeSprite(&sShadowTemplate, 40);
    sK.markId = MakeSprite(&sMarkTemplate, 0);
    gSprites[sK.markId].oam.tileNum = sK.marksTile + 32;
    for (i = 0; i < 4; i++)
        sK.outlineIds[i] = MakeSprite(&sOutlineTemplate, 2);
    for (i = 0; i < 2; i++)
    {
        sK.typeIds[i] = MakeSprite(&sTypeTemplate, 0);
        gSprites[sK.typeIds[i]].oam.tileNum = sK.typesTile + i * 8;
    }
    sK.shadowMin = sK.shadowMax = -1;
}

void KParty_ClearMon(u8 slot)
{
    struct KMon *mon = &sK.mons[slot];

    if (!mon->present)
        return;
    if (sK.animSlot == slot)
        StopAnim();
    if (mon->spriteId != SPRITE_NONE)
    {
        DestroySprite(&gSprites[mon->spriteId]);
        FreeSpriteTilesByTag(TAG_PIC + slot);
        FreeSpriteTilesByTag(TAG_PIC + PARTY_SIZE + slot);
        FreeSpritePaletteByTag(TAG_PIC + slot);
    }
    mon->present = FALSE;
    mon->spriteId = SPRITE_NONE;
    sK.orderStale = TRUE;
}

bool32 KParty_HasMon(u8 slot, enum Species species, u32 personality, bool32 isEgg)
{
    const struct KMon *mon = &sK.mons[slot];

    if (species == SPECIES_NONE)
        return !mon->present;
    return mon->present && mon->species == species && mon->personality == personality && mon->isEgg == isEgg;
}

void KParty_SetMon(u8 slot, enum Species species, u32 personality, bool32 isShiny, bool32 isEgg)
{
    struct KMon *mon = &sK.mons[slot];
    void *buffer;

    KParty_ClearMon(slot);
    if (species == SPECIES_NONE)
        return;
    mon->present = TRUE;
    mon->isEgg = isEgg;
    mon->isShiny = isShiny;
    mon->species = species;
    mon->personality = personality;
    mon->look = KPARTY_LOOK_NORMAL;
    mon->types[0] = isEgg ? TYPE_NORMAL : GetSpeciesType(species, 0);
    mon->types[1] = isEgg ? TYPE_NORMAL : GetSpeciesType(species, 1);
    mon->weight = mon->weightFrom = 0;
    mon->colorsStale = TRUE;
    mon->drop = isEgg ? 0 : (s32)gSpeciesInfo[species].frontPicYOffset - (s32)gSpeciesInfo[species].enemyMonElevation;
    mon->spriteId = SPRITE_NONE;
    mon->palette = GetMonSpritePalFromSpeciesAndPersonalityIsEgg(species, isShiny, personality, isEgg);
    sK.orderStale = TRUE;

    buffer = Alloc(MON_PIC_SIZE * MAX_MON_PIC_FRAMES);
    if (buffer != NULL)
    {
        struct SpriteSheet sheet = { .data = buffer, .size = PIC_TILES * TILE_SIZE_4BPP, .tag = TAG_PIC + slot };
        struct SpritePalette palette = { .data = mon->palette, .tag = TAG_PIC + slot };

        LoadSpecialPokePicIsEgg(buffer, species, personality, TRUE, isEgg);
        mon->picTile = LoadSpriteSheet(&sheet);
        sheet.tag = TAG_PIC + PARTY_SIZE + slot;
        mon->cutTile = LoadSpriteSheet(&sheet);
        Free(buffer);
        if (LoadSpritePalette(&palette) != 0xFF)
            mon->spriteId = MakeSprite(&sPicTemplates[slot], 4);
        if (mon->spriteId == SPRITE_NONE)
        {
            FreeSpriteTilesByTag(TAG_PIC + slot);
            FreeSpriteTilesByTag(TAG_PIC + PARTY_SIZE + slot);
            FreeSpritePaletteByTag(TAG_PIC + slot);
        }
    }
}

void KParty_SwapMons(u8 slot1, u8 slot2)
{
    // Told apart by their tags, the sprites cannot change places: both are made anew
    struct KMon a = sK.mons[slot1], b = sK.mons[slot2];

    KParty_ClearMon(slot1);
    KParty_ClearMon(slot2);
    if (b.present)
    {
        KParty_SetMon(slot1, b.species, b.personality, b.isShiny, b.isEgg);
        sK.mons[slot1].look = b.look;
    }
    if (a.present)
    {
        KParty_SetMon(slot2, a.species, a.personality, a.isShiny, a.isEgg);
        sK.mons[slot2].look = a.look;
    }
}

void KParty_SetLook(u8 slot, u8 look)
{
    struct KMon *mon = &sK.mons[slot];

    if (mon->present && mon->look != look)
    {
        mon->look = look;
        mon->colorsStale = TRUE;
        sK.stale = TRUE;
    }
}

void KParty_Choose(u8 slot, bool32 atOnce)
{
    if (slot != KPARTY_NONE && (slot >= PARTY_SIZE || !sK.mons[slot].present))
        slot = KPARTY_NONE;
    if (slot == sK.chosen && !atOnce)
        return;
    StopAnim();
    sK.chosen = slot;
    if (atOnce)
    {
        sK.pending = 0;
        sK.chosenStale = TRUE;
        if (!sK.orderStale)
            SetTarget(TRUE);
    }
    else
    {
        // The outline's and the type icons' tiles are written while they may be on screen: they are hidden for a
        // frame first, and the region begins to widen in the next one
        sK.pending = 2;
    }
}

// The menu's own layer, the strip and the bar keep their light. The shadow under the chosen picture stays as it is: a
// see-through sprite blends whatever the effect.
void KParty_Dim(bool32 on)
{
    if (on)
    {
        SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(0, DISPLAY_WIDTH));
        SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(KGEO_TOP, KGEO_FOOT));
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG_ALL | WININ_WIN0_OBJ | WININ_WIN0_CLR);
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ);
        SetGpuReg(REG_OFFSET_BLDY, 8);
        SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG1 | BLDCNT_TGT1_BG3 | BLDCNT_TGT1_OBJ | BLDCNT_EFFECT_DARKEN | BLDCNT_TGT2_BG1);
        SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
    }
    else
    {
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
        SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT2_BG1);
    }
}

void KParty_ShowPlate(bool32 show)
{
    sK.plateWanted = show;
}

void KParty_GetIconPos(u8 slot, u8 *x, u8 *y)
{
    *x = 22 + 39 * slot;
    *y = 10;
}

// --- the plate ----------------------------------------------------------------------------------------------------

void KParty_PlateLook(u8 windowId, u8 slot)
{
    static const u8 sFaintedAccent[3] = {255, 170, 180};
    const struct KMon *mon = &sK.mons[slot];
    u32 index = BG_PLTT_ID(GetWindowAttribute(windowId, WINDOW_PALETTE_NUM));
    const u8 *type = TypeColor(mon);
    u8 c[3];

    Mix(c, sPlateGround, type, 115);
    SetColor(index + C_HEAD, Pack(c));
    Mix(c, type, sWhite, 141);
    SetColor(index + C_ACCENT, mon->look == KPARTY_LOOK_FAINTED ? Pack(sFaintedAccent) : Pack(c));
    Mix(c, sPlateGround, type, 90);
    SetColor(index + C_INNER, Pack(c));
}

void KParty_BlitPlate(u8 windowId, u8 x, u8 y, u8 width, u8 height)
{
    if (width == 0 && height == 0)
    {
        // All of it: the picture has the window's own layout
        CpuCopy32(sPlateGfx, gWindows[windowId].tileData, sizeof(sPlateGfx));
        return;
    }
    if (x >= KPARTY_PLATE_W || y >= KPARTY_PLATE_H)
        return;
    if (x + width > KPARTY_PLATE_W)
        width = KPARTY_PLATE_W - x;
    if (y + height > KPARTY_PLATE_H)
        height = KPARTY_PLATE_H - y;
    // What was there goes first: the plate's own pixels are laid over, and where it has none the field shows.
    KuroniaFillRect(windowId, C_NONE, x * 8, y * 8, width * 8, height * 8);
    BlitBitmapRectToWindow(windowId, sPlateGfx, x * 8, y * 8, 8 * KPARTY_PLATE_W, 8 * KPARTY_PLATE_H, x * 8, y * 8, width * 8, height * 8);
}

static void Bit(u8 windowId, u16 srcX, u16 srcY, u16 x, u16 y, u16 width, u16 height)
{
    BlitBitmapRectToWindow(windowId, sBitsGfx, srcX, srcY, BITS_W, BITS_H, x, y, width, height);
}

// Tessera Kuronia's HP: its slanted label ("PS" in Spanish), a gauge as wide as the plate and the fill, green,
// yellow under half and red under a fifth, in two tones as in battle.
void KParty_DrawHp(u8 windowId, u16 hp, u16 maxHp)
{
    u32 fill = 0, bright = C_GREEN, deep = C_GREEN2;

    Bit(windowId, gKuroniaLanguage == KLANG_SPANISH ? 16 : 0, 0, 6, 34, 16, 7);
    KuroniaFillRect(windowId, C_DARK, KPARTY_GAUGE_X - 1, KPARTY_GAUGE_Y - 1, KPARTY_GAUGE_W + 2, 5);
    KuroniaFillRect(windowId, C_GREY, KPARTY_GAUGE_X, KPARTY_GAUGE_Y, KPARTY_GAUGE_W, 3);
    KuroniaFillRect(windowId, C_WHITE, KPARTY_GAUGE_X, KPARTY_GAUGE_Y + 1, KPARTY_GAUGE_W, 1);
    if (maxHp != 0 && hp != 0)
    {
        fill = (u32)hp * KPARTY_GAUGE_W / maxHp;
        if (fill == 0)
            fill = 1;
        if (fill > KPARTY_GAUGE_W)
            fill = KPARTY_GAUGE_W;
        if ((u32)hp * 5 <= maxHp)
            bright = C_RED, deep = C_RED2;
        else if ((u32)hp * 2 <= maxHp)
            bright = C_YELLOW, deep = C_YELLOW2;
        KuroniaFillRect(windowId, deep, KPARTY_GAUGE_X, KPARTY_GAUGE_Y, fill, 3);
        KuroniaFillRect(windowId, bright, KPARTY_GAUGE_X, KPARTY_GAUGE_Y + 1, fill, 1);
    }
}

// "181/231" in Kuronia's slanted digits, against the plate's right end.
void KParty_DrawHpNumbers(u8 windowId, u16 hp, u16 maxHp)
{
    u8 glyphs[10];
    u32 count = 0, i, value, div;
    s32 x;

    for (i = 0; i < 2; i++)
    {
        bool32 started = FALSE;

        value = (i == 0) ? hp : maxHp;
        for (div = 1000; div != 0; div /= 10)
        {
            u32 digit = value / div % 10;

            if (digit != 0 || started || div == 1)
            {
                glyphs[count++] = digit;
                started = TRUE;
            }
        }
        if (i == 0)
            glyphs[count++] = 10;       // the slash
    }
    x = 8 * KPARTY_PLATE_W - 6;
    for (i = 0; i < count; i++)
        x -= (glyphs[i] == 10) ? 5 : 7;
    for (i = 0; i < count; i++)
    {
        Bit(windowId, glyphs[i] * 8, 8, x, 42, 8, 8);
        x += (glyphs[i] == 10) ? 5 : 7;
    }
}

// The name, a star if it is shiny, and the level against the plate's right end: as the summary's.
void KParty_DrawHead(u8 windowId, const u8 *name, bool32 isShiny, u8 level)
{
    static const u8 sStar[7] = {0x08, 0x08, 0x7F, 0x3E, 0x1C, 0x36, 0x22};
    static const u8 sNameColors[] = {TEXT_COLOR_TRANSPARENT, C_WHITE, C_DARK}, sLevelColors[] = {TEXT_COLOR_TRANSPARENT, C_YELLOW, C_DARK};
    s32 right = 90, room, font, i, column;

    KParty_BlitPlate(windowId, 0, 0, KPARTY_PLATE_W, 2);
    if (level != 0)
    {
        u8 text[8], *end = StringCopy(text, gKuroniaLanguage == KLANG_SPANISH ? COMPOUND_STRING("Nv") : gText_LevelSymbol);

        ConvertIntToDecimalStringN(end, level, STR_CONV_MODE_LEFT_ALIGN, 3);
        right -= GetStringWidth(FONT_SMALL, text, 0);
        AddTextPrinterParameterized3(windowId, FONT_SMALL, right, 1, sLevelColors, TEXT_SKIP_DRAW, text);
        right -= 3;
    }
    room = right - 6 - (isShiny ? 9 : 0);
    font = GetFontIdToFit(name, FONT_NORMAL, 0, room);
    AddTextPrinterParameterized3(windowId, font, 6, 1, sNameColors, TEXT_SKIP_DRAW, name);
    if (isShiny)
    {
        s32 x = 6 + min(room, GetStringWidth(font, name, 0)) + 2;

        for (i = 0; i < 7; i++)
            for (column = 0; column < 7; column++)
                if (sStar[i] >> column & 1)
                    KuroniaFillRect(windowId, C_YELLOW, x + column, 5 + i, 1, 1);
    }
}

void KParty_DrawGender(u8 windowId, u8 gender)
{
    if (gender == MON_MALE)
        Bit(windowId, 0, 16, 82, 20, 8, 10);
    else if (gender == MON_FEMALE)
        Bit(windowId, 8, 16, 82, 20, 8, 10);
}

// The state's tag under the gauge, with its two colors in the window's palette.
void KParty_DrawState(u8 windowId, u8 ailment)
{
    static const s8 sTags[] =
    {
        [AILMENT_NONE] = -1, [AILMENT_PSN] = 0, [AILMENT_PRZ] = 1, [AILMENT_SLP] = 2, [AILMENT_FRZ] = 3,
        [AILMENT_BRN] = 4, [AILMENT_PKRS] = -1, [AILMENT_FNT] = 5, [AILMENT_FRB] = 3,
    };
    s32 tag = (ailment < ARRAY_COUNT(sTags)) ? sTags[ailment] : -1;

    KParty_BlitPlate(windowId, 0, 5, 5, 2);
    if (tag >= 0)
    {
        LoadPalette(sStateColors[tag], BG_PLTT_ID(GetWindowAttribute(windowId, WINDOW_PALETTE_NUM)) + C_STATE1, sizeof(sStateColors[tag]));
        Bit(windowId, tag * 32, 32, 6, 42, 28, 8);
    }
}

// --- the foot -----------------------------------------------------------------------------------------------------

static void Button(const u8 *text, u32 cell, s32 x, u32 width)
{
    static const u8 sColors[] = {TEXT_COLOR_TRANSPARENT, FT_WHITE, FT_SHADE};

    BlitBitmapRectToWindow(KPARTY_WIN_FOOT, sButtonsGfx, 0, cell * 16, 64, 48, x, 1, width, 14);
    if (text != NULL)
        AddTextPrinterParameterized3(KPARTY_WIN_FOOT, FONT_SMALL, x + ((s32)width - GetStringWidth(FONT_SMALL, text, 0)) / 2, 1, sColors, TEXT_SKIP_DRAW, text);
}

void KParty_DrawFoot(bool32 cancel, bool32 confirm, const u8 *confirmText)
{
    static const struct KuroniaKeyColors sColors = {FT_CANCEL, FT_CANCEL + 1, FT_SHADE};
    s32 right = KBAR_RIGHT;

    KuroniaBar(KPARTY_WIN_FOOT, FT_BACK, FT_LINE);
    if (cancel)         // the cursor can stand on it: it lights then
        right = KuroniaKeyRight(KPARTY_WIN_FOOT, right, KBAR_KEY_Y, &sColors, gKKeyText_B, gKKeyText_Back);
    if (cancel && confirm)
        Button(confirmText, 2, right + 4 - 44, 44);
    KParty_LightButton(FALSE, FALSE);
    KParty_LightButton(TRUE, FALSE);
    PutWindowTilemap(KPARTY_WIN_FOOT);
    CopyWindowToVram(KPARTY_WIN_FOOT, COPYWIN_FULL);
}

void KParty_LightButton(bool32 confirm, bool32 on)
{
    static const u16 sBackColors[2][2] = {{KBAR_GREY, RGB(30, 30, 31)}, {RGB(9, 27, 30), RGB(9, 27, 30)}};

    if (confirm)
        LoadPalette(sButtonColors[on ? 1 : 0], BG_PLTT_ID(KPARTY_PAL_FOOT) + FT_CONFIRM, sizeof(sButtonColors[0]));
    else
        LoadPalette(sBackColors[on ? 1 : 0], BG_PLTT_ID(KPARTY_PAL_FOOT) + FT_CANCEL, sizeof(sBackColors[0]));
}

// The boxes the game draws by itself (messages, what to do with a Pokemon, yes or no) take their frame from
// `frameTile` with `framePalette`, and their inside and letters from the two text palettes: all made dark here,
// the inside as the foot's ground, where the short messages stand without a frame.
void KParty_LoadBoxes(u8 bg, u16 frameTile, u8 framePalette, u8 textPalette1, u8 textPalette2)
{
    static const u16 sLine[] = { KBAR_LINE };
    static const u16 sBoxColors[] = { RGB(1, 1, 2), RGB(29, 30, 31), RGB(6, 8, 12) };       // inside, letters, their shadow

    LoadBgTiles(bg, sFrameGfx, sizeof(sFrameGfx), frameTile);
    LoadPalette(sFramePal, BG_PLTT_ID(framePalette), PLTT_SIZE_4BPP);
    LoadPalette(gStandardMenuPalette, BG_PLTT_ID(textPalette1), PLTT_SIZE_4BPP);
    LoadPalette(sBoxColors, BG_PLTT_ID(textPalette1) + 1, sizeof(sBoxColors));
    LoadPalette(gStandardMenuPalette, BG_PLTT_ID(textPalette2), PLTT_SIZE_4BPP);
    LoadPalette(sBoxColors, BG_PLTT_ID(textPalette2) + 1, sizeof(sBoxColors));
    LoadPalette(sLine, BG_PLTT_ID(textPalette1) + KPARTY_BAR_LINE, sizeof(sLine));
    LoadPalette(sLine, BG_PLTT_ID(textPalette2) + KPARTY_BAR_LINE, sizeof(sLine));
}
