#ifndef GUARD_KURONIA_CLOCK_H
#define GUARD_KURONIA_CLOCK_H

// The clock on the player's wall (src/kuronia_clock.c): setting it, once, and looking at it. Both go to gMain.savedCallback.
void CB2_KClock_Set(void);
void CB2_KClock_View(void);

#endif // GUARD_KURONIA_CLOCK_H
