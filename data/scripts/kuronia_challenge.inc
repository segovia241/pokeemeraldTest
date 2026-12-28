@ Kuronia's challenge modes (src/kuronia_challenge.c): what the game says once when the last life is gone.
@ VAR_0x8004: whether the game had lives at all.
EventScript_KChallengeLastLife::
	lock
	goto_if_eq VAR_0x8004, FALSE, EventScript_KChallengeTeamFell
	msgbox gKChallengeText_LastLife, MSGBOX_DEFAULT
	release
	end

EventScript_KChallengeTeamFell::
	msgbox gKChallengeText_TeamFell, MSGBOX_DEFAULT
	release
	end
