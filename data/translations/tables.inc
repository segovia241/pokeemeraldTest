@ Written by tools/kuronia/translations.py from translations/*.txt. Do not edit: edit those and build.
@ Each table pairs an English text with its translation; tools/kuronia/sort_translations.py sorts the
@ tables by address in the finished ROM, between the marks below.

	.align 2
	.ascii "KTRTABLE"
KTr_es_Start:
	.4byte gKPauseText_Pokedex, KTr_es_0
	.4byte gKPauseText_Pokemon, KTr_es_1
	.4byte gKPauseText_Bag, KTr_es_2
	.4byte gKPauseText_PokeNav, KTr_es_3
	.4byte gKPauseText_Save, KTr_es_4
	.4byte gKPauseText_Options, KTr_es_5
	.4byte gKPauseText_Seen, KTr_es_6
	.4byte gKPauseText_InTeam, KTr_es_7
	.4byte gKPauseText_Items, KTr_es_8
	.4byte gKPauseText_Badges, KTr_es_9
	.4byte gKPauseText_Lv, KTr_es_10
	.4byte gKPauseText_Egg, KTr_es_11
	.4byte gKPauseText_Psn, KTr_es_12
	.4byte gKPauseText_Par, KTr_es_13
	.4byte gKPauseText_Slp, KTr_es_14
	.4byte gKPauseText_Frz, KTr_es_15
	.4byte gKPauseText_Brn, KTr_es_16
	.4byte gKPauseText_Fnt, KTr_es_17
	.4byte gText_ConfirmSave, KTr_es_18
	.4byte gText_AlreadySavedFile, KTr_es_19
	.4byte gText_SavingDontTurnOff, KTr_es_20
	.4byte gText_PlayerSavedGame, KTr_es_21
	.4byte gText_SavingPlayer, KTr_es_22
	.4byte gText_SavingBadges, KTr_es_23
	.4byte gText_SavingTime, KTr_es_24
	.4byte gText_YesNo, KTr_es_25
	.4byte gText_Yes, KTr_es_26
	.4byte gText_No, KTr_es_27
	.4byte LittlerootTown_Text_TownSign, KTr_es_28
	.4byte LittlerootTown_Text_ProfBirchsLab, KTr_es_29
	.4byte LittlerootTown_Text_CanUsePCToStoreItems, KTr_es_30
	.4byte LittlerootTown_Text_BirchSpendsDaysInLab, KTr_es_31
	.4byte LittlerootTown_Text_IfYouGoInGrassPokemonWillJumpOut, KTr_es_32
	.4byte LittlerootTown_Text_DangerousIfYouDontHavePokemon, KTr_es_33
KTr_es_End:
	.ascii "KTRTBEND"

	.align 2
gKuroniaTranslationTables::
	.4byte KTr_es_Start, KTr_es_End

KTr_es_0: @ gKPauseText_Pokedex
	.string "Pokédex$"
KTr_es_1: @ gKPauseText_Pokemon
	.string "Pokémon$"
KTr_es_2: @ gKPauseText_Bag
	.string "Mochila$"
KTr_es_3: @ gKPauseText_PokeNav
	.string "PokéNav$"
KTr_es_4: @ gKPauseText_Save
	.string "Guardar$"
KTr_es_5: @ gKPauseText_Options
	.string "Opciones$"
KTr_es_6: @ gKPauseText_Seen
	.string "Vistos $"
KTr_es_7: @ gKPauseText_InTeam
	.string " en equipo$"
KTr_es_8: @ gKPauseText_Items
	.string " objetos$"
KTr_es_9: @ gKPauseText_Badges
	.string " medallas$"
KTr_es_10: @ gKPauseText_Lv
	.string "Nv$"
KTr_es_11: @ gKPauseText_Egg
	.string "Huevo$"
KTr_es_12: @ gKPauseText_Psn
	.string "ENV$"
KTr_es_13: @ gKPauseText_Par
	.string "PAR$"
KTr_es_14: @ gKPauseText_Slp
	.string "DOR$"
KTr_es_15: @ gKPauseText_Frz
	.string "CON$"
KTr_es_16: @ gKPauseText_Brn
	.string "QUE$"
KTr_es_17: @ gKPauseText_Fnt
	.string "DEB$"
KTr_es_18: @ gText_ConfirmSave
	.string "¿Quieres guardar la partida?$"
KTr_es_19: @ gText_AlreadySavedFile
	.string "Ya hay una partida guardada.\n¿Quieres sobrescribirla?$"
KTr_es_20: @ gText_SavingDontTurnOff
	.string "GUARDANDO…\nNO APAGUES LA CONSOLA.$"
KTr_es_21: @ gText_PlayerSavedGame
	.string "{PLAYER} guardó la partida.$"
KTr_es_22: @ gText_SavingPlayer
	.string "JUGADOR$"
KTr_es_23: @ gText_SavingBadges
	.string "MEDALLAS$"
KTr_es_24: @ gText_SavingTime
	.string "TIEMPO$"
KTr_es_25: @ gText_YesNo
	.string "SÍ\nNO$"
KTr_es_26: @ gText_Yes
	.string "SÍ$"
KTr_es_27: @ gText_No
	.string "NO$"
KTr_es_28: @ LittlerootTown_Text_TownSign
	.string "PUEBLO RAÍZ CHICA\n“Un pueblo que no se tiñe de ningún color.”$"
KTr_es_29: @ LittlerootTown_Text_ProfBirchsLab
	.string "LABORATORIO POKéMON DEL PROF. BIRCH$"
KTr_es_30: @ LittlerootTown_Text_CanUsePCToStoreItems
	.string "Con un PC puedes guardar objetos\ny POKéMON.\p¡El poder de la ciencia es asombroso!$"
KTr_es_31: @ LittlerootTown_Text_BirchSpendsDaysInLab
	.string "El PROF. BIRCH pasa días en su LAB\nestudiando y de pronto se va al campo\la seguir investigando…\p¿Cuándo pasa el PROF. BIRCH\ntiempo en casa?$"
KTr_es_32: @ LittlerootTown_Text_IfYouGoInGrassPokemonWillJumpOut
	.string "¡Eh, eh, eh!\p¡Si sales y te metes en la hierba,\nsaltarán POKéMON salvajes!$"
KTr_es_33: @ LittlerootTown_Text_DangerousIfYouDontHavePokemon
	.string "Es peligroso si no tienes\ntu propio POKéMON.$"

