#ifndef GUARD_KURONIA_MAIN_MENU_H
#define GUARD_KURONIA_MAIN_MENU_H

// What was chosen on the new main menu, for the original one to carry out
enum
{
    KURONIA_MENU_NONE,
    KURONIA_MENU_CONTINUE,
    KURONIA_MENU_NEW_GAME,
    KURONIA_MENU_OPTION,
};

extern u8 gKuroniaMenuChoice;

void CB2_InitKuroniaMainMenu(void);

#endif // GUARD_KURONIA_MAIN_MENU_H
