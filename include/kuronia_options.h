#ifndef GUARD_KURONIA_OPTIONS_H
#define GUARD_KURONIA_OPTIONS_H

// The options menu (src/kuronia_options.c), in the save screen's look: the menu's own icon and title in the
// corner, a box saying what the chosen option does, a panel with every option and all its choices in a row (the
// one in use in a pill), and two cards: save the changes, or go back without saving. The game's own six options,
// and the language (which changes the screen's texts at once, to be seen before saving).
// Up and down choose an option, left and right change it; A on a card does what it says; B goes to the cards
// when something has changed, and leaves when nothing has. It returns to gMain.savedCallback.
// Backdrop: tools/kuronia/options_screen.py.

void CB2_KuroniaOptions(void);

#endif // GUARD_KURONIA_OPTIONS_H
