#ifndef GUARD_KURONIA_LIGHT_H
#define GUARD_KURONIA_LIGHT_H

// The overworld's light: the shadows of clouds drifting over everything. (The warm tone of the day is the day's
// tint, in overworld.c.)

void KuroniaLight_Update(void);         // every frame of the overworld, before the sprites are laid out
void KuroniaLight_VBlank(void);         // in the overworld's vertical blank

#endif // GUARD_KURONIA_LIGHT_H
