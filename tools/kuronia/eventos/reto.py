"""reto.py : what the tests and the photos of the challenge modes share: writing the mode, its rules and the zones into the game's memory.
Offsets: gSaveBlock2Ptr->pokedex is at 0x18 (kuroniaSeed 0x44, rules 0x48, lives 0x49, lives at start 0x4A); gSaveBlock3Ptr->kuroniaZones at 2 (after the DexNav's chain),
two bytes a zone (species in 13 bits, state in 3); the PC's boxes at 4 of gPokemonStoragePtr, 80 bytes a Pokemon."""
import re, subprocess
from juego import RAIZ
NORMAL, NUZLOCKE, RANDOMLOCKE = 0, 1, 2; SIN_VER, PENDIENTE, CAPTURADO, DERROTADO, HUYO = range(5); CAIDOS = 13
NM = {}
def simbolo(n):
    if not NM: NM.update({p[2]: int(p[0], 16) for p in (l.split() for l in subprocess.check_output(['arm-none-eabi-nm', RAIZ + '/pokeemerald.elf'], text=True).splitlines()) if len(p) == 3})
    return NM[n]
def enum(archivo, prefijo):
    """the names of an enum of the game's headers, in order (none of them has a value of its own)"""
    o = {}
    for l in open(f'{RAIZ}/include/constants/{archivo}'):
        m = re.match(r'\s+(%s\w+),?\s*(//.*)?$' % prefijo, l)
        if m: o[m[1]] = len(o)
    return o
OFF = 2
ZONA = enum('region_map_sections.h', 'MAPSEC_')
class Reto:
    def __init__(s, G): s.G = G; s.e = G.e; s.par = simbolo('gParties'); s.prueba = simbolo('gKChallengeTest')
    # the save's blocks move every time a battle begins: where they are is asked each time
    b2 = property(lambda s: s.e.emu_r32(simbolo('gSaveBlock2Ptr'))); b3 = property(lambda s: s.e.emu_r32(simbolo('gSaveBlock3Ptr'))); pc = property(lambda s: s.e.emu_r32(simbolo('gPokemonStoragePtr')))
    def pon(s, modo, vidas=0, dupes=0, shiny=0, regalos=0, fijo=0, sin_objetos=0, semilla=0x1234):
        s.e.emu_w8(s.b2 + 0x48, modo | dupes << 2 | shiny << 3 | regalos << 4 | fijo << 5 | sin_objetos << 6); s.e.emu_w8(s.b2 + 0x49, vidas); s.e.emu_w8(s.b2 + 0x4A, vidas)
        for i in range(4): s.e.emu_w8(s.b2 + 0x44 + i, semilla >> 8 * i & 255)
    def modo(s): return s.e.emu_r8(s.b2 + 0x48) & 3
    def vidas(s): return s.e.emu_r8(s.b2 + 0x49)
    def zona(s, n, estado=None, especie=0):
        """(state, species) of a zone; with a state, writes it"""
        a = s.b3 + OFF + 2 * ZONA[n]
        if estado is not None: v = especie | estado << 13; s.e.emu_w8(a, v & 255); s.e.emu_w8(a + 1, v >> 8)
        v = s.e.emu_r16(a); return v >> 13, v & 0x1fff
    def caidos(s): return [i for i in range(30) if any(s.e.emu_r8(s.pc + 4 + 80 * (30 * CAIDOS + i) + k) for k in range(8))]
    def entierra(s, cuales):
        """copies of these of the team into the box of the fallen, for the photos"""
        for j, i in enumerate(cuales):
            for k in range(80): s.e.emu_w8(s.pc + 4 + 80 * (30 * CAIDOS + j) + k, s.e.emu_r8(s.par + 100 * i + k))
    def salvaje(s, especie, nivel, objeto=0, debilita=0):
        """a wild battle with this one as soon as the player is free (the game's hook for the tests)"""
        for i, v in enumerate((especie & 255, especie >> 8, objeto & 255, objeto >> 8, nivel, debilita)): s.e.emu_w8(s.prueba + i, v)
    def nivel(s, i): return s.e.emu_r8(s.par + 100 * i + 84)
    def ps(s, i, v=None):
        if v is not None: s.e.emu_w8(s.par + 100 * i + 86, v & 255); s.e.emu_w8(s.par + 100 * i + 87, v >> 8)
        return s.e.emu_r16(s.par + 100 * i + 86)
    def solo(s, i):
        """the team is this one alone"""
        d = [s.e.emu_r8(s.par + 100 * i + k) for k in range(100)]
        for k in range(600): s.e.emu_w8(s.par + k, d[k] if k < 100 else 0)
        s.e.emu_w8(simbolo('gPartiesCount'), 1)
