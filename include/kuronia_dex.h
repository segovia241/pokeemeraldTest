#ifndef GUARD_KURONIA_DEX_H
#define GUARD_KURONIA_DEX_H

// The moves', abilities' and items' names and descriptions in the game's language: `english` itself, unless the language is
// Spanish and there is a translation (translations/dex_es.tsv, tools/kuronia/dex_es.py). GetMoveName, GetMoveDescription,
// GetItemName, GetItemDescription and GetAbilityName ask here; nothing else has to.
//
// A Spanish description has no line breaks: who shows it breaks it with KuroniaFitText.
enum { KDEX_NAME, KDEX_TEXT };

const u8 *KuroniaMoveText(u32 move, u32 what, const u8 *english);
const u8 *KuroniaAbilityText(u32 ability, u32 what, const u8 *english);
const u8 *KuroniaItemText(u32 item, u32 what, const u8 *english);
const u8 *KuroniaSpeciesText(u32 nationalNum, u32 what);     // KDEX_NAME: its kind; KDEX_TEXT: its Pokédex text

const u8 *GetAbilityName(u32 ability);
const u8 *GetAbilityDescription(u32 ability);

// `src` into `dest` (room for 256) in lines that fit in `width`, and the font for them: the first of the list, which ends in 0xFF,
// whose lines, `lineHeight` apart, fit in `height` too; the last one if none does. One that has its own lines keeps them.
u32 KuroniaFitText(u8 *dest, const u8 *src, const u8 *fonts, s32 width, s32 height, s32 lineHeight);
extern const u8 gKuroniaFontsNormal[], gKuroniaFontsSmall[];

#endif // GUARD_KURONIA_DEX_H
