#ifndef GUARD_KURONIA_DEX_PAGES_H
#define GUARD_KURONIA_DEX_PAGES_H

// The Pokédex's other screens in the look of its list (previews/menu/pokedex_ficha_boceto.png, pokedex_stats_bw2_boceto.png): the pages of
// an entry and the new entry after a catch. The red with its grid, near-black leaning plates with grey edges that follow the list's arc,
// gold for what is chosen, the species' picture at the left over the color of its type, the strip above with the six pages, every screen's
// bar below.
//
// The Pokédex's own tasks (src/pokedex.c, src/pokedex_plus_hgss.c) still run every page: what is shown, the keys, the change of page.
// They call these where they loaded their pictures and printed their letters. Art: tools/kuronia/dex_pages_screen.py.
#define KURONIA_DEX_PAGES   TRUE

// where the species' picture stands (its center): on INFO, higher, over the description; on the others, where the list has it
#define KPAGE_PIC_X         44
#define KPAGE_PIC_Y         70
#define KPAGE_INFO_PIC_Y    54

enum { KPAGE_FULL, KPAGE_INFO, KPAGE_MOVES, KPAGE_PLAIN };          // the grounds: how much of the left side there is
enum { KTAB_INFO, KTAB_AREA, KTAB_STATS, KTAB_EVO, KTAB_CRY, KTAB_SIZE };

void KuroniaDexPage_Ground(u32 kind, enum Species species);         // layer 3 and every palette; SPECIES_NONE: the side in grey
void KuroniaDexPage_Tabs(s32 open);                                 // layer 1
void KuroniaDexPage_Pic(u32 spriteId, enum Species species, bool32 info);
void KuroniaDexPage_Leave(void);

// STATS has four states, which A walks. The moves come from the Pokédex's own list of them.
enum { KSTATS_BASE, KSTATS_ABILITIES, KSTATS_BREEDING, KSTATS_MOVES, KSTATS_COUNT };
struct KPageMoves
{
    u16 selected, total, numEgg, numLevel;      // egg moves come first, then the ones by level, then the taught ones
    enum Move (*get)(u32 index);
};
void KuroniaDexPage_Stats(u32 state, enum NationalDexOrder dexNum, bool32 national, const struct KPageMoves *moves);

// EVOL. and its forms: the family, or the forms, on rows as the list's. It owns its sprites, the species' picture included.
void KuroniaDexPage_WheelOpen(enum Species species, bool32 forms, bool32 national);
enum Species KuroniaDexPage_WheelInput(void);
void KuroniaDexPage_WheelRegisters(void);
void KuroniaDexPage_WheelClose(void);

// GRITO: the Pokédex's own waveform inside a plate, and the volume as bars.
void KuroniaDexPage_Cry(enum NationalDexOrder dexNum, bool32 national);
void KuroniaDexPage_CryColors(void);
void KuroniaDexPage_CryRegisters(void);
void KuroniaDexPage_CryFrame(void);
void KuroniaDexPage_CryLeave(void);

// TALLA
void KuroniaDexPage_Size(enum NationalDexOrder dexNum, u32 trainerScale, u32 monScale);
void KuroniaDexPage_SizeSprite(u32 spriteId, bool32 trainer, enum Species species);

// The search. The rows are the Pokédex's own search items, in its order (SEARCH_NAME to SEARCH_OK).
enum { KSEARCH_NAME, KSEARCH_COLOR, KSEARCH_TYPE1, KSEARCH_TYPE2, KSEARCH_ORDER, KSEARCH_MODE, KSEARCH_OK };
enum { KSEARCH_TOP, KSEARCH_MENU, KSEARCH_PARAM };      // choosing a tab; a row or the button; one of a row's choices
struct KSearchView
{
    u8 mode, topBar, item, national;
    u8 values[6];               // the choice each row has
    u8 listTop, listCursor;     // of the row in hand: the first choice shown, and which of the six shown is chosen
    const u8 *message;          // at the bar's left, or NULL
};
void KuroniaDexPage_Search(const struct KSearchView *view);
extern const u8 gKSearchText_Searching[], gKSearchText_Done[], gKSearchText_NoneFound[];

void KuroniaDexPage_Info(enum NationalDexOrder dexNum, bool32 national, bool32 owned, bool32 newEntry);

#endif // GUARD_KURONIA_DEX_PAGES_H
