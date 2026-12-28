#!/usr/bin/env python3
"""Moves, abilities and items in Spanish: names and descriptions, with the games' own words.

  dex_es.py tablas DIR   reads PokeAPI's tables (data/v2/csv: move_, ability_ and item_ names and flavor_text; pokemon_species_names and
                         pokemon_species_flavor_text) from DIR and writes translations/dex_es.tsv: label, name, description. What was corrected
                         by hand there (a 4th column, "fijo") stays. A species' row is NATIONAL_DEX_<name>: its kind ("Pokémon Pez Lodo") and its
                         Pokédex text, the newest one of X and Y or later that is short enough for the page.
  dex_es.py              translations/dex_es.tsv -> src/data/kuronia_dex_es.h (src/kuronia_dex.c)

A description has no line breaks: whoever shows it breaks it to its own width (KuroniaFitText)."""
import collections, csv, os, re, sys, unicodedata
TSV, OUT = 'translations/dex_es.tsv', 'src/data/kuronia_dex_es.h'; MAX = dict(MOVE=110, ABILITY=78, ITEM=92, NATIONAL_DEX=165)
norm = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def labels():
    """label -> the English name the game has"""
    r = collections.OrderedDict()
    for f, k in (('src/data/moves_info.h', 'MOVE'), ('src/data/abilities.h', 'ABILITY'), ('src/data/items.h', 'ITEM')):
        s = open(f).read()
        for m in re.finditer(r'^    \[(%s_\w+)\] =\n    \{(.*?)^    \}' % k, s, re.M | re.S):
            n = re.search(r'\.name = (?:\w+\()?_?\(?"([^"]+)"', m[2]); n and r.setdefault(m[1], n[1])
    return r
def clean(t):
    t = t.replace('\u00ad\n', '').replace('\u00ad', '').replace('-\n', '-').replace('’', "'"); t = re.sub(r'\s+', ' ', t).strip()
    for a in (' ºC', 'ºC', ' °C', '°C'): t = t.replace(a, ' grados')       # degrees, written out: the game has no sign for them
    for a, b in (('«', '“'), ('»', '”'), ('"', '”'), ("'", '’'), ('–', '-'), ('—', '-'), ('\xa0', ' '), ('º', '.o'), ('ª', '.a'), ('...', '…'), ('ᵉ', 'e'), ('ʳ', 'r'), ('[', '('), (']', ')'), ('#', 'n.o '), ('−', '-'), (' °C', ' grados'), ('°C', ' grados'), ('°', ' grados')): t = t.replace(a, b)
    return t
def tables(d):
    keep = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(TSV)} if os.path.exists(TSV) else {}; keep = {k: v for k, v in keep.items() if len(v) > 3}
    L = labels(); rows = []; missing = []
    for k, f in (('MOVE', 'move'), ('ABILITY', 'ability'), ('ITEM', 'item')):
        en, es, fl = {}, {}, collections.defaultdict(list)
        for i, l, n in csv.reader(open(f'{d}/{f}_names.csv')):
            if l == '9': en.setdefault(norm(n), []).append(i)
            if l == '7': es[i] = n
        for i, v, l, t in csv.reader(open(f'{d}/{f}_flavor_text.csv')):
            if l == '7' and int(v) >= 5: fl[i].append((int(v), clean(t)))
        for a, n in L.items():
            if not a.startswith(k + '_'): continue
            if a in keep: rows.append(keep[a]); continue
            m = re.fullmatch(r'(TM|HM)(\d+)', n); ids = en.get(norm(n)) or en.get(norm(a[len(k) + 1:])) or []; ids = [i for i in ids if i in es]
            if not ids: missing.append(f'{a}: {n}'); continue
            i = max(ids, key=lambda i: len(fl[i])); ts = sorted(fl[i]); t = ts[-1][1] if ts else ''
            if len(t) > MAX[k]: t = min((x for _, x in ts if len(x) > 14), key=len, default=t)
            if t == 'N/A' or m: t = ''       # a machine's is its move's (GetItemDescription)
            rows.append([a, clean(es[i]) if not m else ('MT' if m[1] == 'TM' else 'MO') + m[2], t])
    # species, by National Pokédex number: PokeAPI's species ids are those numbers
    nat = re.findall(r'^    (NATIONAL_DEX_\w+),', open('include/constants/pokedex.h').read(), re.M); genus, fl = {}, collections.defaultdict(list)
    for i, l, n, g in csv.reader(open(f'{d}/pokemon_species_names.csv')):
        if l == '7' and g: genus[int(i)] = clean(g)
    for i, v, l, t in csv.reader(open(f'{d}/pokemon_species_flavor_text.csv')):
        if l == '7' and v.isdigit() and int(v) >= 23: fl[int(i)].append((int(v), clean(t)))
    for num, a in enumerate(nat):
        if num == 0: continue
        if a in keep: rows.append(keep[a]); continue
        ts = sorted(fl.get(num, [])); fit = [x for _, x in ts if len(x) <= MAX['NATIONAL_DEX']]; t = fit[-1] if fit else min((x for _, x in ts), key=len, default='')
        if num in genus or t: rows.append([a, genus.get(num, ''), t])
        else: missing.append(f'{a}: no Spanish')
    open(TSV, 'w').write('\n'.join('\t'.join(r) for r in rows) + '\n'); print(len(rows), 'with a translation;', len(missing), 'without'); open('/tmp/dex_missing.txt', 'w').write('\n'.join(missing))
def header():
    ok = set(re.findall(r"^'(.)'", open('charmap.txt').read(), re.M)) | {' '}; R = [l.rstrip('\n').split('\t') for l in open(TSV) if l.strip()]; o = '// Written by tools/kuronia/dex_es.py from translations/dex_es.tsv; do not edit by hand.\n'
    bad = collections.Counter(c for r in R for c in r[1] + r[2] if c not in ok)
    if bad: sys.exit(f'characters the game does not have: {bad}')
    for k, n, c in (('MOVE', 'Move', 'MOVES_COUNT_ALL'), ('ABILITY', 'Ability', 'ABILITIES_COUNT'), ('ITEM', 'Item', 'ITEMS_COUNT')):
        for j, w in ((1, 'Names'), (2, 'Texts')):
            o += f'\nstatic const u8 *const s{n}{w}[{c}] =\n{{\n' + ''.join(f'    [{r[0]}] = COMPOUND_STRING("{r[j]}"),\n' for r in R if r[0].startswith(k + '_') and r[j]) + '};\n'
    for j, w in ((1, 'Kinds'), (2, 'Texts')):       # by National Pokédex number; the last of the enum sizes them, whatever generations are on
        o += f'\nstatic const u8 *const sSpecies{w}[NATIONAL_DEX_LAST_ES + 1] =\n{{\n' + ''.join(f'    [{r[0]}] = COMPOUND_STRING("{r[j]}"),\n' for r in R if r[0].startswith('NATIONAL_DEX_') and r[j]) + '};\n'
    last = [r[0] for r in R if r[0].startswith('NATIONAL_DEX_')][-1]; o = o.replace('// Written', f'#define NATIONAL_DEX_LAST_ES {last}\n// Written', 1)
    open(OUT, 'w').write(o)
if __name__ == '__main__':
    if sys.argv[1:2] == ['tablas']: tables(sys.argv[2])
    header()
