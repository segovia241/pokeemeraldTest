#include "global.h"
#include "kuronia_challenge.h"
#include "battle.h"
#include "battle_setup.h"
#include "data.h"
#include "event_data.h"
#include "item.h"
#include "main.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "random.h"
#include "script.h"
#include "string_util.h"
#include "wild_encounter.h"
#include "constants/battle.h"
#include "constants/characters.h"
#include "constants/region_map_sections.h"

// See kuronia_challenge.h. The rules; the screens are in kuronia_challenge_ui.c.

STATIC_ASSERT(KURONIA_ZONE_COUNT >= MAPSEC_COUNT, KuroniaZonesHoldEverySection);

#define RULES (gSaveBlock2Ptr->pokedex)
#define ZONES (gSaveBlock3Ptr->kuroniaZones)
#define STATE(zone) (ZONES[zone] >> 13)
#define SPECIES_OF(zone) (ZONES[zone] & 0x1FFF)
#define SET_ZONE(zone, state, species) (ZONES[zone] = ((state) << 13) | ((species) & 0x1FFF))

extern const u8 EventScript_KChallengeLastLife[];

// Global so that the translations' tables can name them (translations/*.txt).
const u8 gKChallengeText_Fallen[] = _("Fallen");
const u8 gKChallengeText_LastLife[] = _("You lost your last life.\nThe game goes on in Normal mode.");
const u8 gKChallengeText_TeamFell[] = _("Your whole team fell.\nThe game goes on in Normal mode.");

// The battle under way, as the challenge sees it
static EWRAM_DATA struct
{
    bool8 counts;       // a battle the rules apply to
    bool8 wild;
    bool8 first;        // the zone's first encounter, met with a Poke Ball in the bag
    u8 zone;
    u16 species;
} sBattle = {0};

u32 KChallenge_Mode(void)
{
    return RULES.kuroniaMode < KCHALLENGE_MODES ? RULES.kuroniaMode : KCHALLENGE_NORMAL;
}

bool32 KChallenge_On(void)
{
    return KChallenge_Mode() != KCHALLENGE_NORMAL;
}

bool32 KChallenge_Random(void)
{
    return KChallenge_Mode() == KCHALLENGE_RANDOMLOCKE;
}

bool32 KChallenge_IsFallenBox(u32 boxId)
{
    return KChallenge_On() && boxId == KCHALLENGE_FALLEN_BOX;
}

u32 KChallenge_ZoneState(u32 mapSec)
{
    return mapSec < KURONIA_ZONE_COUNT ? STATE(mapSec) : KZONE_UNSEEN;
}

u32 KChallenge_ZoneSpecies(u32 mapSec)
{
    return mapSec < KURONIA_ZONE_COUNT ? SPECIES_OF(mapSec) : SPECIES_NONE;
}

u32 KChallenge_Lives(void)
{
    return RULES.kuroniaLives;
}

bool32 KChallenge_HasLives(void)
{
    return RULES.kuroniaLivesAtStart != 0;
}

// The speech before a game has left the mode and its rules in the save's second block, which a new game does not clear.
void KChallenge_NewGame(void)
{
    if (RULES.kuroniaMode >= KCHALLENGE_MODES)
        RULES.kuroniaMode = KCHALLENGE_NORMAL;
    RULES.kuroniaNotice = FALSE;
    RULES.kuroniaChallengeSpare = 0;
    if (RULES.kuroniaMode == KCHALLENGE_NORMAL)
    {
        RULES.kuroniaNoDupes = RULES.kuroniaShiny = RULES.kuroniaGiftsCount = RULES.kuroniaSetStyle = RULES.kuroniaNoItems = FALSE;
        RULES.kuroniaLivesAtStart = 0;
    }
    RULES.kuroniaLives = RULES.kuroniaLivesAtStart;
    RULES.kuroniaSeed = Random32() ^ (gMain.vblankCounter1 << 7) ^ gMain.vblankCounter2;
    if (KChallenge_On())
    {
        StringCopy(GetBoxNamePtr(KCHALLENGE_FALLEN_BOX), gKChallengeText_Fallen);
        if (RULES.kuroniaSetStyle)
            gSaveBlock2Ptr->optionsBattleStyle = OPTIONS_BATTLE_STYLE_SET;
    }
}

void KChallenge_OnMapLoad(void)
{
    u32 zone = gMapHeader.regionMapSectionId;

    if (KChallenge_On() && zone < KURONIA_ZONE_COUNT && STATE(zone) == KZONE_UNSEEN && GetCurrentMapWildMonHeaderId() != HEADER_NONE)
        SET_ZONE(zone, KZONE_PENDING, SPECIES_NONE);
}

static bool32 HasBall(void)
{
    u32 i;

    for (i = 0; i < gBagPockets[POCKET_POKE_BALLS].capacity; i++)
    {
        if (GetBagItemId(POCKET_POKE_BALLS, i) != ITEM_NONE)
            return TRUE;
    }
    return FALSE;
}

static bool32 Caught(u32 species)
{
    return GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT);
}

// Whether this species or one that it becomes has been caught, down every branch
static bool32 CaughtFrom(u32 species, u32 depth)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);
    u32 i;

    if (Caught(species))
        return TRUE;
    if (evolutions == NULL || depth == 0)
        return FALSE;
    for (i = 0; evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].targetSpecies != species && CaughtFrom(evolutions[i].targetSpecies, depth - 1))
            return TRUE;
    }
    return FALSE;
}

// The duplicates clause: somebody of its line has been caught already
static bool32 IsDuplicate(u32 species)
{
    u32 i, before;

    for (i = 0; i < 3; i++)
    {
        before = GetSpeciesPreEvolution(species);
        if (before == SPECIES_NONE)
            break;
        species = before;
    }
    return CaughtFrom(species, 3);
}

void KChallenge_BattleBegin(void)
{
    u32 zone = gMapHeader.regionMapSectionId;

    memset(&sBattle, 0, sizeof(sBattle));
    if (!KChallenge_On() || zone >= KURONIA_ZONE_COUNT)
        return;
    if (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED | BATTLE_TYPE_SAFARI | BATTLE_TYPE_FRONTIER | BATTLE_TYPE_CATCH_TUTORIAL
                          | BATTLE_TYPE_FIRST_BATTLE | BATTLE_TYPE_PYRAMID | BATTLE_TYPE_TRAINER_HILL | BATTLE_TYPE_EREADER_TRAINER | BATTLE_TYPE_SECRET_BASE))
        return;
    sBattle.counts = TRUE;
    sBattle.wild = !(gBattleTypeFlags & BATTLE_TYPE_TRAINER);
    sBattle.zone = zone;
    sBattle.species = GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES);
    sBattle.first = sBattle.wild && STATE(zone) <= KZONE_PENDING && HasBall();
    if (RULES.kuroniaSetStyle)
        gSaveBlock2Ptr->optionsBattleStyle = OPTIONS_BATTLE_STYLE_SET;
}

bool32 KChallenge_CanThrowBall(void)
{
    if (!KChallenge_On() || !sBattle.counts || !sBattle.wild)
        return TRUE;
    if (RULES.kuroniaShiny && IsMonShiny(&gParties[B_TRAINER_OPPONENT_A][0]))
        return TRUE;
    if (!sBattle.first)
        return FALSE;
    if (RULES.kuroniaNoDupes && IsDuplicate(sBattle.species))
        return FALSE;
    return TRUE;
}

bool32 KChallenge_MustNickname(void)
{
    return KChallenge_On() && sBattle.counts;
}

bool32 KChallenge_NoRevive(void)
{
    return KChallenge_On();
}

bool32 KChallenge_NoBagNow(void)
{
    return KChallenge_On() && RULES.kuroniaNoItems && (gBattleTypeFlags & BATTLE_TYPE_TRAINER);
}

void KChallenge_GiftMon(u32 species)
{
    u32 zone = gMapHeader.regionMapSectionId;

    // not the first Pokemon of the game: the starter is nobody's encounter
    if (KChallenge_On() && RULES.kuroniaGiftsCount && zone < KURONIA_ZONE_COUNT && gPartiesCount[B_TRAINER_PLAYER] != 0 && STATE(zone) <= KZONE_PENDING)
        SET_ZONE(zone, KZONE_CAUGHT, species);
}

static void LoseLife(void)
{
    if (RULES.kuroniaLives != 0)
        RULES.kuroniaLives--;
    if (RULES.kuroniaLives == 0)
    {
        RULES.kuroniaMode = KCHALLENGE_NORMAL;      // what was caught, the zones and the fallen stay as they are
        RULES.kuroniaNotice = TRUE;
    }
}

// To the box of the fallen, its item back to the bag. A full box lets go of its oldest.
static void Bury(struct Pokemon *mon)
{
    u32 item = GetMonData(mon, MON_DATA_HELD_ITEM);
    s32 spot = GetFirstFreeBoxSpot(KCHALLENGE_FALLEN_BOX);

    if (item != ITEM_NONE)
    {
        AddBagItem(item, 1);        // a full pocket loses it
        item = ITEM_NONE;
        SetMonData(mon, MON_DATA_HELD_ITEM, &item);
    }
    if (spot < 0)
    {
        for (spot = 0; spot < IN_BOX_COUNT - 1; spot++)
            SetBoxMonAt(KCHALLENGE_FALLEN_BOX, spot, GetBoxedMonPtr(KCHALLENGE_FALLEN_BOX, spot + 1));
    }
    SetBoxMonAt(KCHALLENGE_FALLEN_BOX, spot, &mon->box);
    ZeroMonData(mon);
}

static bool32 Fainted(struct Pokemon *mon)
{
    return GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG) && GetMonData(mon, MON_DATA_HP) == 0;
}

static bool32 Alive(struct Pokemon *mon)
{
    return GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG) && GetMonData(mon, MON_DATA_HP) != 0;
}

void KChallenge_BattleEnd(void)
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    u32 i, alive = 0, buried = 0;

    if (!sBattle.counts || !KChallenge_On())
    {
        sBattle.counts = FALSE;
        return;
    }
    sBattle.counts = FALSE;

    if (sBattle.wild && STATE(sBattle.zone) <= KZONE_PENDING)
    {
        u32 state = KZONE_PENDING;

        if (gBattleOutcome == B_OUTCOME_CAUGHT)
            state = KZONE_CAUGHT;
        else if (!sBattle.first || (RULES.kuroniaNoDupes && IsDuplicate(sBattle.species)))
            state = KZONE_PENDING;      // met without a ball, or one of a line already caught: it does not count
        else if (gBattleOutcome == B_OUTCOME_WON || gBattleOutcome == B_OUTCOME_DREW)
            state = KZONE_BEATEN;
        else
            state = KZONE_FLED;         // it ran, or the player did, or the player lost
        SET_ZONE(sBattle.zone, state, state == KZONE_PENDING ? SPECIES_NONE : sBattle.species);
    }

    for (i = 0; i < PARTY_SIZE; i++)
        alive += Alive(&party[i]);
    if (alive == 0)
    {
        // the whole team fell: a life goes, and the team stays (with no life left the game is a Normal one from here)
        LoseLife();
        return;
    }
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (!Fainted(&party[i]))
            continue;
        if (KCHALLENGE_LIFE_LOST == KLIFE_PER_FAINT && KChallenge_HasLives())
        {
            LoseLife();
            if (!KChallenge_On())
                break;
        }
        Bury(&party[i]);
        buried++;
    }
    if (buried != 0)
    {
        CompactPartySlots();
        CalculatePlayerPartyCount();
    }
}

// For the tests alone (tools/kuronia/eventos/probar.py writes here; nothing in the game does): a wild battle with this species at
// this level begins as soon as the player is free on the map. Before it, the first of the team may be given an item to hold
// or be left fainted.
EWRAM_DATA struct KuroniaChallengeTest gKChallengeTest = {0};

bool32 KChallenge_TryNotice(void)
{
    if (gKChallengeTest.species != SPECIES_NONE)
    {
        u32 zero = 0;

        if (gKChallengeTest.item != ITEM_NONE)
            SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM, &gKChallengeTest.item);
        if (gKChallengeTest.faint)
            SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HP, &zero);
        CreateWildMon(gKChallengeTest.species, gKChallengeTest.level);
        memset(&gKChallengeTest, 0, sizeof(gKChallengeTest));
        BattleSetup_StartWildBattle();
        return TRUE;
    }
    if (!RULES.kuroniaNotice)
        return FALSE;
    RULES.kuroniaNotice = FALSE;
    gSpecialVar_0x8004 = KChallenge_HasLives();
    ScriptContext_SetupScript(EventScript_KChallengeLastLife);
    return TRUE;
}

// --- Randomlocke ---

static u32 Mix(u32 a, u32 b)
{
    a ^= b + 0x9E3779B9 + (a << 6) + (a >> 2);
    a ^= a >> 16;
    a *= 0x7FEB352D;
    a ^= a >> 15;
    a *= 0x846CA68B;
    a ^= a >> 16;
    return a;
}

// What may come out of the draw: a species of its own (the first of its forms, or a regional one), no form that only a battle
// gives, and nothing legendary until the eighth badge (docs/desafios.md, 3.3).
static bool32 Drawable(u32 species)
{
    const struct SpeciesInfo *info = &gSpeciesInfo[species];
    const u16 *forms;

    if (species == SPECIES_NONE || species >= SPECIES_EGG || !IsSpeciesEnabled(species) || info->baseHP == 0 || info->natDexNum == NATIONAL_DEX_NONE)
        return FALSE;
    if (info->isMegaEvolution || info->isPrimalReversion || info->isGigantamax || info->isTeraForm || info->isTotem)
        return FALSE;
    if ((info->isRestrictedLegendary || info->isSubLegendary || info->isMythical || info->isUltraBeast || info->isParadox) && !FlagGet(FLAG_BADGE08_GET))
        return FALSE;
    forms = GetSpeciesFormTable(species);
    if (forms != NULL && forms[0] != species && !(info->isAlolanForm || info->isGalarianForm || info->isHisuianForm || info->isPaldeanForm))
        return FALSE;
    return TRUE;
}

enum { DRAW_ANY, DRAW_BASIC, DRAW_ALIKE };

static u32 Draw(u32 species, u32 key, u32 kind)
{
    u32 total = GetSpeciesBaseStatTotal(species), start, i, pass, s;

    if (species == SPECIES_NONE || species >= SPECIES_EGG)
        return species;
    start = Mix(RULES.kuroniaSeed, key) % (SPECIES_EGG - 1);
    for (pass = 0; pass < 2; pass++)
    {
        for (i = 0; i < SPECIES_EGG - 1; i++)
        {
            s = 1 + (start + i) % (SPECIES_EGG - 1);
            if (!Drawable(s))
                continue;
            if (pass == 0 && kind == DRAW_ALIKE)
            {
                u32 other = GetSpeciesBaseStatTotal(s);

                if (other * 10 > total * 11 || other * 10 < total * 9)      // within a tenth of its strength
                    continue;
            }
            if (pass == 0 && kind == DRAW_BASIC && (GetSpeciesEvolutions(s) == NULL || GetSpeciesPreEvolution(s) != SPECIES_NONE))
                continue;
            return s;
        }
    }
    return species;
}

// The same zone gives the same species for the same slot of its table, whatever the map of the zone
u32 KChallenge_WildSpecies(u32 species)
{
    if (!KChallenge_Random())
        return species;
    return Draw(species, Mix(0x57494C44 + gMapHeader.regionMapSectionId, species), DRAW_ANY);
}

u32 KChallenge_StarterSpecies(u32 species, u32 slot)
{
    if (!KChallenge_Random())
        return species;
    return Draw(species, Mix(0x53544152, slot), DRAW_BASIC);
}

// Another species of about its strength in its place, at its level and with the moves of that level. The same trainer has
// the same team in every battle of a game: the key is the trainer's name and class, not where the ROM keeps them.
void KChallenge_TrainerMon(struct Pokemon *mon, const struct Trainer *trainer, u32 slot)
{
    u32 species = GetMonData(mon, MON_DATA_SPECIES), key = trainer->trainerClass, i, to;

    if (!KChallenge_Random() || species == SPECIES_NONE)
        return;
    for (i = 0; i < TRAINER_NAME_LENGTH && trainer->trainerName[i] != EOS; i++)
        key = Mix(key, trainer->trainerName[i]);
    to = Draw(species, Mix(Mix(0x54524E52 + slot, key), species), DRAW_ALIKE);
    if (to == species)
        return;
    CreateMonWithIVs(mon, to, GetMonData(mon, MON_DATA_LEVEL), Mix(key, slot + RULES.kuroniaSeed), OTID_STRUCT_RANDOM_NO_SHINY, GetMonData(mon, MON_DATA_HP_IV));
    GiveMonInitialMoveset(mon);
}
