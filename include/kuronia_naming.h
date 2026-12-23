#ifndef GUARD_KURONIA_NAMING_H
#define GUARD_KURONIA_NAMING_H

#include "main.h"

// The text entry after Tessera Kuronia's (addons/tessera_pokebw2/screens/name_input): one screen for every text the
// game asks - the player's name, a rival's, a nickname, a box's name, Walda's phrase, a code. A banner with the
// picture of what is named, the prompt, one bar per character, thirteen keys by five in three pages, the pages as
// tabs, Delete and OK. The arguments are DoNamingScreen's, which calls this.
void KNaming_Open(u8 templateNum, u8 *destBuffer, u16 monSpeciesOrPlayerGender, u16 monGender, u32 monPersonality, MainCallback returnCallback);

#endif // GUARD_KURONIA_NAMING_H
