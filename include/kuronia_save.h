#ifndef GUARD_KURONIA_SAVE_H
#define GUARD_KURONIA_SAVE_H

// The save screen: over the map, the whole screen. A title, a message, the report (the party on its stands, then
// where and how long) and, when there is something to choose, two cards. start_menu.c runs the saving itself.

extern const u8 gKSaveText_Ask[], gKSaveText_Yes[], gKSaveText_No[];
extern const u8 gKSaveText_Different[], gKSaveText_DifferentYes[], gKSaveText_DifferentNo[];
extern const u8 gKSaveText_Saving[], gKSaveText_Saved[], gKSaveText_Failed[];

void KuroniaSave_Open(void);
void KuroniaSave_Close(void);
void KuroniaSave_Show(const u8 *message, const u8 *first, const u8 *second, u32 chosen);   // first == NULL: no cards
s32 KuroniaSave_Input(void);            // -1: nothing yet; 0: the first card; 1: the second, or B
void KuroniaSave_NoteSaved(void);       // the game was just saved, or loaded: its play time is "last saved"

bool32 KuroniaSave_Ready(void);     // everything has been drawn: the screen can be shown

#endif // GUARD_KURONIA_SAVE_H
