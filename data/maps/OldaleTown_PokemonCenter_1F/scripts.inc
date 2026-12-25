OldaleTown_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OldaleTown_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

OldaleTown_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_OLDALE_TOWN
	call Common_EventScript_UpdateBrineyLocation
	end

OldaleTown_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_OLDALE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

OldaleTown_PokemonCenter_1F_EventScript_Gentleman::
	lock
	faceplayer
	goto_if_set FLAG_SYS_POKEDEX_GET, OldaleTown_PokemonCenter_1F_EventScript_GentlemanBoxes
	msgbox OldaleTown_PokemonCenter_1F_Text_BoxesWithPokedex, MSGBOX_DEFAULT
	release
	end

OldaleTown_PokemonCenter_1F_EventScript_GentlemanBoxes::
	msgbox OldaleTown_PokemonCenter_1F_Text_TrainersCanUsePC, MSGBOX_DEFAULT
	release
	end

OldaleTown_PokemonCenter_1F_EventScript_Boy::
	msgbox OldaleTown_PokemonCenter_1F_Text_PokemonCentersAreGreat, MSGBOX_NPC
	end

OldaleTown_PokemonCenter_1F_EventScript_Girl::
	lock
	faceplayer
	goto_if_set FLAG_SYS_POKEDEX_GET, OldaleTown_PokemonCenter_1F_EventScript_WirelessClubAvailable
	msgbox OldaleTown_PokemonCenter_1F_Text_WirelessClubNotAvailable, MSGBOX_DEFAULT
	release
	end

OldaleTown_PokemonCenter_1F_EventScript_WirelessClubAvailable::
	msgbox OldaleTown_PokemonCenter_1F_Text_TradedInWirelessClub, MSGBOX_DEFAULT
	release
	end

OldaleTown_PokemonCenter_1F_Text_BoxesWithPokedex:
	.string "Centers don't need a PC any more.\p"
	.string "Once PROF. BIRCH gives you a POKéDEX,\n"
	.string "you'll carry your BOXES with you.$"

OldaleTown_PokemonCenter_1F_Text_TrainersCanUsePC:
	.string "Centers don't need a PC any more.\n"
	.string "You carry yours with you!\p"
	.string "Open your menu and press SELECT\n"
	.string "to get to your POKéMON BOXES.\p"
	.string "But not in GYMS or in the LEAGUE.\n"
	.string "And only a CENTER heals POKéMON!$"

OldaleTown_PokemonCenter_1F_Text_PokemonCentersAreGreat:
	.string "POKéMON CENTERS are great!\p"
	.string "You can use their services as much\n"
	.string "as you like, and it's all for free.\l"
	.string "You never have to worry!$"

OldaleTown_PokemonCenter_1F_Text_WirelessClubNotAvailable:
	.string "There's a shop inside the CENTER now!\p"
	.string "But they say they're sold out of\n"
	.string "POKé BALLS for the moment.$"

OldaleTown_PokemonCenter_1F_Text_TradedInWirelessClub:
	.string "There's a shop inside the CENTER now!\p"
	.string "You can heal your POKéMON and stock\n"
	.string "up on POKé BALLS in one visit.$"

