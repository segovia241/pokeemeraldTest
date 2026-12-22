#ifndef GUARD_KURONIA_LANG_H
#define GUARD_KURONIA_LANG_H

// The game's language. English is the text the game is written in; every other language is a table of
// translations (translations/<code>.txt, see docs/traduccion.md) looked up when a text is about to be shown.

enum KuroniaLanguage
{
    KLANG_UNSET,        // not chosen yet: the game asks before the intro
    KLANG_ENGLISH,
    KLANG_SPANISH,
    KLANG_COUNT
};

extern u8 gKuroniaLanguage;

// The text to show for `str` in the chosen language: its translation if it has one, else `str` itself.
const u8 *Tr(const u8 *str);

// After the copyright screen: asks for the language if there is none yet (or SELECT is held), then starts the intro.
void CB2_KuroniaLanguageGate(void);

#endif // GUARD_KURONIA_LANG_H
