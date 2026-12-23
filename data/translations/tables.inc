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
	.4byte gKSaveText_Title, KTr_es_34
	.4byte gKSaveText_Location, KTr_es_35
	.4byte gKSaveText_PlayTime, KTr_es_36
	.4byte gKSaveText_LastSaved, KTr_es_37
	.4byte gKSaveText_Badges, KTr_es_38
	.4byte gKSaveText_Pokedex, KTr_es_39
	.4byte gKSaveText_Ask, KTr_es_40
	.4byte gKSaveText_Yes, KTr_es_41
	.4byte gKSaveText_No, KTr_es_42
	.4byte gKSaveText_Different, KTr_es_43
	.4byte gKSaveText_DifferentYes, KTr_es_44
	.4byte gKSaveText_DifferentNo, KTr_es_45
	.4byte gKSaveText_Saving, KTr_es_46
	.4byte gKSaveText_Saved, KTr_es_47
	.4byte gKSaveText_Failed, KTr_es_48
	.4byte gKBagText_Title, KTr_es_49
	.4byte gKBagText_Items, KTr_es_50
	.4byte gKBagText_Balls, KTr_es_51
	.4byte gKBagText_TmHm, KTr_es_52
	.4byte gKBagText_Berries, KTr_es_53
	.4byte gKBagText_KeyItems, KTr_es_54
	.4byte gKBagText_Close, KTr_es_55
	.4byte gKBagText_Move, KTr_es_56
	.4byte gKBagText_Use, KTr_es_57
	.4byte gKBagText_Give, KTr_es_58
	.4byte gKBagText_Toss, KTr_es_59
	.4byte gKBagText_Register, KTr_es_60
	.4byte gKBagText_Deselect, KTr_es_61
	.4byte gKBagText_Cancel, KTr_es_62
	.4byte gKBagText_Check, KTr_es_63
	.4byte gKBagText_Walk, KTr_es_64
	.4byte gKBagText_CheckTag, KTr_es_65
	.4byte gKBagText_Confirm, KTr_es_66
	.4byte gKBagText_Show, KTr_es_67
	.4byte gKBagText_ByName, KTr_es_68
	.4byte gKBagText_ByType, KTr_es_69
	.4byte gKBagText_ByAmount, KTr_es_70
	.4byte gKBagText_ByIndex, KTr_es_71
	.4byte gKBagText_Hm, KTr_es_72
	.4byte gText_Var1IsSelected, KTr_es_73
	.4byte gText_MoveVar1Where, KTr_es_74
	.4byte gText_TossHowManyVar1s, KTr_es_75
	.4byte gText_ConfirmTossItems, KTr_es_76
	.4byte gText_ThrewAwayVar2Var1s, KTr_es_77
	.4byte Kuronia_Text_TestGiverAsk, KTr_es_78
	.4byte Kuronia_Text_TestGiverDone, KTr_es_79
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
KTr_es_34: @ gKSaveText_Title
	.string "Guardar$"
KTr_es_35: @ gKSaveText_Location
	.string "Lugar$"
KTr_es_36: @ gKSaveText_PlayTime
	.string "Tiempo$"
KTr_es_37: @ gKSaveText_LastSaved
	.string "Guardado$"
KTr_es_38: @ gKSaveText_Badges
	.string "Medallas$"
KTr_es_39: @ gKSaveText_Pokedex
	.string "Pokédex$"
KTr_es_40: @ gKSaveText_Ask
	.string "¿Guardar tu aventura hasta aquí?$"
KTr_es_41: @ gKSaveText_Yes
	.string "Guardar tu progreso$"
KTr_es_42: @ gKSaveText_No
	.string "Volver a la aventura$"
KTr_es_43: @ gKSaveText_Different
	.string "Hay otra aventura guardada. ¿Guardar encima?$"
KTr_es_44: @ gKSaveText_DifferentYes
	.string "Guardar encima$"
KTr_es_45: @ gKSaveText_DifferentNo
	.string "Conservar la anterior$"
KTr_es_46: @ gKSaveText_Saving
	.string "Guardando… No apagues la consola.$"
KTr_es_47: @ gKSaveText_Saved
	.string "¡{PLAYER} ha guardado la aventura!$"
KTr_es_48: @ gKSaveText_Failed
	.string "No se ha podido guardar la aventura.$"
KTr_es_49: @ gKBagText_Title
	.string "Mochila$"
KTr_es_50: @ gKBagText_Items
	.string "Objetos$"
KTr_es_51: @ gKBagText_Balls
	.string "Poké Balls$"
KTr_es_52: @ gKBagText_TmHm
	.string "MT y MO$"
KTr_es_53: @ gKBagText_Berries
	.string "Bayas$"
KTr_es_54: @ gKBagText_KeyItems
	.string "Objetos clave$"
KTr_es_55: @ gKBagText_Close
	.string "Cerrar mochila$"
KTr_es_56: @ gKBagText_Move
	.string "Mover$"
KTr_es_57: @ gKBagText_Use
	.string "Usar$"
KTr_es_58: @ gKBagText_Give
	.string "Dar$"
KTr_es_59: @ gKBagText_Toss
	.string "Tirar$"
KTr_es_60: @ gKBagText_Register
	.string "Registrar$"
KTr_es_61: @ gKBagText_Deselect
	.string "Quitar registro$"
KTr_es_62: @ gKBagText_Cancel
	.string "Cancelar$"
KTr_es_63: @ gKBagText_Check
	.string "Ver$"
KTr_es_64: @ gKBagText_Walk
	.string "Caminar$"
KTr_es_65: @ gKBagText_CheckTag
	.string "Ver etiqueta$"
KTr_es_66: @ gKBagText_Confirm
	.string "Confirmar$"
KTr_es_67: @ gKBagText_Show
	.string "Mostrar$"
KTr_es_68: @ gKBagText_ByName
	.string "Nombre$"
KTr_es_69: @ gKBagText_ByType
	.string "Tipo$"
KTr_es_70: @ gKBagText_ByAmount
	.string "Cantidad$"
KTr_es_71: @ gKBagText_ByIndex
	.string "Número$"
KTr_es_72: @ gKBagText_Hm
	.string "MO{STR_VAR_1}{CLEAR 3}{STR_VAR_2}$"
KTr_es_73: @ gText_Var1IsSelected
	.string "Has elegido\n{STR_VAR_1}.$"
KTr_es_74: @ gText_MoveVar1Where
	.string "¿Adónde mover\n{STR_VAR_1}?$"
KTr_es_75: @ gText_TossHowManyVar1s
	.string "¿Cuántos tirar?\n{STR_VAR_1}$"
KTr_es_76: @ gText_ConfirmTossItems
	.string "¿Seguro que quieres\ntirar {STR_VAR_2}\n{STR_VAR_1}?$"
KTr_es_77: @ gText_ThrewAwayVar2Var1s
	.string "Has tirado {STR_VAR_2}\n{STR_VAR_1}.$"
KTr_es_78: @ Kuronia_Text_TestGiverAsk
	.string "Puedo darte un equipo y objetos para\nhacer pruebas. Tu equipo se reemplazará.\p¿Los quieres?$"
KTr_es_79: @ Kuronia_Text_TestGiverDone
	.string "Listo: seis POKéMON en varios estados\ny la mochila llena de objetos.$"

