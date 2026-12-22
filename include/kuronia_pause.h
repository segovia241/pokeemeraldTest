#ifndef GUARD_KURONIA_PAUSE_H
#define GUARD_KURONIA_PAUSE_H

// The pause menu over the map: a wheel of options at the left that turns as a clock's hand does, the team's cards at
// the right, and a bar at the foot with the place's name and the shortcuts.

enum KuroniaPauseOption
{
    KPAUSE_POKEDEX,
    KPAUSE_DEXNAV,
    KPAUSE_POKEMON,
    KPAUSE_BAG,
    KPAUSE_POKENAV,
    KPAUSE_PLAYER,
    KPAUSE_OPTION_COUNT
};

enum KuroniaPauseInput
{
    KPAUSE_INPUT_NONE,
    KPAUSE_INPUT_CHOSE,     // A: the option in the middle of the wheel, see KuroniaPause_Chosen
    KPAUSE_INPUT_SAVE,      // SELECT
    KPAUSE_INPUT_OPTIONS,   // L
    KPAUSE_INPUT_CLOSE      // B or START
};

void KuroniaPause_Open(const u8 *options, u32 count);
void KuroniaPause_Close(void);          // back to the map as it was
u32 KuroniaPause_Input(void);
u32 KuroniaPause_Chosen(void);
bool32 KuroniaPause_FadeOut(void);      // call every frame when leaving for another screen; TRUE once all is black

#endif // GUARD_KURONIA_PAUSE_H
