#ifndef GUARD_KURONIA_CHALLENGE_H
#define GUARD_KURONIA_CHALLENGE_H

#include "main.h"

// Kuronia's challenge modes (docs/desafios.md): Normal, Nuzlocke and Randomlocke, chosen once when a game begins.
//
// Nuzlocke: only the first wild Pokemon met in each zone may be caught; one that faints goes to the box of the fallen for
// good and its held item back to the bag; a caught one must be given a name. Randomlocke: the same, and wild Pokemon, starters
// and trainers' teams are other species, drawn from a seed kept with the game. Lives are a rule fixed at the start: when the
// last one goes the game becomes a Normal one. What is saved: gSaveBlock2Ptr->pokedex.kuronia* and gSaveBlock3Ptr->kuroniaZones.

enum KuroniaChallengeMode { KCHALLENGE_NORMAL, KCHALLENGE_NUZLOCKE, KCHALLENGE_RANDOMLOCKE, KCHALLENGE_MODES };
enum KuroniaZoneState { KZONE_UNSEEN, KZONE_PENDING, KZONE_CAUGHT, KZONE_BEATEN, KZONE_FLED };

// What takes a life away. Provisional (the integrator's choice, 28 Dec 2026; Noom has not decided): change this one line.
//   KLIFE_PER_WIPE:  one life each time the whole team falls. The team that fell stays (a life is what saves it).
//   KLIFE_PER_FAINT: one life for each Pokemon that falls.
#define KLIFE_PER_WIPE  0
#define KLIFE_PER_FAINT 1
#define KCHALLENGE_LIFE_LOST KLIFE_PER_WIPE
#define KCHALLENGE_MAX_LIVES 9

// The box of the fallen: the PC's last one. Nothing is put there or taken out by hand.
#define KCHALLENGE_FALLEN_BOX (TOTAL_BOXES_COUNT - 1)

u32 KChallenge_Mode(void);
bool32 KChallenge_On(void);                 // Nuzlocke or Randomlocke
bool32 KChallenge_Random(void);
bool32 KChallenge_IsFallenBox(u32 boxId);   // TRUE only while a challenge is on
u32 KChallenge_ZoneState(u32 mapSec);
u32 KChallenge_ZoneSpecies(u32 mapSec);
u32 KChallenge_Lives(void);
bool32 KChallenge_HasLives(void);           // the rule was chosen

void KChallenge_NewGame(void);              // new_game.c: lives, seed, and the Set style if the rule says so
void KChallenge_OnMapLoad(void);            // a map with wild Pokemon: its zone is pending from now on
void KChallenge_BattleBegin(void);          // battle_main.c, CB2_InitBattle
void KChallenge_BattleEnd(void);            // battle_main.c, ReturnFromBattleToOverworld: the zone, the fallen, the lives
bool32 KChallenge_CanThrowBall(void);       // item_use.c
bool32 KChallenge_MustNickname(void);
bool32 KChallenge_NoRevive(void);
bool32 KChallenge_NoBagNow(void);           // battle_util.c, IsAllowedToUseBag
void KChallenge_GiftMon(u32 species);       // script_pokemon_util.c: a Pokemon somebody gives
bool32 KChallenge_TryNotice(void);          // field_control_avatar.c: the message of the last life, once the map is back

struct KuroniaChallengeTest { u16 species; u16 item; u8 level; u8 faint; };
extern struct KuroniaChallengeTest gKChallengeTest;

// Randomlocke: what a species becomes. `salt` tells apart the places that must not agree with each other.
u32 KChallenge_WildSpecies(u32 species);
u32 KChallenge_StarterSpecies(u32 species, u32 slot);
struct Trainer;
struct Pokemon;
void KChallenge_TrainerMon(struct Pokemon *mon, const struct Trainer *trainer, u32 slot);      // battle_setup.c: a trainer's Pokemon, just made

// Screens (kuronia_challenge_ui.c). Each is opened from a black screen and leaves one.
void KChallenge_OpenChoice(MainCallback callback);      // a new game: the mode, then its rules. B on the mode leaves with nothing chosen
bool32 KChallenge_ChoiceMade(void);
void KChallenge_OpenZones(MainCallback callback);       // the visited zones; A on it, the box of the fallen
void CB2_KChallengeZones(void);
extern const u8 gKChallengeText_KeyL[], gKChallengeText_Zones[];      // the pause menu announces it
void CB2_KChallengeFallen(void);

#endif // GUARD_KURONIA_CHALLENGE_H
