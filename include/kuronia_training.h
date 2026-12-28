#ifndef GUARD_KURONIA_TRAINING_H
#define GUARD_KURONIA_TRAINING_H

// The base training: X/Y and Omega Ruby/Alpha Sapphire's Super Training, the part with the punching bags, drawn as its lower screen
// (previews/menu/entreno_boceto.png). A Pokémon of the party hits the bag that hangs; a broken bag gives what it holds: effort
// points, a reset of them, friendship. The empty bag, always there, now and then gives a bag to keep; the kept ones pile up by kind.
// The meter shows the species' base stats (green) and over them the effort (yellow); the bar at the right, the effort out of 510.
// Art: tools/kuronia/training_screen.py. The bags' pictures are Noom's.

// The last three give effort tokens (Noom, 28 Dec 2026): Gimmighoul roaming, in its chest, and Gholdengo; 1, 3 and 8 of them.
#define KTRAIN_MAX_TOKENS    999

// What a kind of bag is: 0 the empty one; then HP, Attack, Defense, Speed, Sp. Atk, Sp. Def (the game's order), each S, M, L.
enum { KBAG_EMPTY, KBAG_STAT_FIRST, KBAG_STAT_LAST = KBAG_STAT_FIRST + NUM_STATS * 3 - 1, KBAG_RESET, KBAG_SOOTHING, KBAG_TOKEN_S, KBAG_TOKEN_M, KBAG_TOKEN_L, KBAG_COUNT };

void KuroniaTraining_Open(u32 slot, MainCallback exit);
void CB2_KuroniaTraining(void);
void KuroniaTraining_NewGame(void);
bool32 KuroniaTraining_GiveBag(u32 kind);       // one more of that kind; FALSE: there are 99 already

#endif // GUARD_KURONIA_TRAINING_H
