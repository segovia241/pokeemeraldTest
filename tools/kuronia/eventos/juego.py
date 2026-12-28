"""juego.py : plays the ROM without a window, as fast as the machine allows, and reads the result from the game's memory."""
import ctypes, os, re, struct, subprocess, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(AQUI + '/../../..'); SO = '/tmp/kuronia_emu.so'
K = dict(A=1, B=2, SEL=4, START=8, R=16, L=32, U=64, D=128); VEC = dict(U=(0, -1), D=(0, 1), L=(-1, 0), R=(1, 0))
def simbolos(elf=RAIZ + '/pokeemerald.elf'):
    want = ('gSaveBlock1Ptr', 'gSaveBlock2Ptr', 'sPause', 'gObjectEvents', 'sGlobalScriptContextStatus', 'sLockFieldControls', 'gPaletteFade', 'gMain', 'gPlayerAvatar', 'CB2_Overworld', 'gKuroniaLanguage', 'gParties', 'gPokemonStoragePtr', 'CB2_KuroniaTraining', 'CB2_ReturnToField')
    return {p[2]: int(p[0], 16) for p in (l.split() for l in subprocess.check_output(['arm-none-eabi-nm', elf], text=True).splitlines()) if len(p) == 3 and p[2] in want}
def constantes(*names):
    """values of VAR_/FLAG_ names, asked of the compiler"""
    src = '#include "global.h"\n#include "constants/vars.h"\n#include "constants/flags.h"\n#include "constants/map_groups.h"\n' + ''.join(f'@{n} {n}\n' for n in names)
    o = subprocess.run(['arm-none-eabi-gcc', '-E', '-P', '-DMODERN=1', '-iquote', RAIZ + '/include', '-x', 'c', '-'], input=src.replace('#include "global.h"\n', ''), text=True, capture_output=True).stdout
    return {m[1]: eval(m[2]) for m in re.finditer(r'@(\w+) (.+)', o) if not re.search(r'[A-Za-z_]{3,}', m[2])}
def mapa(nombre):
    """(group, number) of a map"""
    j = __import__('json').load(open(RAIZ + '/data/maps/map_groups.json'))
    for i, g in enumerate(j['group_order']):
        if nombre in j[g]: return i, j[g].index(nombre)
    raise KeyError(nombre)
def partida(base, grupo, num, x, y, chica, vs, fs):
    """base save -> the same game standing on (x, y) with these variables and flags"""
    d = bytearray(base); best = {}
    for s in range(0, 28 * 4096, 4096):
        if d[s + 0xff8:s + 0xffc] != b'\x25\x20\x01\x08': continue
        i, c = struct.unpack_from('<H', d, s + 0xff4)[0], struct.unpack_from('<I', d, s + 0xffc)[0]
        if i not in best or c > best[i][0]: best[i] = (c, s)
    def cs(s, n): t = sum(struct.unpack_from('<%dI' % (n // 4), d, s)) & 0xffffffff; return ((t >> 16) + t) & 0xffff
    size = {k: next(n for n in range(3968, 0, -4) if cs(s, n) == struct.unpack_from('<H', d, s + 0xff6)[0]) for k, (c, s) in best.items() if k in (0, 1, 2)}
    at = lambda o: best[1 + o // 3968][1] + o % 3968
    d[best[0][1] + 8] = chica; d[best[0][1] + 9] |= 1; struct.pack_into('<bbbxhh', d, at(0xc), grupo, num, -1, x, y)
    for i, v in vs.items(): struct.pack_into('<H', d, at(5020 + 2 * (i & 0xfff)), v)
    for i, v in fs.items(): q = at(4720 + i // 8); d[q] = d[q] & ~(1 << i % 8) | v << i % 8
    for k in (0, 1, 2): c, s = best[k]; struct.pack_into('<H', d, s + 0xff6, cs(s, size[k]))
    return bytes(d)
class Fallo(Exception): pass
class Juego:
    def __init__(s, rom=RAIZ + '/pokeemerald.gba'):
        if not os.path.exists(SO) or os.path.getmtime(SO) < os.path.getmtime(AQUI + '/emu.c'): subprocess.check_call(['gcc', '-O2', '-shared', '-fPIC', AQUI + '/emu.c', '-o', SO, '-lmgba'])
        s.e = ctypes.CDLL(SO); s.S = simbolos(); s.t = 0
        if s.e.emu_open(rom.encode()): raise Fallo('no abre ' + rom)
        for f in ('emu_r8', 'emu_r16', 'emu_r32'): getattr(s.e, f).restype = ctypes.c_uint
    def run(s, n=1, k=0): s.e.emu_run(k, n); s.t += n
    def carga(s, sav):
        s.e.emu_save(sav, len(sav))
        for _ in range(240):                                   # the reset keeps the old game's memory until the new one clears it:
            if not s.en_mapa(): break                          # a test that follows one ended on the map must not take that map for its own
            s.run()
        for i in range(160):                                   # through the title and the menu to the map
            if s.en_mapa(): break
            s.run(3, K['START'] if i % 4 == 0 else K['A'] if i % 2 else 0); s.run(12)
        else: raise Fallo('no llega al mapa')
        s.espera(lambda: s.libre(), 600, 'el control del jugador')
    def en_mapa(s): return s.e.emu_r32(s.S['gMain'] + 4) & ~1 == s.S['CB2_Overworld'] & ~1
    def libre(s): return s.en_mapa() and not s.e.emu_r8(s.S['sLockFieldControls']) and s.e.emu_r8(s.S['sGlobalScriptContextStatus']) == 2 and not s.e.emu_r8(s.S['gPaletteFade'] + 7) & 0x80
    def espera(s, f, n, que):
        for _ in range(n):
            if f(): return
            s.run()
        raise Fallo('no llega: ' + que)
    def donde(s): b = s.e.emu_r32(s.S['gSaveBlock1Ptr']); h = lambda o: ctypes.c_int16(s.e.emu_r16(b + o)).value; return (s.e.emu_r8(b + 4), s.e.emu_r8(b + 5)), (h(0), h(2))
    def var(s, i): return s.e.emu_r16(s.e.emu_r32(s.S['gSaveBlock1Ptr']) + 5020 + 2 * (i & 0xfff))
    def objeto(s, i):
        """cell and facing (1 down, 2 up, 3 left, 4 right) of the object with this local id, None when it is not there"""
        for k in range(16):
            a = s.S['gObjectEvents'] + 0x24 * k
            if s.e.emu_r8(a) & 1 and s.e.emu_r8(a + 8) == i: return (s.e.emu_r16(a + 16) - 7, s.e.emu_r16(a + 18) - 7), s.e.emu_r8(a + 24) & 15
    def idioma(s, i):
        """1 English, 2 Spanish"""
        s.e.emu_w8(s.S['gKuroniaLanguage'], i)
    def mochila(s, **que):
        """fills the bag's pockets: objetos, clave, balls, mt, bayas = [(item, how many)]"""
        b = s.e.emu_r32(s.S['gSaveBlock1Ptr']) + 1376; k = s.e.emu_r32(s.e.emu_r32(s.S['gSaveBlock2Ptr']) + 172) & 0xffff
        for n, o in (('objetos', 0), ('clave', 30), ('balls', 60), ('mt', 76), ('bayas', 140)):
            for i, (q, c) in enumerate(que.get(n, ())):
                for j, v in enumerate((q, c ^ k)): s.e.emu_w8(b + 4 * (o + i) + 2 * j, v & 255); s.e.emu_w8(b + 4 * (o + i) + 2 * j + 1, v >> 8)
    def paso(s, d):
        """one step; False if something is in the way. Stops at once when a script or a warp takes over"""
        m, p = s.donde(); q = (p[0] + VEC[d][0], p[1] + VEC[d][1])
        for _ in range(40):
            s.run(1, K[d])
            if s.donde() != (m, p) or not s.libre(): break
        s.run(18); return s.donde() == (m, q) or s.donde()[0] != m or not s.libre()
    def habla(s, tope=6000, cada=None):
        """B until the scene is over (A would start it again); `cada` sees every frame"""
        n = 0
        for i in range(tope):
            s.run(1, K['B'] if i % 10 < 2 else 0); cada and cada()
            n = n + 1 if s.libre() else 0
            if n > 20: return
        raise Fallo('la escena no termina')
    def foto(s, f=None):
        n = s.e.emu_bpp(); a = np.zeros(240 * 160 * n, np.uint8); s.e.emu_pixels(a.ctypes.data_as(ctypes.c_void_p)); a = a.reshape(160, 240, n)
        if n == 2: v = a.view(np.uint16)[..., 0]; a = np.stack([(v >> k & 31) * 255 // 31 for k in ((0, 5, 10))], -1).astype(np.uint8)
        im = Image.fromarray(a[..., :3].copy()); f and im.resize((720, 480), 0).save(f); return im
