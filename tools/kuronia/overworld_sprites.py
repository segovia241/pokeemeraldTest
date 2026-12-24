#!/usr/bin/env python3
"""The overworld's people in Tessera's Black 2 / White 2 style.

Reads Tessera's character sheets (tools/kuronia/tessera/characters: 96 wide, frames of 32x32, rows facing down, up,
left and right, columns standing and the two steps; the player's sheets have the same four rows again, running)
and writes, for each one, the nine frames the game's standard animation wants in its order (down, up, left
standing; down, up, left stepping twice each; right is left turned over) as one indexed picture with its own
palette, plus src/data/object_events/kuronia_people.h with their data. Run from the project's root.
"""
import os, sys
import numpy as np
from PIL import Image

SRC = 'tools/kuronia/tessera/characters'
OUT = 'graphics/object_events/pics/people/kuronia'
HEADER = 'src/data/object_events/kuronia_people.h'
PLAYERS = ('nate', 'rosa')
FRAME_ORDER = ((0, 0), (1, 0), (2, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 1), (2, 2))     # (row, column)

# which of the game's people each sheet stands in for
PEOPLE = {
    'school_kid_m': ('BOY_1', 'RICH_BOY', 'SCHOOL_KID_M'), 'youngster': ('BOY_2', 'YOUNGSTER'), 'backpacker_m': ('BOY_3', 'CAMPER'),
    'lass': ('GIRL_1', 'LASS'), 'school_kid_f': ('GIRL_2',), 'backpacker_f': ('GIRL_3', 'PICNICKER'),
    'preschooler_m': ('LITTLE_BOY',), 'preschooler_f': ('LITTLE_GIRL', 'TWIN'),
    'pokefan_f': ('WOMAN_1', 'WOMAN_5', 'POKEFAN_F'), 'waitress': ('WOMAN_2',), 'veteran_f': ('WOMAN_3', 'EXPERT_F', 'OLD_WOMAN'),
    'bianca': ('WOMAN_4',), 'pokefan_m': ('MAN_1', 'FAT_MAN', 'POKEFAN_M'), 'worker_26': ('MAN_2',), 'veteran_m': ('MAN_3', 'EXPERT_M'),
    'worker_44': ('MAN_4',), 'gentleman': ('MAN_5', 'OLD_MAN', 'GENTLEMAN'), 'hiker': ('HIKER',), 'fisherman': ('FISHERMAN',),
    'scientist_m': ('SCIENTIST_1', 'SCIENTIST_2'), 'artist': ('ARTIST',), 'baker': ('COOK',), 'clerk_m': ('MART_EMPLOYEE',),
    'birch': ('PROF_BIRCH',), 'nurse': ('NURSE',), 'mom': ('MOM',), 'policeman': ('POLICEMAN',), 'red': ('RED',),
    'nate': ('RIVAL_BRENDAN_NORMAL',), 'rosa': ('RIVAL_MAY_NORMAL',),
    'clerk_f': (), 'janitor': (), 'rival': (),
}


def camel(name):
    return ''.join(p.capitalize() for p in name.split('_'))


def bow(front):
    """the nurse's tenth frame (ANIM_NURSE_BOW): the head lowered over the body, eyes closed. Without it healing never ends"""
    f = front.copy()
    head = front[:19].copy()
    skin = head[17, 15].copy()
    for x0, x1 in ((12, 14), (18, 20)):            # each eye becomes a line
        dark = min((tuple(head[y, x]) for y in range(13, 17) for x in range(x0, x1)), key=lambda c: sum(map(int, c[:3])))
        head[13:17, x0:x1] = skin
        head[16, x0:x1] = dark
    f[:19] = 0
    m = head[..., 3] > 127
    f[2:21][m] = head[m]
    return f


def convert(name):
    a = np.asarray(Image.open(os.path.join(SRC, name + '.png')).convert('RGBA'))
    rows = a.shape[0] // 32
    sets = [0, 4] if rows >= 8 else [0]            # walking, and running for the player's sheets
    frames = [a[(base + r) * 32:(base + r + 1) * 32, c * 32:(c + 1) * 32] for base in sets for r, c in FRAME_ORDER]
    if name == 'nurse':
        frames.append(bow(frames[0]))
    colors = []
    for f in frames:
        for px in f.reshape(-1, 4):
            if px[3] > 127 and tuple(px[:3]) not in colors:
                colors.append(tuple(int(v) for v in px[:3]))
    assert len(colors) <= 15, (name, len(colors))
    clear = (255, 0, 255)
    out = np.zeros((32, 32 * len(frames)), np.uint8)
    for i, f in enumerate(frames):
        for y in range(32):
            for x in range(32):
                if f[y, x, 3] > 127:
                    out[y, i * 32 + x] = 1 + colors.index(tuple(int(v) for v in f[y, x, :3]))
    im = Image.fromarray(out, 'P')
    palette = [clear] + colors + [(0, 0, 0)] * (15 - len(colors))
    im.putpalette([v for c in palette for v in c])
    im.save(os.path.join(OUT, name + '.png'))
    return len(frames)


def main():
    os.makedirs(OUT, exist_ok=True)
    names = sorted(n[:-4] for n in os.listdir(SRC) if n.endswith('.png'))
    lines = ['// Written by tools/kuronia/overworld_sprites.py: the overworld\'s people in Tessera\'s Black 2 / White 2 style.', '']
    tags = ['// their palettes\' tags (each sheet has its own 15 colors)']
    table = ['#define KURONIA_PEOPLE_PALETTES \\']
    for i, name in enumerate(names):
        convert(name)
        c = camel(name)
        tags.append('#define OBJ_EVENT_PAL_TAG_KURONIA_%s 0x%04X' % (name.upper(), 0x1300 + i))
        lines += ['static const u32 sKuroniaPic_%s[] = INCGFX_U32("%s/%s.png", ".4bpp", "-mwidth 4 -mheight 4");' % (c, OUT, name),
                  'static const u16 sKuroniaPal_%s[] = INCGFX_U16("%s/%s.png", ".gbapal");' % (c, OUT, name),
                  'static const struct SpriteFrameImage sPicTable_Kuronia%s[] = {' % c,
                  '    overworld_ascending_frames(sKuroniaPic_%s, 4, 4),' % c, '};']
        if name not in PLAYERS:
            lines += ['const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Kuronia%s = {' % c,
                      '    .tileTag = TAG_NONE,', '    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_%s,' % name.upper(),
                      '    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,', '    .size = 512,', '    .width = 32,', '    .height = 32,',
                      '    .paletteSlot = PALSLOT_NPC_SPECIAL,', '    .shadowSize = SHADOW_SIZE_M,', '    .inanimate = FALSE,',
                      '    .tracks = TRACKS_FOOT,', '    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,',
                      '    .oam = &gObjectEventBaseOam_32x32,', '    .subspriteTables = sOamTables_32x32,',
                      '    .anims = %s,' % ('sAnimTable_Nurse' if name == 'nurse' else 'sAnimTable_Standard'), '    .images = sPicTable_Kuronia%s,' % c, '};']
        lines.append('')
        table.append('    {sKuroniaPal_%s, OBJ_EVENT_PAL_TAG_KURONIA_%s}, \\' % (c, name.upper()))
    # the player's sheets as people too (the rival is the other one of the two)
    for name in PLAYERS:
        c = camel(name)
        lines += ['const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Kuronia%s = {' % c,
                  '    .tileTag = TAG_NONE,', '    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_%s,' % name.upper(),
                  '    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,', '    .size = 512,', '    .width = 32,', '    .height = 32,',
                  '    .paletteSlot = PALSLOT_NPC_SPECIAL,', '    .shadowSize = SHADOW_SIZE_M,', '    .inanimate = FALSE,',
                  '    .tracks = TRACKS_FOOT,', '    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,',
                  '    .oam = &gObjectEventBaseOam_32x32,', '    .subspriteTables = sOamTables_32x32,',
                  '    .anims = sAnimTable_Standard,', '    .images = sPicTable_Kuronia%s,' % c, '};', '']
    externs = ['extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Kuronia%s;' % camel(n) for n in names]
    open(HEADER.replace('.h', '_tags.h'), 'w').write('\n'.join(['// Written by tools/kuronia/overworld_sprites.py'] + tags + [''] + externs + ['']))
    open(HEADER, 'w').write('\n'.join(lines + table + ['', '']))
    # which of the game's people they stand in for
    p = 'src/data/object_events/object_event_graphics_info_pointers.h'
    s = open(p).read(); done = 0
    import re
    for name, ids in PEOPLE.items():
        for gfx in ids:
            m = re.search(r'(\[OBJ_EVENT_GFX_%s\] =\s*)&gObjectEventGraphicsInfo_\w+,' % gfx, s)
            if m is None:
                print('no such person in the game:', gfx); continue
            s = s[:m.start()] + m.group(1) + '&gObjectEventGraphicsInfo_Kuronia%s,' % camel(name) + s[m.end():]; done += 1
    open(p, 'w').write(s)
    print(len(names), 'sheets;', done, 'of the game\'s people changed')


if __name__ == '__main__':
    main()
