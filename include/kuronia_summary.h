#ifndef GUARD_KURONIA_SUMMARY_H
#define GUARD_KURONIA_SUMMARY_H

#include "main.h"

// The summary screen (src/kuronia_summary.c), with what Tessera Kuronia's shows, in the party menu's look: a head
// with a leaning tab per page, the Pokemon at the right in a region of its type's color under the party menu's
// plate (name, gender, level, state, types, HP), and at the left one page of cards:
//   INFO   number and species, original trainer and ID, nature, where it was met; the ability and what it does; the
//          held item with its picture
//   STATS  a chart of the six stats, or of the IVs, or of the EVs (START changes which), their numbers beside it
//          (the nature's raised and lowered ones colored), the Tera type; the experience
//   MOVES  the four moves as plates of their types' colors; the chosen one's category, power, accuracy and text.
//          A enters them to change their order. With a move to learn it is a fifth plate, and A picks which to forget.
// Types are chips with the icon and three letters, in the game's language (tools/kuronia/type_chips.py); the first
// type's icon is printed on the ground behind the Pokemon.
// Left and right (or L and R) change page, up and down change Pokemon, B leaves.
//
// It takes the place of the game's own (src/pokemon_summary_screen.c), whose two ways in call KSummary_Open. Not
// carried over from it: the contest moves' page, relearning moves and renaming from the summary, the marks' editor.
// Pictures: tools/kuronia/summary_screen.py.

void KSummary_Open(u8 mode, void *mons, u8 monIndex, u8 maxMonIndex, MainCallback callback, u16 newMove);

const u32 *KuroniaTypeChip_Tiles(u32 type);       // a type's chip: eight tiles, 32x16, for a sprite of another screen
const u16 *KuroniaTypeChip_Palette(void);
const u8 *KuroniaNatureName(u32 nature);          // in the game's language

#endif // GUARD_KURONIA_SUMMARY_H
