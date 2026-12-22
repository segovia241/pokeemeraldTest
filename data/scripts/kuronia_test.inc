@ For looking at the battle screen (KURONIA_BATTLE_TEST in include/config/general.h):
@ a new game starts with a team and, a moment after the map appears, meets a wild Lugia.
Kuronia_EventScript_TestBattle::
	lock
	delay 90
	setwildbattle SPECIES_LUGIA, 66
	dowildbattle
	release
	end
