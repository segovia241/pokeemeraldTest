#ifndef GUARD_KURONIA_BATTLE_MEGA_H
#define GUARD_KURONIA_BATTLE_MEGA_H

// The Mega Evolution toggle of the move menu, as Tessera's: its bar centered above the move plates, with the words
// and the item icon of the Mega Stone the Pokémon holds. START turns it on and off (the game's own button for it);
// while it is on the bar is tinted and rings leave it and fade.

void KuroniaMega_BattleStart(void);
void KuroniaMega_Invalidate(void);          // the move menu was drawn again: so must the bar be
// What the move menu of the Pokémon choosing shows: whether it can Mega Evolve now, whether that is on, its stone.
void KuroniaMega_Set(bool32 shown, bool32 on, enum Item stone);
void KuroniaMega_Frame(void);               // each frame of the battle: the icon's sprite and the rings

#endif // GUARD_KURONIA_BATTLE_MEGA_H
