#ifndef GUARD_KURONIA_BATTLE_TARGETS_H
#define GUARD_KURONIA_BATTLE_TARGETS_H

// Tessera's target menu for double battles: while a move's target is chosen the scene is darkened and each Pokémon
// on the field has a card (the move plates' own plate), the foes above, laid out as they stand. The chosen ones are
// lit and those that cannot be chosen are faint. The HP boxes are hidden meanwhile.

enum { K_EFFECT_UNSAID, K_EFFECT_NONE, K_EFFECT_NOT_VERY, K_EFFECT_NORMAL, K_EFFECT_SUPER };      // what KuroniaMoveEffectOn() gives

extern bool8 gKuroniaTargetsOpen;       // the cards are on screen

// `valid`: the battlers (one bit each) that can be chosen; those shown as targets are lit whatever it says.
bool32 KuroniaTargets_Open(enum BattlerId battler, u32 valid);
bool32 KuroniaTargets_OpenInfo(enum BattlerId first);           // the same cards, to choose whose battle data to see
enum BattlerId KuroniaTargets_Cursor(void);                     // the one chosen there
void KuroniaTargets_Update(void);                               // each frame while open: which cards are lit
void KuroniaTargets_Close(void);
enum BattlerId KuroniaTargets_Step(enum BattlerId from, u32 keys);     // the card the D-pad leads to, or `from`

#endif // GUARD_KURONIA_BATTLE_TARGETS_H
