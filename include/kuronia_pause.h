#ifndef GUARD_KURONIA_PAUSE_H
#define GUARD_KURONIA_PAUSE_H

// The pause menu over the map: the team's cards above, a carousel of options below them, and a bar at
// the foot with the place's name.

enum KuroniaPauseOption
{
    KPAUSE_POKEDEX,
    KPAUSE_DEXNAV,
    KPAUSE_POKEMON,
    KPAUSE_BAG,
    KPAUSE_POKENAV,
    KPAUSE_PLAYER,
    KPAUSE_SAVE,
    KPAUSE_OPTIONS,
    KPAUSE_OPTION_COUNT
};

enum KuroniaPauseInput
{
    KPAUSE_INPUT_NONE,
    KPAUSE_INPUT_CHOSE,     // A: the option in the middle of the wheel, see KuroniaPause_Chosen
    KPAUSE_INPUT_CLOSE,     // B or START
    KPAUSE_INPUT_BOXES,     // SELECT: the PC's boxes, where they may be opened
    KPAUSE_INPUT_LEVEL,     // R, once its gains have been shown: the team is taken up to the level cap minus two
    KPAUSE_INPUT_ZONES      // L, in the challenge modes: the visited zones (kuronia_challenge.h)
};

void KuroniaPause_Open(const u8 *options, u32 count);
void KuroniaPause_Close(void);          // back to the map as it was
u32 KuroniaPause_Input(void);
void KuroniaPause_BeforeDraw(void);     // every frame on the map, once its sprites have moved
void KuroniaPause_AfterFade(void);      // every frame on the map, once the palettes' fade has been updated
u32 KuroniaPause_Chosen(void);
bool32 KuroniaPause_FadeOut(void);      // call every frame when leaving for another screen; TRUE once all is black

bool32 KuroniaPause_FadeOutAndClose(void);    // the same, closing the menu in full once black (for what is drawn over the map)

#endif // GUARD_KURONIA_PAUSE_H
