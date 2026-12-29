@ For looking at the battle screen (KURONIA_BATTLE_TEST in include/config/general.h):
@ a new game starts with a team and, a moment after the map appears, meets a wild Blissey that knows only Self-Destruct.
Kuronia_EventScript_TestBattle::
	lock
	delay 90
	setwildbattle SPECIES_BLISSEY, 10
	callnative KuroniaTest_WildMoves
	dowildbattle
	release
	end

@ For testing the party menu and the bag: a man in Littleroot Town who replaces the team with one in several
@ states (paralyzed, burned, poisoned, low on HP, fainted, one that a stone evolves) and fills the bag.
Kuronia_EventScript_TestGiver::
	lock
	faceplayer
	msgbox Kuronia_Text_TestGiverAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kuronia_EventScript_TestGiverBoxes
	callnative KuroniaTest_GiveTeam
	additem ITEM_POTION, 10
	additem ITEM_SUPER_POTION, 5
	additem ITEM_HYPER_POTION, 5
	additem ITEM_MAX_POTION, 3
	additem ITEM_FULL_RESTORE, 3
	additem ITEM_REVIVE, 5
	additem ITEM_MAX_REVIVE, 2
	additem ITEM_SACRED_ASH, 1
	additem ITEM_ANTIDOTE, 3
	additem ITEM_PARALYZE_HEAL, 3
	additem ITEM_BURN_HEAL, 3
	additem ITEM_FULL_HEAL, 3
	additem ITEM_ETHER, 3
	additem ITEM_PP_UP, 3
	additem ITEM_HP_UP, 3
	additem ITEM_RARE_CANDY, 10
	additem ITEM_FIRE_STONE, 1
	additem ITEM_WATER_STONE, 1
	additem ITEM_THUNDER_STONE, 1
	additem ITEM_LEFTOVERS, 1
	additem ITEM_ORANGE_MAIL, 1
	additem ITEM_ORAN_BERRY, 5
	additem ITEM_SITRUS_BERRY, 5
	additem ITEM_POKE_BALL, 10
	additem ITEM_TM01, 1
	additem ITEM_TM13, 1
	playfanfare MUS_OBTAIN_ITEM
	waitfanfare
	msgbox Kuronia_Text_TestGiverDone, MSGBOX_DEFAULT
Kuronia_EventScript_TestGiverEnd::
	release
	end

@ Answering no to the team: he offers the PC's boxes instead, the first two with some POKéMON in them.
Kuronia_EventScript_TestGiverBoxes::
	msgbox Kuronia_Text_TestGiverBoxes, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kuronia_EventScript_TestGiverNames
	callnative KuroniaTest_FillBoxes
	special ShowPokemonStorageSystemPC
	waitstate
	release
	end

Kuronia_Text_TestGiverAsk::
	.string "I can give you a team and items to\n"
	.string "test with. Your team will be replaced.\p"
	.string "Do you want them?$"

Kuronia_Text_TestGiverDone::
	.string "There you go: six POKéMON in several\n"
	.string "states, and a bag full of items.$"

@ No to the boxes too: the text entry, for the first POKéMON's nickname or for the player's own name.
Kuronia_EventScript_TestGiverNames::
	msgbox Kuronia_Text_TestGiverNickname, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kuronia_EventScript_TestGiverOwnName
	setvar VAR_0x8004, 0
	special ChangePokemonNickname
	waitstate
	release
	end

Kuronia_EventScript_TestGiverOwnName::
	msgbox Kuronia_Text_TestGiverOwnName, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kuronia_EventScript_TestGiverGender
	callnative KuroniaTest_NamePlayer
	waitstate
	release
	end

Kuronia_EventScript_TestGiverGender::
	msgbox Kuronia_Text_TestGiverGender, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kuronia_EventScript_TestGiverDexNav
	fadescreen FADE_TO_BLACK
	callnative KuroniaTest_ChooseGender
	waitstate
	release
	end

Kuronia_Text_TestGiverBoxes::
	.string "Then, do you want to open the PC's\n"
	.string "boxes? I'll put some POKéMON in them.$"

Kuronia_Text_TestGiverNickname::
	.string "Give your first POKéMON a nickname?$"

Kuronia_Text_TestGiverOwnName::
	.string "Then, change your own name?$"

Kuronia_Text_TestGiverGender::
	.string "And choose again between boy and girl?$"

@ No to all of that: the DexNav, which no script of the story gives yet. It also marks Route 101's species as seen, to have what to search for.
Kuronia_EventScript_TestGiverDexNav::
	msgbox Kuronia_Text_TestGiverDexNav, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kuronia_EventScript_TestGiverEnd
	setflag DN_FLAG_DEXNAV_GET
	setseenmon SPECIES_POOCHYENA
	setseenmon SPECIES_ZIGZAGOON
	setseenmon SPECIES_WURMPLE
	msgbox Kuronia_Text_TestGiverDexNavDone, MSGBOX_DEFAULT
	release
	end

Kuronia_Text_TestGiverDexNav::
	.string "And turn the DexNav on in the menu?$"

Kuronia_Text_TestGiverDexNavDone::
	.string "Done: the pause menu shows it now.$"

@ For testing Mega Evolution (Noom, 28 Dec 2026): a second man in Littleroot Town, beside the first, who gives the eight Badges, the
@ Mega Ring, the Dynamax Band (and the flag that allows Dynamax), and a Charizard at level 50 holding Charizardite X at the head of the team (with a full team, in the first one's place).
Kuronia_EventScript_MegaGiver::
	lock
	faceplayer
	msgbox Kuronia_Text_MegaGiverAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kuronia_EventScript_MegaGiverEnd
	setflag FLAG_BADGE01_GET
	setflag FLAG_BADGE02_GET
	setflag FLAG_BADGE03_GET
	setflag FLAG_BADGE04_GET
	setflag FLAG_BADGE05_GET
	setflag FLAG_BADGE06_GET
	setflag FLAG_BADGE07_GET
	setflag FLAG_BADGE08_GET
	additem ITEM_MEGA_RING, 1
	additem ITEM_DYNAMAX_BAND, 1
	setflag B_FLAG_DYNAMAX_BATTLE      @ Dynamax is allowed in battle from now on
	callnative KuroniaTest_GiveMega
	playfanfare MUS_OBTAIN_ITEM
	msgbox Kuronia_Text_MegaGiverDone, MSGBOX_DEFAULT
	waitfanfare
Kuronia_EventScript_MegaGiverEnd::
	release
	end

Kuronia_Text_MegaGiverAsk::
	.string "I can give you the eight BADGES, a MEGA\n"
	.string "RING and a CHARIZARD with its stone.\p"
	.string "It will lead your team.\n"
	.string "Do you want them?$"

Kuronia_Text_MegaGiverDone::
	.string "Done: eight BADGES, the MEGA RING and\n"
	.string "CHARIZARD holding CHARIZARDITE X.$"
