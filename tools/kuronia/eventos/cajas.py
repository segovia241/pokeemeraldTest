"""cajas.py : what the tests and the photos of the PC's boxes share. Builds stored Pokemon in the game's memory (no save holds a box
with something in it), reads where each one is, and presses the keys. Used by probar.py (tests `cajas ...`) and ui_fotos.py (`cajas`)."""
import struct, subprocess
from juego import *
ORD = ["GAEM", "GAME", "GEAM", "GEMA", "GMAE", "GMEA", "AGEM", "AGME", "AEGM", "AEMG", "AMGE", "AMEG", "EGAM", "EGMA", "EAGM", "EAMG", "EMGA", "EMAG", "MGAE", "MGEA", "MAGE", "MAEG", "MEGA", "MEAG"]
KK = dict(K, RT=256, LT=512); NM = {}
def nm(n):
    if not NM: NM.update({p[2]: int(p[0], 16) for p in (l.split() for l in subprocess.check_output(['arm-none-eabi-nm', RAIZ + '/pokeemerald.elf'], text=True).splitlines()) if len(p) == 3})
    return NM[n]
def letras(s, n): b = bytes(0xBB + ord(c) - 65 if c.isupper() else 0xD5 + ord(c) - 97 if c.islower() else 0xA1 + int(c) if c.isdigit() else 0 for c in s)[:n]; return b + b'\xff' * (n - len(b))
def partes(d):
    """the four 12-byte parts of a stored Pokemon, decrypted, by letter"""
    p, o = struct.unpack_from('<II', d, 0); raw = b''.join(struct.pack('<I', v ^ p ^ o) for v in struct.unpack_from('<12I', d, 32))
    return {c: bytearray(raw[12 * i:12 * i + 12]) for i, c in enumerate(ORD[p % 24])}
def cierra(d, S):
    d = bytearray(d); p, o = struct.unpack_from('<II', d, 0); raw = b''.join(bytes(S[c]) for c in ORD[p % 24])
    struct.pack_into('<H', d, 28, sum(struct.unpack('<24H', raw)) & 0xffff); struct.pack_into('<12I', d, 32, *(v ^ p ^ o for v in struct.unpack('<12I', raw))); return bytes(d)
def datos(d):
    """species, item, moves, marks of the 80 bytes of a stored Pokemon; None for an empty place"""
    if not d[19] & 2: return None
    S = partes(d); a, b = struct.unpack_from('<HH', S['G'], 0)
    return dict(especie=a & 0x7ff, objeto=b & 0x3ff, movs=[v & 0x7ff for v in struct.unpack_from('<4H', S['A'], 0)], marcas=d[27] & 15, huevo=bool(S['M'][7] & 0x40))
def mon(especie, pid=24000, exp=8000, objeto=0, movs=(33, 0, 0, 0), mote='MON', huevo=0, marcas=0):
    d = bytearray(80); struct.pack_into('<II', d, 0, pid - pid % 24, 0x12345678); d[8:18] = letras(mote, 10); d[18] = 7; d[19] = 2 | huevo << 2; d[20:27] = letras('NOOM', 7); d[27] = marcas
    G = bytearray(12); struct.pack_into('<HHI', G, 0, especie, objeto, exp); G[9] = 70; struct.pack_into('<H', G, 10, 4)
    A = bytearray(12); struct.pack_into('<4H', A, 0, *movs); A[8:12] = bytes([20] * 4)
    M = bytearray(12); M[1] = 16; struct.pack_into('<H', M, 2, 5); struct.pack_into('<I', M, 4, 0x3fffffff | huevo << 30)
    return cierra(d, dict(G=G, A=A, E=bytearray(12), M=M))
ESPECIES = [25, 1, 4, 7, 151, 662, 740, 130, 94, 149, 143, 282, 133, 196, 197, 248, 6, 9, 3, 150, 384, 382, 383, 380, 381, 257, 260, 254, 448, 445]
MOTES = ['PIKA', 'Bulbasaur', 'Charmander', 'Squirtle', 'Mew', 'Fletchinder', 'Crabominab', 'Gyarados', 'Gengar', 'Dragonite', 'Snorlax', 'Gardevoir', 'Eevee', 'Espeon']
class Cajas:
    """the boxes of the game `G` is running"""
    def __init__(s, G): s.G = G; s.L = []
    @property
    def st(s): return s.G.e.emu_r32(nm('gPokemonStoragePtr'))
    def lee(s, a, n): return bytes(s.G.e.emu_r8(a + i) for i in range(n))
    def pon(s, a, b): [s.G.e.emu_w8(a + i, v) for i, v in enumerate(b)]
    def caja(s, b, p): return datos(s.lee(s.st + 4 + (b * 30 + p) * 80, 80))
    def en_caja(s, b, p, d): s.pon(s.st + 4 + (b * 30 + p) * 80, d)
    def especies(s, b=0): return [(s.caja(b, p) or {}).get('especie') for p in range(30)]
    def equipo(s): return [(datos(s.lee(nm('gParties') + 100 * i, 80)) or {}).get('especie') for i in range(6)]
    def solo_uno(s): s.pon(nm('gParties') + 100, bytes(500)); s.G.e.emu_w8(nm('gPartiesCount'), 1)
    def estado(s): g = s.G.e.emu_r8; return dict(area=g(nm('sCursorArea')), pos=g(nm('sCursorPosition')), lleva=g(nm('sIsMonBeingMoved')), equipo=g(nm('sInPartyMenu')), caja=g(s.st))
    def llena(s):
        """box 1: fourteen of all sizes, one with a Potion, one with Leftovers and marks, one that knows Surf, an egg; box 2 full; the rest empty"""
        for i, q in enumerate(ESPECIES[:14]): s.en_caja(0, i if i < 8 else i + 4, mon(q, 24 * (500 + 37 * i), 1000 * (i + 1), mote=MOTES[i]))
        s.en_caja(0, 1, mon(1, 24 * 77, objeto=28, mote='Bulbasaur')); s.en_caja(0, 2, mon(4, 24 * 78, objeto=472, mote='Charmander', marcas=5))
        s.en_caja(0, 3, mon(7, 24 * 79, movs=(57, 33, 0, 0), mote='Squirtle')); s.en_caja(0, 20, mon(175, 24 * 80, huevo=1, mote='EGG'))
        for i in range(30): s.en_caja(1, i, mon(ESPECIES[i], 24 * (900 + i), 500 * (i + 1), mote='Lleno'))
    def k(s, q, n=40): s.G.run(4, KK[q]); s.G.run(n)
    def f(s, t): s.L.append((t, s.G.foto()))
    def va(s, seq):
        """'R A:60 D*3:20 !name' : keys with the frames to wait after each (40), a key N times, a photo"""
        for q in seq.split():
            if q[0] == '!': s.f(q[1:]); continue
            a, _, n = q.partition(':'); a, _, c = a.partition('*')
            for _ in range(int(c or 1)): s.k(a, int(n or 40))
    def pausa(s):
        s.G.run(60); s.G.run(4, K['START']); s.G.run(90); s.k('SEL', 260)
        if s.G.en_mapa(): raise Fallo('las cajas no se abren desde la pausa')
    def tarea(s, n): return any(s.G.e.emu_r8(nm('gTasks') + 40 * i + 4) and s.G.e.emu_r32(nm('gTasks') + 40 * i) | 1 == nm(n) | 1 for i in range(16))
    def menu_pc(s):
        """from the square under a Pokemon Center's PC (RustboroCity_PokemonCenter_1F 10, 2) to the storage's menu"""
        s.G.run(8, K['U']); s.G.run(20)
        for _ in range(40):
            if s.tarea('Task_PCMainMenu'): return s.G.run(60)
            s.k('A', 30)
        raise Fallo('el PC no abre su menu')
    def pc(s, fila=0):
        """... and in by that row: 0 move, 1 deposit, 2 withdraw, 3 items"""
        s.menu_pc(); [s.k('D', 20) for _ in range(fila)]; s.k('A', 30); s.G.espera(lambda: not s.G.en_mapa(), 300, 'las cajas'); s.G.run(200)
