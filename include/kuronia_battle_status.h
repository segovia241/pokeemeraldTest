#ifndef GUARD_KURONIA_BATTLE_STATUS_H
#define GUARD_KURONIA_BATTLE_STATUS_H

// Tessera's battle status menu: what is known of each Pokémon on the field, over the battle scene.
// Opened from the cards that the R Button puts up at the commands (src/kuronia_battle_targets.c).

extern bool8 gKuroniaStatusOpen;        // the menu is on screen
extern u8 gKuroniaStatusIconSprite;     // its Pokémon icon's sprite, or MAX_SPRITES

void KuroniaStatus_BattleStart(void);                       // once, when a battle begins
void KuroniaStatus_NoteAbilityShown(enum BattlerId battler); // the battle has shown this battler's ability
bool32 KuroniaStatus_Open(enum BattlerId battler);          // FALSE if it could not be opened
const u8 *KuroniaStatus_Mark(u32 status, u16 *color, u32 *letter);   // a status' mark, for the HP boxes; NULL without one
enum BattlerId KuroniaStatus_Battler(void);                 // whose data it shows
bool32 KuroniaStatus_HandleInput(void);                     // each frame while open; TRUE once it has closed

#endif // GUARD_KURONIA_BATTLE_STATUS_H
