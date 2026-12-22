#!/usr/bin/env python3
"""Writes data/translations/tables.inc from translations/<code>.txt (see docs/traduccion.md).

A translation file is a list of entries:

    # a comment
    [gText_ConfirmSave]
    ¿Quieres guardar la partida?

The name in brackets is the English text's label (a global C string, or a label of the scripts' text). What
follows, up to the next entry, is its translation, written as the game's own texts are: \\n for a new line, \\l to
scroll a line, \\p for a new page, {PLAYER} and the like for what the game fills in. Lines are joined as they are,
so a long text can be laid out one screen line per file line. The closing $ is added here.

Run from the project's root; the build runs it when a translation file changes.
"""
import glob, os, re, sys

LANGUAGES = ['es']          # in the order of enum KuroniaLanguage, after KLANG_ENGLISH
OUT = 'data/translations/tables.inc'

def read(path):
    entries = []; name = None; lines = []
    def close():
        if name is not None:
            text = ''.join(lines)
            if not text: sys.exit('%s: [%s] has no text' % (path, name))
            if '"' in text: sys.exit('%s: [%s] has a double quote; write “ and ” instead' % (path, name))
            entries.append((name, text))
    for n, raw in enumerate(open(path, encoding='utf-8'), 1):
        line = raw.rstrip('\n')
        if line.startswith('#') or not line.strip(): continue
        m = re.fullmatch(r'\[(\w+)\]', line.strip())
        if m:
            close(); name = m.group(1); lines = []
        elif name is None:
            sys.exit('%s:%d: text before the first [label]' % (path, n))
        else:
            lines.append(line)
    close()
    names = [e[0] for e in entries]
    for x in set(names):
        if names.count(x) > 1: sys.exit('%s: [%s] appears more than once' % (path, x))
    return entries

def main():
    out = ['@ Written by tools/kuronia/translations.py from translations/*.txt. Do not edit: edit those and build.',
           '@ Each table pairs an English text with its translation; tools/kuronia/sort_translations.py sorts the',
           '@ tables by address in the finished ROM, between the marks below.', '']
    tables = []
    for code in LANGUAGES:
        entries = read('translations/%s.txt' % code)
        out += ['\t.align 2', '\t.ascii "KTRTABLE"', 'KTr_%s_Start:' % code]
        out += ['\t.4byte %s, KTr_%s_%d' % (name, code, i) for i, (name, text) in enumerate(entries)]
        out += ['KTr_%s_End:' % code, '\t.ascii "KTRTBEND"', '']
        tables.append((code, entries))
    out += ['\t.align 2', 'gKuroniaTranslationTables::'] + ['\t.4byte KTr_%s_Start, KTr_%s_End' % (c, c) for c in LANGUAGES] + ['']
    for code, entries in tables:
        for i, (name, text) in enumerate(entries):
            out += ['KTr_%s_%d: @ %s' % (code, i, name), '\t.string "%s$"' % text]
        out.append('')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    new = '\n'.join(out) + '\n'
    if not os.path.exists(OUT) or open(OUT, encoding='utf-8').read() != new:
        open(OUT, 'w', encoding='utf-8').write(new)
    print('translations: ' + ', '.join('%s %d' % (c, len(e)) for c, e in tables))

if __name__ == '__main__':
    main()
