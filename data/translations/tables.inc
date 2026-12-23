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
	.4byte gKSummaryText_Info, KTr_es_80
	.4byte gKSummaryText_Stats, KTr_es_81
	.4byte gKSummaryText_Moves, KTr_es_82
	.4byte gKSummaryText_Train, KTr_es_83
	.4byte gKSummaryText_Profile, KTr_es_84
	.4byte gKSummaryText_Number, KTr_es_85
	.4byte gKSummaryText_Species, KTr_es_86
	.4byte gKSummaryText_OT, KTr_es_87
	.4byte gKSummaryText_Item, KTr_es_88
	.4byte gKSummaryText_None, KTr_es_89
	.4byte gKSummaryText_Exp, KTr_es_90
	.4byte gKSummaryText_ToNext, KTr_es_91
	.4byte gKSummaryText_Nature, KTr_es_92
	.4byte gKSummaryText_Met, KTr_es_93
	.4byte gKSummaryText_Egg, KTr_es_94
	.4byte gKSummaryText_EggWait, KTr_es_95
	.4byte gKSummaryText_HP, KTr_es_96
	.4byte gKSummaryText_Attack, KTr_es_97
	.4byte gKSummaryText_Defense, KTr_es_98
	.4byte gKSummaryText_SpAtk, KTr_es_99
	.4byte gKSummaryText_SpDef, KTr_es_100
	.4byte gKSummaryText_Speed, KTr_es_101
	.4byte gKSummaryText_Ability, KTr_es_102
	.4byte gKSummaryText_Power, KTr_es_103
	.4byte gKSummaryText_Accuracy, KTr_es_104
	.4byte gKSummaryText_ViewStats, KTr_es_105
	.4byte gKSummaryText_Atk, KTr_es_106
	.4byte gKSummaryText_Spe, KTr_es_107
	.4byte gKSummaryText_SpD, KTr_es_108
	.4byte gKSummaryText_SpA, KTr_es_109
	.4byte gKSummaryText_HintPage, KTr_es_110
	.4byte gKSummaryText_HintMoves, KTr_es_111
	.4byte gKSummaryText_HintView, KTr_es_112
	.4byte gKSummaryText_HintBack, KTr_es_113
	.4byte gKSummaryText_HintSwap, KTr_es_114
	.4byte gKSummaryText_HintDone, KTr_es_115
	.4byte gKSummaryText_HintForget, KTr_es_116
	.4byte gKSummaryText_HintCancel, KTr_es_117
	.4byte gKSummaryText_HintCantForget, KTr_es_118
	.4byte gKOptionsText_Title, KTr_es_119
	.4byte gKOptionsText_TextSpeed, KTr_es_120
	.4byte gKOptionsText_BattleScene, KTr_es_121
	.4byte gKOptionsText_BattleStyle, KTr_es_122
	.4byte gKOptionsText_Sound, KTr_es_123
	.4byte gKOptionsText_ButtonMode, KTr_es_124
	.4byte gKOptionsText_Frame, KTr_es_125
	.4byte gKOptionsText_FontEmerald, KTr_es_126
	.4byte gKOptionsText_FontNarrow, KTr_es_127
	.4byte gKOptionsText_FontSmall, KTr_es_128
	.4byte gKOptionsText_Language, KTr_es_129
	.4byte gKOptionsText_Slow, KTr_es_130
	.4byte gKOptionsText_Mid, KTr_es_131
	.4byte gKOptionsText_Fast, KTr_es_132
	.4byte gKOptionsText_On, KTr_es_133
	.4byte gKOptionsText_Off, KTr_es_134
	.4byte gKOptionsText_Shift, KTr_es_135
	.4byte gKOptionsText_Set, KTr_es_136
	.4byte gKOptionsText_Stereo, KTr_es_137
	.4byte gKOptionsText_Type, KTr_es_138
	.4byte gKOptionsText_HelpTextSpeed, KTr_es_139
	.4byte gKOptionsText_HelpBattleScene, KTr_es_140
	.4byte gKOptionsText_HelpBattleStyle, KTr_es_141
	.4byte gKOptionsText_HelpSound, KTr_es_142
	.4byte gKOptionsText_HelpButtonMode, KTr_es_143
	.4byte gKOptionsText_HelpFrame, KTr_es_144
	.4byte gKOptionsText_HelpLanguage, KTr_es_145
	.4byte gKOptionsText_HelpCards, KTr_es_146
	.4byte gKOptionsText_Save, KTr_es_147
	.4byte gKOptionsText_Discard, KTr_es_148
	.4byte gKOptionsText_HintChange, KTr_es_149
	.4byte gKOptionsText_HintChoose, KTr_es_150
	.4byte gKOptionsText_HintBack, KTr_es_151
	.4byte gKBoxText_Party, KTr_es_152
	.4byte gKBoxText_Mode, KTr_es_153
	.4byte gKBoxText_Box, KTr_es_154
	.4byte gKBoxText_Close, KTr_es_155
	.4byte gKBoxText_OT, KTr_es_156
	.4byte Kuronia_Text_TestGiverBoxes, KTr_es_157
	.4byte gKNamingText_Player, KTr_es_158
	.4byte gKNamingText_Rival, KTr_es_159
	.4byte gKNamingText_Box, KTr_es_160
	.4byte gKNamingText_Mon, KTr_es_161
	.4byte gKNamingText_Walda, KTr_es_162
	.4byte gKNamingText_Code, KTr_es_163
	.4byte gKNamingText_Delete, KTr_es_164
	.4byte Kuronia_Text_TestGiverNickname, KTr_es_165
	.4byte Kuronia_Text_TestGiverOwnName, KTr_es_166
	.4byte gKGenderText_Prompt, KTr_es_167
	.4byte gKGenderText_ConfirmBoy, KTr_es_168
	.4byte gKGenderText_ConfirmGirl, KTr_es_169
	.4byte gKGenderText_Yes, KTr_es_170
	.4byte Kuronia_Text_TestGiverGender, KTr_es_171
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
KTr_es_80: @ gKSummaryText_Info
	.string "INFO$"
KTr_es_81: @ gKSummaryText_Stats
	.string "STATS$"
KTr_es_82: @ gKSummaryText_Moves
	.string "MOVS.$"
KTr_es_83: @ gKSummaryText_Train
	.string "ENTR.$"
KTr_es_84: @ gKSummaryText_Profile
	.string "PERFIL$"
KTr_es_85: @ gKSummaryText_Number
	.string "N.º$"
KTr_es_86: @ gKSummaryText_Species
	.string "Especie$"
KTr_es_87: @ gKSummaryText_OT
	.string "EO$"
KTr_es_88: @ gKSummaryText_Item
	.string "Objeto$"
KTr_es_89: @ gKSummaryText_None
	.string "Ninguno$"
KTr_es_90: @ gKSummaryText_Exp
	.string "Puntos Exp.$"
KTr_es_91: @ gKSummaryText_ToNext
	.string "Sig. nivel$"
KTr_es_92: @ gKSummaryText_Nature
	.string "Naturaleza {STR_VAR_1}.$"
KTr_es_93: @ gKSummaryText_Met
	.string "Hallado: Nv.{STR_VAR_1}, {STR_VAR_2}.$"
KTr_es_94: @ gKSummaryText_Egg
	.string "Un Huevo Pokémon.$"
KTr_es_95: @ gKSummaryText_EggWait
	.string "¿Qué saldrá de él?$"
KTr_es_96: @ gKSummaryText_HP
	.string "PS$"
KTr_es_97: @ gKSummaryText_Attack
	.string "Ataque$"
KTr_es_98: @ gKSummaryText_Defense
	.string "Defensa$"
KTr_es_99: @ gKSummaryText_SpAtk
	.string "At. Esp.$"
KTr_es_100: @ gKSummaryText_SpDef
	.string "Def. Esp.$"
KTr_es_101: @ gKSummaryText_Speed
	.string "Velocidad$"
KTr_es_102: @ gKSummaryText_Ability
	.string "HABILIDAD$"
KTr_es_103: @ gKSummaryText_Power
	.string "Pot.$"
KTr_es_104: @ gKSummaryText_Accuracy
	.string "Prec.$"
KTr_es_105: @ gKSummaryText_ViewStats
	.string "Stats$"
KTr_es_106: @ gKSummaryText_Atk
	.string "Atq$"
KTr_es_107: @ gKSummaryText_Spe
	.string "Vel$"
KTr_es_108: @ gKSummaryText_SpD
	.string "DfE$"
KTr_es_109: @ gKSummaryText_SpA
	.string "AtE$"
KTr_es_110: @ gKSummaryText_HintPage
	.string "Página$"
KTr_es_111: @ gKSummaryText_HintMoves
	.string "Movs.$"
KTr_es_112: @ gKSummaryText_HintView
	.string "Vista$"
KTr_es_113: @ gKSummaryText_HintBack
	.string "Atrás$"
KTr_es_114: @ gKSummaryText_HintSwap
	.string "Cambiar$"
KTr_es_115: @ gKSummaryText_HintDone
	.string "Listo$"
KTr_es_116: @ gKSummaryText_HintForget
	.string "Olvidar$"
KTr_es_117: @ gKSummaryText_HintCancel
	.string "Cancelar$"
KTr_es_118: @ gKSummaryText_HintCantForget
	.string "¡No se puede olvidar!$"
KTr_es_119: @ gKOptionsText_Title
	.string "Opciones$"
KTr_es_120: @ gKOptionsText_TextSpeed
	.string "Vel. del texto$"
KTr_es_121: @ gKOptionsText_BattleScene
	.string "Animaciones$"
KTr_es_122: @ gKOptionsText_BattleStyle
	.string "Estilo combate$"
KTr_es_123: @ gKOptionsText_Sound
	.string "Sonido$"
KTr_es_124: @ gKOptionsText_ButtonMode
	.string "Botones$"
KTr_es_125: @ gKOptionsText_Frame
	.string "Letra$"
KTr_es_126: @ gKOptionsText_FontEmerald
	.string "Clásica$"
KTr_es_127: @ gKOptionsText_FontNarrow
	.string "Estrecha$"
KTr_es_128: @ gKOptionsText_FontSmall
	.string "Pequeña$"
KTr_es_129: @ gKOptionsText_Language
	.string "Idioma$"
KTr_es_130: @ gKOptionsText_Slow
	.string "Lenta$"
KTr_es_131: @ gKOptionsText_Mid
	.string "Media$"
KTr_es_132: @ gKOptionsText_Fast
	.string "Rápida$"
KTr_es_133: @ gKOptionsText_On
	.string "Sí$"
KTr_es_134: @ gKOptionsText_Off
	.string "No$"
KTr_es_135: @ gKOptionsText_Shift
	.string "Cambio$"
KTr_es_136: @ gKOptionsText_Set
	.string "Mantener$"
KTr_es_137: @ gKOptionsText_Stereo
	.string "Estéreo$"
KTr_es_138: @ gKOptionsText_Type
	.string "Tipo {STR_VAR_1}$"
KTr_es_139: @ gKOptionsText_HelpTextSpeed
	.string "La velocidad a la que aparece el texto.$"
KTr_es_140: @ gKOptionsText_HelpBattleScene
	.string "Si los movimientos muestran su animación.$"
KTr_es_141: @ gKOptionsText_HelpBattleStyle
	.string "Cambio: cambiar de Pokémon al caer un rival.$"
KTr_es_142: @ gKOptionsText_HelpSound
	.string "Cómo se oyen la música y los sonidos.$"
KTr_es_143: @ gKOptionsText_HelpButtonMode
	.string "Qué hacen los botones L y R.$"
KTr_es_144: @ gKOptionsText_HelpFrame
	.string "El tipo de letra de los cuadros de mensaje.$"
KTr_es_145: @ gKOptionsText_HelpLanguage
	.string "El idioma de los menús.$"
KTr_es_146: @ gKOptionsText_HelpCards
	.string "¿Conservar estas opciones?$"
KTr_es_147: @ gKOptionsText_Save
	.string "Guardar cambios$"
KTr_es_148: @ gKOptionsText_Discard
	.string "Volver sin guardar$"
KTr_es_149: @ gKOptionsText_HintChange
	.string "Cambiar$"
KTr_es_150: @ gKOptionsText_HintChoose
	.string "Elegir$"
KTr_es_151: @ gKOptionsText_HintBack
	.string "Volver$"
KTr_es_152: @ gKBoxText_Party
	.string "Equipo$"
KTr_es_153: @ gKBoxText_Mode
	.string "Modo$"
KTr_es_154: @ gKBoxText_Box
	.string "Caja$"
KTr_es_155: @ gKBoxText_Close
	.string "Salir$"
KTr_es_156: @ gKBoxText_OT
	.string "EO $"
KTr_es_157: @ Kuronia_Text_TestGiverBoxes
	.string "Entonces, ¿quieres abrir las cajas\ndel PC? Pondré algunos POKéMON.$"
KTr_es_158: @ gKNamingText_Player
	.string "¿Tu nombre?$"
KTr_es_159: @ gKNamingText_Rival
	.string "¿Nombre del rival?$"
KTr_es_160: @ gKNamingText_Box
	.string "¿Nombre de la caja?$"
KTr_es_161: @ gKNamingText_Mon
	.string "¿Mote de {STR_VAR_1}?$"
KTr_es_162: @ gKNamingText_Walda
	.string "Dile las palabras.$"
KTr_es_163: @ gKNamingText_Code
	.string "Escribe el código:$"
KTr_es_164: @ gKNamingText_Delete
	.string "Borrar$"
KTr_es_165: @ Kuronia_Text_TestGiverNickname
	.string "¿Le pones un mote a tu primer POKéMON?$"
KTr_es_166: @ Kuronia_Text_TestGiverOwnName
	.string "Entonces, ¿cambias tu propio nombre?$"
KTr_es_167: @ gKGenderText_Prompt
	.string "¿Eres un chico o una chica?$"
KTr_es_168: @ gKGenderText_ConfirmBoy
	.string "Entonces, eres un chico, ¿verdad?$"
KTr_es_169: @ gKGenderText_ConfirmGirl
	.string "Entonces, eres una chica, ¿verdad?$"
KTr_es_170: @ gKGenderText_Yes
	.string "Sí$"
KTr_es_171: @ Kuronia_Text_TestGiverGender
	.string "¿Y eliges otra vez entre chico y chica?$"

