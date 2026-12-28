#!/usr/bin/env python3
"""The target cards of a double battle (src/kuronia_battle_targets.c): the gender signs of Tessera's cards as pictures of
palette numbers, 8x10: 0 nothing, 1 the sign's color, 2 its dark edge. Run from the project's root; writes
src/data/kuronia_battle_targets.h. The cards themselves are the move plates (tools/kuronia/battle_ui.py, exact_plates)."""
import numpy as np
from PIL import Image
D = 'tools/title_mock/target_menu/'; L = ['// Made by tools/kuronia/battle_targets.py: the gender signs of the target cards (male, female).', 'static const u8 sTargetGender[2][10 * 8] =', '{']
for n in ('gender_male', 'gender_female'):
    a = np.array(Image.open(D + n + '.png').convert('RGBA')).astype(int); assert a.shape[:2] == (10, 8)
    v = np.where(a[..., 3] == 0, 0, np.where(a[..., :3].max(2) < 40, 2, 1)); L.append('    {' + ', '.join(map(str, v.flatten())) + '},')
open('src/data/kuronia_battle_targets.h', 'w').write('\n'.join(L + ['};', '']))
