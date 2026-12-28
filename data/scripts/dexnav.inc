EventScript_StartDexNavBattle::
	lock
	playse SE_PIN
	applymovement OBJ_EVENT_ID_PLAYER Common_Movement_ExclamationMark
	waitmovement 0
	waitse
	dowildbattle	
	release
	end

EventScript_NotFoundNearby::
	msgbox DexNav_Text_NotFoundNearby, MSGBOX_SIGN
	end

EventScript_MovedTooFast::
	msgbox DexNav_Text_TryMovingSlower, MSGBOX_SIGN
	end

EventScript_PokemonGotAway::
	msgbox DexNav_Text_PokemonGotAway, MSGBOX_SIGN
	end

EventScript_LostSignal::
	msgbox DexNav_Text_LostSignal, MSGBOX_SIGN
	end

EventScript_TooDark::
	msgbox DexNav_Text_TooDark, MSGBOX_SIGN
	end

DexNav_Text_NotFoundNearby::
	.string "It couldn't be found nearby.\n"
	.string "Try looking in a different area!$"

DexNav_Text_TryMovingSlower::
	.string "The Pokémon got away!\n"
	.string "Try moving more slowly.$"

DexNav_Text_PokemonGotAway::
	.string "The Pokémon got away!$"

DexNav_Text_LostSignal::
	.string "There is no reaction.\n"
	.string "The signal was lost!$"

DexNav_Text_TooDark::
	.string "It's too dark to search\nfor a Pokémon!$"
