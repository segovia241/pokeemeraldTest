"""textos.py : lays out the Spanish of the first towns in lines that fit the dialogue box, and checks nothing is missing.
  textos.py            writes the block between the marks of translations/es.txt from tools/kuronia/textos_pueblos_es.txt
  textos.py revisar    lists the texts of the remade maps that have no Spanish, and the lines that are too wide
In textos_pueblos_es.txt: PREFIX NAME|page|page. ^ breaks a line, = is no prefix, =PREFIX NAME repeats another text."""
import os, re, sys
R = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + '/../..') + '/'
PRE = dict(LT='LittlerootTown_Text_', R1='Route101_Text_', R2='Route102_Text_', R3='Route103_Text_', OT='OldaleTown_Text_', OT_='OldaleTown_', P1='PlayersHouse_1F_Text_', P2='PlayersHouse_2F_Text_', H1='RivalsHouse_1F_Text_', H2='RivalsHouse_2F_Text_', LB='LittlerootTown_ProfessorBirchsLab_Text_'); PRE['='] = ''
MAPS = ['LittlerootTown', 'LittlerootTown_BrendansHouse_1F', 'LittlerootTown_BrendansHouse_2F', 'LittlerootTown_MaysHouse_1F', 'LittlerootTown_MaysHouse_2F', 'LittlerootTown_ProfessorBirchsLab', 'InsideOfTruck', 'Route101', 'OldaleTown', 'OldaleTown_House1', 'OldaleTown_House2', 'OldaleTown_PokemonCenter_1F', 'OldaleTown_Mart', 'Route102', 'Route103']
A, Z = '# === textos.py: primeros pueblos ===', '# === fin de textos.py ==='
CM = {m[1]: int(m[2], 16) for m in re.finditer(r"^'(.|\\')'\s*= ([0-9A-F]{2})\s*(?:@.*)?$", open(R + 'charmap.txt', encoding='utf-8').read(), re.M)}
s = open(R + 'src/fonts.c').read(); i = s.index('gFontNormalLatinGlyphWidths[] ='); W = [int(n) for n in re.findall(r'\d+', re.sub(r'//.*', '', s[s.index('{', i):s.index('};', i)]))]
VAR = dict(PLAYER=42, RIVAL=36, STR_VAR_1=48, STR_VAR_2=54, STR_VAR_3=54, REGION=36, UP_ARROW=8, DOWN_ARROW=8, LEFT_ARROW=8, RIGHT_ARROW=8, KUN=0)
def ancho(t):
    n = 0
    for m in re.finditer(r'\{(\w+)\}|(.)', t): n += VAR.get(m[1], 0) if m[1] else W[CM[m[2]]]
    return n
MAX = 208
def pagina(p):
    out = []
    for q in p.split('^'):
        l = ''
        for w in q.split(' '):
            if l and ancho(l + ' ' + w) > MAX: out.append(l); l = w
            else: l = l + ' ' + w if l else w
        out.append(l)
    return out
def lee():
    d = {}
    for l in open(R + 'tools/kuronia/textos_pueblos_es.txt', encoding='utf-8'):
        if not l.strip(): continue
        k, *ps = l.rstrip('\n').split('|'); a, b = k.split(' ', 1); d[PRE[a] + b] = d[PRE[ps[0][1:].split(' ')[0]] + ps[0].split(' ')[1]] if ps[0].startswith('=') else ps
    return d
if __name__ == '__main__':
    d = lee(); f = R + 'translations/es.txt'; t = open(f, encoding='utf-8').read()
    if sys.argv[1:] != ['revisar']:
        if A in t: t = t[:t.index(A)] + t[t.index(Z) + len(Z) + 1:]
        for k in d: t = re.sub(r'^\[%s\]\n(?:(?!\[|#).*\n)*' % k, '', t, flags=re.M)
        o = [A]
        for k, ps in d.items():
            o.append(f'[{k}]')
            for i, p in enumerate(ps):
                ls = pagina(p)
                for j, l in enumerate(ls): o.append(l + ('' if i == len(ps) - 1 and j == len(ls) - 1 else '\\p' if j == len(ls) - 1 else '\\n' if j == 0 else '\\l'))
        open(f, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n\n' + '\n'.join(o + [Z]) + '\n'); t = open(f, encoding='utf-8').read()
    es = set(re.findall(r'^\[(\w+)\]', t, re.M)); malo = 0
    for m in MAPS:
        q = open(f'{R}data/maps/{m}/scripts.inc', encoding='utf-8').read(); v = set(re.findall(r'^(\w+_Text_\w+):+\n\s*\.string', q, re.M)) | set(re.findall(r'(?:msgbox|message) (g?\w*Text_\w+)', q))
        for x in sorted(v - es): malo += 1; print('sin español:', m, x)
    anchas = [(k, l, ancho(l)) for k, ps in d.items() for p in ps for l in pagina(p) if ancho(l) > MAX]; print('entradas', len(d), '| sin español', malo, '| lineas anchas', anchas); sys.exit(bool(malo or anchas))
