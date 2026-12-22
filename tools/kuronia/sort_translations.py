#!/usr/bin/env python3
"""Sorts the translation tables inside a finished ROM by the English text's address, so that the game finds a
text by halving (Tr, src/kuronia_lang.c). The tables lie between the marks KTRTABLE and KTRTBEND, as written by
tools/kuronia/translations.py. Usage: sort_translations.py <rom.gba>. The build runs it after linking."""
import struct, sys

def main():
    path = sys.argv[1]; rom = bytearray(open(path, 'rb').read()); at = 0; done = []
    while True:
        a = rom.find(b'KTRTABLE', at)
        if a < 0: break
        b = rom.find(b'KTRTBEND', a)
        if b < 0 or (b - a - 8) % 8: sys.exit('sort_translations: a table without its end, or of a broken size, at 0x%X' % a)
        body = rom[a + 8:b]; pairs = sorted(struct.unpack_from('<II', body, i) for i in range(0, len(body), 8))
        froms = [p[0] for p in pairs]
        if len(set(froms)) != len(froms): sys.exit('sort_translations: two translations of one text')
        rom[a + 8:b] = b''.join(struct.pack('<II', *p) for p in pairs); done.append(len(pairs)); at = b + 8
    if not done: sys.exit('sort_translations: no table found in ' + path)
    open(path, 'wb').write(rom)

if __name__ == '__main__':
    main()
