#ifndef GUARD_KURONIA_GENDER_H
#define GUARD_KURONIA_GENDER_H

#include "main.h"

// The choice of boy or girl after Tessera Kuronia's (addons/tessera_pokebw2/screens/gender_select): both side by side,
// left and right bring one to the front, A chooses it, and a yes or no confirms it. The choice goes to the save's
// playerGender; then `callback` is the main callback. To be opened from a black screen, and leaves one. The one in front
// at first is the save's playerGender, so whoever asks for the first time sets it to MALE before.
void KGender_Open(MainCallback callback);

#endif // GUARD_KURONIA_GENDER_H
