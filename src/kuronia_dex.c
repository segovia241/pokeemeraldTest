#include "global.h"
#include "kuronia_dex.h"
#include "kuronia_lang.h"
#include "move.h"
#include "pokemon.h"
#include "string_util.h"
#include "text.h"
#include "constants/abilities.h"
#include "constants/items.h"
#include "constants/moves.h"

// See kuronia_dex.h.

#include "data/kuronia_dex_es.h"

static const u8 *Pick(const u8 *const *names, const u8 *const *texts, u32 count, u32 index, u32 what, const u8 *english)
{
    const u8 *text = NULL;

    if (gKuroniaLanguage == KLANG_SPANISH && index < count)
        text = (what == KDEX_NAME) ? names[index] : texts[index];
    return text != NULL ? text : english;
}

const u8 *KuroniaMoveText(u32 move, u32 what, const u8 *english)
{
    return Pick(sMoveNames, sMoveTexts, ARRAY_COUNT(sMoveNames), move, what, english);
}

const u8 *KuroniaAbilityText(u32 ability, u32 what, const u8 *english)
{
    return Pick(sAbilityNames, sAbilityTexts, ARRAY_COUNT(sAbilityNames), ability, what, english);
}

const u8 *KuroniaItemText(u32 item, u32 what, const u8 *english)
{
    return Pick(sItemNames, sItemTexts, ARRAY_COUNT(sItemNames), item, what, english);
}

// A species' kind ("Pokémon Pez Lodo") and Pokédex text in Spanish, by National Pokédex number; NULL in English or with none.
// They are the species' own: another form of it (a regional one, a Mega) keeps the game's English ones.
const u8 *KuroniaSpeciesText(u32 nationalNum, u32 what)
{
    if (gKuroniaLanguage != KLANG_SPANISH || nationalNum >= ARRAY_COUNT(sSpeciesKinds))
        return NULL;
    return (what == KDEX_NAME) ? sSpeciesKinds[nationalNum] : sSpeciesTexts[nationalNum];
}

const u8 *GetAbilityName(u32 ability)
{
    return KuroniaAbilityText(ability, KDEX_NAME, gAbilitiesInfo[ability].name);
}

const u8 *GetAbilityDescription(u32 ability)
{
    return KuroniaAbilityText(ability, KDEX_TEXT, gAbilitiesInfo[ability].description);
}

const u8 gKuroniaFontsNormal[] = {FONT_NORMAL, FONT_NARROW, FONT_SMALL_NARROW, FONT_SMALL_NARROWER, 0xFF};
const u8 gKuroniaFontsSmall[] = {FONT_SMALL, FONT_SMALL_NARROW, FONT_SMALL_NARROWER, 0xFF};

// Breaks the text in place at its spaces, a line as long as it can be; gives how many lines there are.
static u32 Wrap(u8 *text, u32 font, s32 width)
{
    u32 lines = 1;
    s32 lineWidth = 0, space = GetStringWidth(font, COMPOUND_STRING(" "), 0);
    u8 *before = NULL;      // the space before the word that begins at `text`

    while (TRUE)
    {
        u8 *end = text, last;
        s32 wordWidth;

        while (*end != EOS && *end != CHAR_SPACE)
            end++;
        last = *end;
        *end = EOS;
        wordWidth = GetStringWidth(font, text, 0);
        *end = last;
        if (before != NULL && lineWidth + space + wordWidth > width)
        {
            *before = CHAR_NEWLINE;
            lines++;
            lineWidth = wordWidth;
        }
        else
        {
            lineWidth += (before != NULL ? space : 0) + wordWidth;
        }
        if (last == EOS)
            return lines;
        before = end;
        text = end + 1;
    }
}

u32 KuroniaFitText(u8 *dest, const u8 *src, const u8 *fonts, s32 width, s32 height, s32 lineHeight)
{
    bool32 hasLines = FALSE;
    const u8 *c;
    u32 i;

    src = Tr(src);
    for (c = src; *c != EOS; c++)
        if (*c == CHAR_NEWLINE)
            hasLines = TRUE;
    for (i = 0;; i++)
    {
        StringCopy(dest, src);
        if (hasLines ? (s32)GetStringWidth(fonts[i], dest, 0) <= width : (s32)Wrap(dest, fonts[i], width) * lineHeight <= height)
            break;
        if (fonts[i + 1] == 0xFF)
            break;
    }
    return fonts[i];
}
