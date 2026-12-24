#!/usr/bin/env python3
"""es_add.py TITLE < entries : adds translations to translations/es.txt, one a line as label|text (@ at the end stands for {PAUSE_UNTIL_PRESS}).
A label that is already there gets the new text instead."""
import re, sys
P = 'translations/es.txt'; s = open(P).read().rstrip('\n') + '\n'; new = ''
for l in sys.stdin.read().strip('\n').split('\n'):
    a, b = l.split('|', 1)
    if b.endswith('@'): b = b[:-1] + '{PAUSE_UNTIL_PRESS}'
    b = b.replace('\\n', '\\n\n').replace('\\p', '\\p\n').replace('\\l', '\\l\n').rstrip('\n'); e = f'[{a}]\n{b}\n'
    if f'\n[{a}]\n' in s: s = re.sub(r'\n\[' + a + r'\]\n(?:(?!\[|#|\n).*\n)*', lambda m: '\n' + e, s)
    else: new += e
open(P, 'w').write(s + (f'\n# --- {sys.argv[1]}\n' + new if new else ''))
