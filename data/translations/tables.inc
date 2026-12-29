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
	.4byte LittlerootTown_Text_CanUsePCToStoreItems, KTr_es_28
	.4byte LittlerootTown_Text_IfYouGoInGrassPokemonWillJumpOut, KTr_es_29
	.4byte LittlerootTown_Text_DangerousIfYouDontHavePokemon, KTr_es_30
	.4byte gKSaveText_Title, KTr_es_31
	.4byte gKSaveText_Location, KTr_es_32
	.4byte gKSaveText_PlayTime, KTr_es_33
	.4byte gKSaveText_LastSaved, KTr_es_34
	.4byte gKSaveText_Badges, KTr_es_35
	.4byte gKSaveText_Pokedex, KTr_es_36
	.4byte gKSaveText_Ask, KTr_es_37
	.4byte gKSaveText_Yes, KTr_es_38
	.4byte gKSaveText_No, KTr_es_39
	.4byte gKSaveText_Different, KTr_es_40
	.4byte gKSaveText_DifferentYes, KTr_es_41
	.4byte gKSaveText_DifferentNo, KTr_es_42
	.4byte gKSaveText_Saving, KTr_es_43
	.4byte gKSaveText_Saved, KTr_es_44
	.4byte gKSaveText_Failed, KTr_es_45
	.4byte gKBagText_Title, KTr_es_46
	.4byte gKBagText_Items, KTr_es_47
	.4byte gKBagText_Balls, KTr_es_48
	.4byte gKBagText_TmHm, KTr_es_49
	.4byte gKBagText_Berries, KTr_es_50
	.4byte gKBagText_KeyItems, KTr_es_51
	.4byte gKBagText_Close, KTr_es_52
	.4byte gKBagText_Use, KTr_es_53
	.4byte gKBagText_Give, KTr_es_54
	.4byte gKBagText_Toss, KTr_es_55
	.4byte gKBagText_Register, KTr_es_56
	.4byte gKBagText_Deselect, KTr_es_57
	.4byte gKBagText_Cancel, KTr_es_58
	.4byte gKBagText_Check, KTr_es_59
	.4byte gKBagText_Walk, KTr_es_60
	.4byte gKBagText_CheckTag, KTr_es_61
	.4byte gKBagText_Confirm, KTr_es_62
	.4byte gKBagText_Show, KTr_es_63
	.4byte gKBagText_ByName, KTr_es_64
	.4byte gKBagText_ByType, KTr_es_65
	.4byte gKBagText_ByAmount, KTr_es_66
	.4byte gKBagText_ByIndex, KTr_es_67
	.4byte gKBagText_Hm, KTr_es_68
	.4byte gText_Var1IsSelected, KTr_es_69
	.4byte gText_MoveVar1Where, KTr_es_70
	.4byte gText_TossHowManyVar1s, KTr_es_71
	.4byte gText_ConfirmTossItems, KTr_es_72
	.4byte gText_ThrewAwayVar2Var1s, KTr_es_73
	.4byte Kuronia_Text_TestGiverAsk, KTr_es_74
	.4byte Kuronia_Text_TestGiverDone, KTr_es_75
	.4byte gKSummaryText_Info, KTr_es_76
	.4byte gKSummaryText_Stats, KTr_es_77
	.4byte gKSummaryText_Moves, KTr_es_78
	.4byte gKSummaryText_Train, KTr_es_79
	.4byte gKSummaryText_Profile, KTr_es_80
	.4byte gKSummaryText_Number, KTr_es_81
	.4byte gKSummaryText_Species, KTr_es_82
	.4byte gKSummaryText_OT, KTr_es_83
	.4byte gKSummaryText_Item, KTr_es_84
	.4byte gKSummaryText_None, KTr_es_85
	.4byte gKSummaryText_Exp, KTr_es_86
	.4byte gKSummaryText_ToNext, KTr_es_87
	.4byte gKSummaryText_Nature, KTr_es_88
	.4byte gKSummaryText_Met, KTr_es_89
	.4byte gKSummaryText_MetAt, KTr_es_90
	.4byte gKSummaryText_Egg, KTr_es_91
	.4byte gKSummaryText_EggWait, KTr_es_92
	.4byte gKSummaryText_HP, KTr_es_93
	.4byte gKSummaryText_Attack, KTr_es_94
	.4byte gKSummaryText_Defense, KTr_es_95
	.4byte gKSummaryText_SpAtk, KTr_es_96
	.4byte gKSummaryText_SpDef, KTr_es_97
	.4byte gKSummaryText_Speed, KTr_es_98
	.4byte gKSummaryText_Ability, KTr_es_99
	.4byte gKSummaryText_Power, KTr_es_100
	.4byte gKSummaryText_Accuracy, KTr_es_101
	.4byte gKSummaryText_ViewStats, KTr_es_102
	.4byte gKSummaryText_Atk, KTr_es_103
	.4byte gKSummaryText_Spe, KTr_es_104
	.4byte gKSummaryText_SpD, KTr_es_105
	.4byte gKSummaryText_SpA, KTr_es_106
	.4byte gKSummaryText_HintCantForget, KTr_es_107
	.4byte gKOptionsText_Title, KTr_es_108
	.4byte gKOptionsText_TextSpeed, KTr_es_109
	.4byte gKOptionsText_BattleScene, KTr_es_110
	.4byte gKOptionsText_BattleStyle, KTr_es_111
	.4byte gKOptionsText_Sound, KTr_es_112
	.4byte gKOptionsText_ButtonMode, KTr_es_113
	.4byte gKOptionsText_Frame, KTr_es_114
	.4byte gKOptionsText_FontEmerald, KTr_es_115
	.4byte gKOptionsText_FontNarrow, KTr_es_116
	.4byte gKOptionsText_FontSmall, KTr_es_117
	.4byte gKOptionsText_Language, KTr_es_118
	.4byte gKOptionsText_Slow, KTr_es_119
	.4byte gKOptionsText_Mid, KTr_es_120
	.4byte gKOptionsText_Fast, KTr_es_121
	.4byte gKOptionsText_On, KTr_es_122
	.4byte gKOptionsText_Off, KTr_es_123
	.4byte gKOptionsText_Shift, KTr_es_124
	.4byte gKOptionsText_Set, KTr_es_125
	.4byte gKOptionsText_Stereo, KTr_es_126
	.4byte gKOptionsText_Type, KTr_es_127
	.4byte gKOptionsText_HelpTextSpeed, KTr_es_128
	.4byte gKOptionsText_HelpBattleScene, KTr_es_129
	.4byte gKOptionsText_HelpBattleStyle, KTr_es_130
	.4byte gKOptionsText_HelpSound, KTr_es_131
	.4byte gKOptionsText_HelpButtonMode, KTr_es_132
	.4byte gKOptionsText_HelpFrame, KTr_es_133
	.4byte gKOptionsText_HelpLanguage, KTr_es_134
	.4byte gKOptionsText_HelpCards, KTr_es_135
	.4byte gKOptionsText_Save, KTr_es_136
	.4byte gKOptionsText_Discard, KTr_es_137
	.4byte gKBoxText_Party, KTr_es_138
	.4byte gKBoxText_OT, KTr_es_139
	.4byte Kuronia_Text_TestGiverBoxes, KTr_es_140
	.4byte gKNamingText_Player, KTr_es_141
	.4byte gKNamingText_Rival, KTr_es_142
	.4byte gKNamingText_Box, KTr_es_143
	.4byte gKNamingText_Mon, KTr_es_144
	.4byte gKNamingText_Walda, KTr_es_145
	.4byte gKNamingText_Code, KTr_es_146
	.4byte gKNamingText_Delete, KTr_es_147
	.4byte Kuronia_Text_TestGiverNickname, KTr_es_148
	.4byte Kuronia_Text_TestGiverOwnName, KTr_es_149
	.4byte gKGenderText_Prompt, KTr_es_150
	.4byte gKGenderText_ConfirmBoy, KTr_es_151
	.4byte gKGenderText_ConfirmGirl, KTr_es_152
	.4byte gKGenderText_Yes, KTr_es_153
	.4byte Kuronia_Text_TestGiverGender, KTr_es_154
	.4byte gKKeyText_Back, KTr_es_155
	.4byte gKKeyText_Move, KTr_es_156
	.4byte gKKeyText_Mode, KTr_es_157
	.4byte gKKeyText_Party, KTr_es_158
	.4byte gKKeyText_Effects, KTr_es_159
	.4byte gKKeyText_Choose, KTr_es_160
	.4byte gKKeyText_Swap, KTr_es_161
	.4byte gKKeyText_Forget, KTr_es_162
	.4byte gKPartyText_Summary, KTr_es_163
	.4byte gKPartyText_Switch, KTr_es_164
	.4byte gKPartyText_Item, KTr_es_165
	.4byte gKPartyText_TakeItem, KTr_es_166
	.4byte gKPartyText_MoveItem, KTr_es_167
	.4byte gKPartyText_Mail, KTr_es_168
	.4byte gKPartyText_TakeMail, KTr_es_169
	.4byte gKPartyText_Read, KTr_es_170
	.4byte gKPartyText_Shift, KTr_es_171
	.4byte gKPartyText_SendOut, KTr_es_172
	.4byte gKPartyText_Enter, KTr_es_173
	.4byte gKPartyText_NoEntry, KTr_es_174
	.4byte gKPartyText_Store, KTr_es_175
	.4byte gKPartyText_Bulb, KTr_es_176
	.4byte gKPartyText_Oven, KTr_es_177
	.4byte gKPartyText_Washing, KTr_es_178
	.4byte gKPartyText_Fridge, KTr_es_179
	.4byte gKPartyText_Fan, KTr_es_180
	.4byte gKPartyText_Mower, KTr_es_181
	.4byte gKPartyText_ChangeForm, KTr_es_182
	.4byte gKPartyText_ChangeAbility, KTr_es_183
	.4byte gKPartyText_Cancel, KTr_es_184
	.4byte gKPartyText_Give, KTr_es_185
	.4byte gKPartyText_Register, KTr_es_186
	.4byte gKPartyText_Trade, KTr_es_187
	.4byte gKPartyText_Toss, KTr_es_188
	.4byte gKPartyText_NoPokemon, KTr_es_189
	.4byte gMenuText_Confirm, KTr_es_190
	.4byte gText_HP3, KTr_es_191
	.4byte gText_HP4, KTr_es_192
	.4byte gText_Attack3, KTr_es_193
	.4byte gText_Defense3, KTr_es_194
	.4byte gText_SpAtk3, KTr_es_195
	.4byte gText_SpAtk4, KTr_es_196
	.4byte gText_SpDef3, KTr_es_197
	.4byte gText_SpDef4, KTr_es_198
	.4byte gText_Speed2, KTr_es_199
	.4byte gText_WontHaveEffect, KTr_es_200
	.4byte gText_NextFusionMon, KTr_es_201
	.4byte gText_PkmnCantSwitchOut, KTr_es_202
	.4byte gText_PkmnAlreadyInBattle, KTr_es_203
	.4byte gText_PkmnAlreadySelected, KTr_es_204
	.4byte gText_PkmnHasNoEnergy, KTr_es_205
	.4byte gText_CantSwitchWithAlly, KTr_es_206
	.4byte gText_EggCantBattle, KTr_es_207
	.4byte gText_NoMoreThanVar1Pkmn, KTr_es_208
	.4byte gText_SendMailToPC, KTr_es_209
	.4byte gText_MailSentToPC, KTr_es_210
	.4byte gText_PCMailboxFull, KTr_es_211
	.4byte gText_MailMessageWillBeLost, KTr_es_212
	.4byte gText_RemoveMailBeforeItem, KTr_es_213
	.4byte gText_PkmnWasGivenItem, KTr_es_214
	.4byte gText_PkmnAlreadyHoldingItemSwitch, KTr_es_215
	.4byte gText_PkmnNotHolding, KTr_es_216
	.4byte gText_ReceivedItemFromPkmn, KTr_es_217
	.4byte gText_MailTakenFromPkmn, KTr_es_218
	.4byte gText_SwitchedPkmnItem, KTr_es_219
	.4byte gText_PkmnHoldingItemCantHoldMail, KTr_es_220
	.4byte gText_MailTransferredFromMailbox, KTr_es_221
	.4byte gText_BagFullCouldNotRemoveItem, KTr_es_222
	.4byte gText_PkmnLearnedMove3, KTr_es_223
	.4byte gText_PkmnCantLearnMove, KTr_es_224
	.4byte gText_PkmnNeedsToReplaceMove, KTr_es_225
	.4byte gText_StopLearningMove2, KTr_es_226
	.4byte gText_MoveNotLearned, KTr_es_227
	.4byte gText_WhichMoveToForget, KTr_es_228
	.4byte gText_12PoofForgotMove, KTr_es_229
	.4byte gText_PkmnAlreadyKnows, KTr_es_230
	.4byte gText_PkmnHPRestoredByVar2, KTr_es_231
	.4byte gText_PkmnCuredOfPoison, KTr_es_232
	.4byte gText_PkmnCuredOfParalysis, KTr_es_233
	.4byte gText_PkmnWokeUp2, KTr_es_234
	.4byte gText_PkmnBurnHealed, KTr_es_235
	.4byte gText_PkmnFrostbiteHealed, KTr_es_236
	.4byte gText_PkmnThawedOut, KTr_es_237
	.4byte gText_PPWasRestored, KTr_es_238
	.4byte gText_PkmnBecameHealthy, KTr_es_239
	.4byte gText_MovesPPIncreased, KTr_es_240
	.4byte gText_PkmnElevatedToLvVar2, KTr_es_241
	.4byte gText_PkmnGainedExp, KTr_es_242
	.4byte gText_PkmnGainedExpAndElevatedToLvVar3, KTr_es_243
	.4byte gText_PkmnBaseVar2StatIncreased, KTr_es_244
	.4byte gText_PkmnFriendlyBaseVar2Fell, KTr_es_245
	.4byte gText_PkmnAdoresBaseVar2Fell, KTr_es_246
	.4byte gText_PkmnFriendlyBaseVar2CantFall, KTr_es_247
	.4byte gText_PkmnSnappedOutOfConfusion, KTr_es_248
	.4byte gText_PkmnGotOverInfatuation, KTr_es_249
	.4byte gText_PkmnTransformed, KTr_es_250
	.4byte gText_ThrowAwayItem, KTr_es_251
	.4byte gText_ItemThrownAway, KTr_es_252
	.4byte gText_ChoosePokemon, KTr_es_253
	.4byte gText_ChoosePokemon2, KTr_es_254
	.4byte gText_MoveToWhere, KTr_es_255
	.4byte gText_TeachWhichPokemon, KTr_es_256
	.4byte gText_UseOnWhichPokemon, KTr_es_257
	.4byte gText_GiveToWhichPokemon, KTr_es_258
	.4byte gText_DoWhatWithPokemon, KTr_es_259
	.4byte gText_NothingToCut, KTr_es_260
	.4byte gText_CantSurfHere, KTr_es_261
	.4byte gText_AlreadySurfing, KTr_es_262
	.4byte gText_CantUseHere, KTr_es_263
	.4byte gText_RestoreWhichMove, KTr_es_264
	.4byte gText_BoostPP, KTr_es_265
	.4byte gText_DoWhatWithItem, KTr_es_266
	.4byte gText_DoWhatWithMail, KTr_es_267
	.4byte gText_NoPokemonForBattle, KTr_es_268
	.4byte gText_NotEnoughHp, KTr_es_269
	.4byte gText_PokemonAreNeeded, KTr_es_270
	.4byte gText_PokemonCantBeSame, KTr_es_271
	.4byte gText_NoIdenticalHoldItems, KTr_es_272
	.4byte gText_CurrentIsTooFast, KTr_es_273
	.4byte gText_ChoosePokemonCancel, KTr_es_274
	.4byte gText_ChoosePokemonConfirm, KTr_es_275
	.4byte gText_SendWhichMonToPC, KTr_es_276
	.4byte gText_MoveItemWhere, KTr_es_277
	.4byte gText_XsYAnd, KTr_es_278
	.4byte gText_XsYWereSwapped, KTr_es_279
	.4byte gText_EnjoyCycling, KTr_es_280
	.4byte gText_InUseAlready_PM, KTr_es_281
	.4byte gText_AlreadyHoldingOne, KTr_es_282
	.4byte gText_WhichAppliance, KTr_es_283
	.4byte gText_NoUse, KTr_es_284
	.4byte gText_Able, KTr_es_285
	.4byte gText_Able2, KTr_es_286
	.4byte gText_NotAble, KTr_es_287
	.4byte gText_Able3, KTr_es_288
	.4byte gText_NotAble2, KTr_es_289
	.4byte gText_Learned, KTr_es_290
	.4byte gText_Have, KTr_es_291
	.4byte gText_DontHave, KTr_es_292
	.4byte gText_First_PM, KTr_es_293
	.4byte gText_Second_PM, KTr_es_294
	.4byte gText_Third_PM, KTr_es_295
	.4byte gText_Fourth, KTr_es_296
	.4byte gText_Fifth, KTr_es_297
	.4byte gText_PkmnCantParticipate, KTr_es_298
	.4byte gText_CancelParticipation, KTr_es_299
	.4byte gText_CancelBattle, KTr_es_300
	.4byte gText_ReturnToWaitingRoom, KTr_es_301
	.4byte gText_CancelChallenge, KTr_es_302
	.4byte gText_EscapeFromHere, KTr_es_303
	.4byte gText_ReturnToHealingSpot, KTr_es_304
	.4byte gText_OnlyPkmnForBattle, KTr_es_305
	.4byte gText_PkmnCantBeTradedNow, KTr_es_306
	.4byte gText_PkmnCantBeTraded, KTr_es_307
	.4byte gText_EggCantBeTradedNow, KTr_es_308
	.4byte gText_OtherTrainersPkmnCantBeTraded, KTr_es_309
	.4byte gText_OtherTrainerCantAcceptPkmn, KTr_es_310
	.4byte gText_CantTradeWithTrainer, KTr_es_311
	.4byte gText_NotPkmnOtherTrainerWants, KTr_es_312
	.4byte gText_ThatIsntAnEgg, KTr_es_313
	.4byte gText_YourPartysFull, KTr_es_314
	.4byte gKBoxMsg_ExitBox, KTr_es_315
	.4byte gKBoxMsg_WhatYouDo, KTr_es_316
	.4byte gKBoxMsg_PickATheme, KTr_es_317
	.4byte gKBoxMsg_PickAWallpaper, KTr_es_318
	.4byte gKBoxMsg_JumpToWhichBox, KTr_es_319
	.4byte gKBoxMsg_DepositInWhichBox, KTr_es_320
	.4byte gKBoxMsg_WasDeposited, KTr_es_321
	.4byte gKBoxMsg_BoxIsFull, KTr_es_322
	.4byte gKBoxMsg_ReleasePoke, KTr_es_323
	.4byte gKBoxMsg_WasReleased, KTr_es_324
	.4byte gKBoxMsg_ByeBye, KTr_es_325
	.4byte gKBoxMsg_MarkPoke, KTr_es_326
	.4byte gKBoxMsg_LastPoke, KTr_es_327
	.4byte gKBoxMsg_HoldingPoke, KTr_es_328
	.4byte gKBoxMsg_WhichOneWillTake, KTr_es_329
	.4byte gKBoxMsg_CantReleaseEgg, KTr_es_330
	.4byte gKBoxMsg_CantReleaseFusedMon, KTr_es_331
	.4byte gKBoxMsg_ContinueBox, KTr_es_332
	.4byte gKBoxMsg_CameBack, KTr_es_333
	.4byte gKBoxMsg_Worried, KTr_es_334
	.4byte gKBoxMsg_PleaseRemoveMail, KTr_es_335
	.4byte gKBoxMsg_GiveToMon, KTr_es_336
	.4byte gKBoxMsg_PlacedInBag, KTr_es_337
	.4byte gKBoxMsg_BagFull, KTr_es_338
	.4byte gKBoxMsg_PutInBag, KTr_es_339
	.4byte gKBoxMsg_ItemIsHeld, KTr_es_340
	.4byte gKBoxMsg_ChangedToItem, KTr_es_341
	.4byte gKBoxMsg_CantStoreMail, KTr_es_342
	.4byte gText_PkmnIsSelected, KTr_es_343
	.4byte gKBoxMenu_Cancel, KTr_es_344
	.4byte gKBoxMenu_Store, KTr_es_345
	.4byte gKBoxMenu_Withdraw, KTr_es_346
	.4byte gKBoxMenu_Move, KTr_es_347
	.4byte gKBoxMenu_Shift, KTr_es_348
	.4byte gKBoxMenu_Place, KTr_es_349
	.4byte gKBoxMenu_Summary, KTr_es_350
	.4byte gKBoxMenu_Release, KTr_es_351
	.4byte gKBoxMenu_Mark, KTr_es_352
	.4byte gKBoxMenu_Jump, KTr_es_353
	.4byte gKBoxMenu_Wallpaper, KTr_es_354
	.4byte gKBoxMenu_Name, KTr_es_355
	.4byte gKBoxMenu_Take, KTr_es_356
	.4byte gKBoxMenu_Give, KTr_es_357
	.4byte gKBoxMenu_Switch, KTr_es_358
	.4byte gKBoxMenu_Bag, KTr_es_359
	.4byte gKBoxMenu_Info, KTr_es_360
	.4byte gKBoxMenu_Scenery1, KTr_es_361
	.4byte gKBoxMenu_Scenery2, KTr_es_362
	.4byte gKBoxMenu_Scenery3, KTr_es_363
	.4byte gKBoxMenu_Etcetera, KTr_es_364
	.4byte gKBoxMenu_Friends, KTr_es_365
	.4byte gKBoxMenu_Forest, KTr_es_366
	.4byte gKBoxMenu_City, KTr_es_367
	.4byte gKBoxMenu_Desert, KTr_es_368
	.4byte gKBoxMenu_Savanna, KTr_es_369
	.4byte gKBoxMenu_Crag, KTr_es_370
	.4byte gKBoxMenu_Volcano, KTr_es_371
	.4byte gKBoxMenu_Snow, KTr_es_372
	.4byte gKBoxMenu_Cave, KTr_es_373
	.4byte gKBoxMenu_Beach, KTr_es_374
	.4byte gKBoxMenu_Seafloor, KTr_es_375
	.4byte gKBoxMenu_River, KTr_es_376
	.4byte gKBoxMenu_Sky, KTr_es_377
	.4byte gKBoxMenu_Polkadot, KTr_es_378
	.4byte gKBoxMenu_Pokecenter, KTr_es_379
	.4byte gKBoxMenu_Machine, KTr_es_380
	.4byte gKBoxMenu_Simple, KTr_es_381
	.4byte gKBoxMenu_Select, KTr_es_382
	.4byte gText_Cancel, KTr_es_383
	.4byte gText_Cancel2, KTr_es_384
	.4byte gText_GoBackPrevMenu, KTr_es_385
	.4byte gText_WhatWouldYouLike, KTr_es_386
	.4byte gText_NoPokemon, KTr_es_387
	.4byte gText_ThatItemIsSoldOut, KTr_es_388
	.4byte gText_SoldOut, KTr_es_389
	.4byte gText_Var1IsItThatllBeVar2, KTr_es_390
	.4byte gText_YouWantedVar1ThatllBeVar2, KTr_es_391
	.4byte gText_ThankYouIllSendItHome, KTr_es_392
	.4byte gText_ThanksIllSendItHome, KTr_es_393
	.4byte gText_SpaceForVar1Full, KTr_es_394
	.4byte gText_NoItems, KTr_es_395
	.4byte gText_NoMailHere, KTr_es_396
	.4byte gText_WhatToDoWithVar1sMail, KTr_es_397
	.4byte gText_MessageWillBeLost, KTr_es_398
	.4byte gText_BagIsFull, KTr_es_399
	.4byte gText_MailToBagMessageErased, KTr_es_400
	.4byte gKPcText_WithdrawDesc, KTr_es_401
	.4byte gKPcText_DepositDesc, KTr_es_402
	.4byte gKPcText_TossDesc, KTr_es_403
	.4byte gKPcText_ItemStorage, KTr_es_404
	.4byte gKPcText_Decoration, KTr_es_405
	.4byte gKPcText_TurnOff, KTr_es_406
	.4byte gKPcText_Read, KTr_es_407
	.4byte gKPcText_MoveToBag, KTr_es_408
	.4byte gKPcText_Give, KTr_es_409
	.4byte gKPcText_WithdrawItem, KTr_es_410
	.4byte gKPcText_DepositItem, KTr_es_411
	.4byte gKPcText_TossItem, KTr_es_412
	.4byte gKPcText_Mailbox, KTr_es_413
	.4byte gKPcText_WithdrawHowManyItems, KTr_es_414
	.4byte gKPcText_WithdrawXItems, KTr_es_415
	.4byte gKPcText_NoRoomInBag, KTr_es_416
	.4byte gKPcText_TooImportantToToss, KTr_es_417
	.4byte gText_DadsAdvice, KTr_es_418
	.4byte gText_ExpShareOff, KTr_es_419
	.4byte gText_ExpShareOn, KTr_es_420
	.4byte gText_PlayerUsedVar2, KTr_es_421
	.4byte gText_RepelEffectsLingered, KTr_es_422
	.4byte gText_LureEffectsLingered, KTr_es_423
	.4byte gText_BoxFull, KTr_es_424
	.4byte gKUseText_CantDismountBike, KTr_es_425
	.4byte gKUseText_ItemFinderNearby, KTr_es_426
	.4byte gKUseText_ItemFinderOnTop, KTr_es_427
	.4byte gKUseText_ItemFinderNothing, KTr_es_428
	.4byte gKUseText_CoinCase, KTr_es_429
	.4byte gKUseText_PowderQty, KTr_es_430
	.4byte gKUseText_BootedUpTM, KTr_es_431
	.4byte gKUseText_BootedUpHM, KTr_es_432
	.4byte gKUseText_TMHMContainedVar1, KTr_es_433
	.4byte gKUseText_UsedVar2WildLured, KTr_es_434
	.4byte gKUseText_UsedVar2WildRepelled, KTr_es_435
	.4byte gKUseText_PlayedPokeFluteCatchy, KTr_es_436
	.4byte gKUseText_PlayedPokeFlute, KTr_es_437
	.4byte gKUseText_PokeFluteAwakenedMon, KTr_es_438
	.4byte gKUseText_CantThrowPokeBall_TwoMons, KTr_es_439
	.4byte gKUseText_CantThrowPokeBall_SemiInvulnerable, KTr_es_440
	.4byte gKUseText_CantThrowPokeBall_Disabled, KTr_es_441
	.4byte gText_ReturnToVar1, KTr_es_442
	.4byte gText_TheField, KTr_es_443
	.4byte gText_TheBattle, KTr_es_444
	.4byte gText_ThePokemonList, KTr_es_445
	.4byte gText_TheShop, KTr_es_446
	.4byte gText_ThePC, KTr_es_447
	.4byte gText_CantWriteMail, KTr_es_448
	.4byte gText_Var1CantBeHeld, KTr_es_449
	.4byte gText_CantBuyKeyItem, KTr_es_450
	.4byte gText_HowManyToSell, KTr_es_451
	.4byte gText_ICanPayVar1, KTr_es_452
	.4byte gText_TurnedOverVar1ForVar2, KTr_es_453
	.4byte gKItemText_Var1CantBeHeldHere, KTr_es_454
	.4byte gKItemText_DepositHowManyVar1, KTr_es_455
	.4byte gKItemText_DepositedVar2Var1s, KTr_es_456
	.4byte gKItemText_NoRoomForItems, KTr_es_457
	.4byte gKItemText_CantStoreImportantItems, KTr_es_458
	.4byte gKItemText_NothingToSort, KTr_es_459
	.4byte gKItemText_SortItemsHow, KTr_es_460
	.4byte gKItemText_ItemsSorted, KTr_es_461
	.4byte gKShopText_Title, KTr_es_462
	.4byte gKShopText_Have, KTr_es_463
	.4byte gKShopText_Exit, KTr_es_464
	.4byte gKShopText_HowMany, KTr_es_465
	.4byte gKShopText_Total, KTr_es_466
	.4byte gKShopText_SoldOut, KTr_es_467
	.4byte gKShopText_NoMoney, KTr_es_468
	.4byte gKShopText_IsSoldOut, KTr_es_469
	.4byte gKShopText_Confirm, KTr_es_470
	.4byte gKShopText_Thanks, KTr_es_471
	.4byte gKShopText_NoRoom, KTr_es_472
	.4byte gKShopText_Sent, KTr_es_473
	.4byte gKShopText_NoRoomDecor, KTr_es_474
	.4byte gKShopText_Gift, KTr_es_475
	.4byte gKStarterText_Choose, KTr_es_476
	.4byte gKStarterText_Confirm, KTr_es_477
	.4byte gKClockText_Title, KTr_es_478
	.4byte gKClockText_Hour, KTr_es_479
	.4byte gKClockText_Am, KTr_es_480
	.4byte gKClockText_Pm, KTr_es_481
	.4byte gKClockText_Morning, KTr_es_482
	.4byte gKClockText_Day, KTr_es_483
	.4byte gKClockText_Evening, KTr_es_484
	.4byte gKClockText_Night, KTr_es_485
	.4byte gKClockText_Now, KTr_es_486
	.4byte gKClockText_SetIt, KTr_es_487
	.4byte gKClockText_Done, KTr_es_488
	.4byte gKClockText_IsIt, KTr_es_489
	.4byte gKStarterText_Category1, KTr_es_490
	.4byte gKStarterText_Category2, KTr_es_491
	.4byte gKStarterText_Category3, KTr_es_492
	.4byte gKShopText_Left, KTr_es_493
	.4byte gKShopText_Free, KTr_es_494
	.4byte gKShopText_BuyIt, KTr_es_495
	.4byte gKBattle_ChooseTarget, KTr_es_496
	.4byte gKMapText_Map, KTr_es_497
	.4byte gKMapText_Fly, KTr_es_498
	.4byte gKBattle_MegaEvolve, KTr_es_499
	.4byte gKBattle_ChoosePokemon, KTr_es_500
	.4byte gKKeyText_View, KTr_es_501
	.4byte gKBattle_EffSuper, KTr_es_502
	.4byte gKBattle_EffNormal, KTr_es_503
	.4byte gKBattle_EffNotVery, KTr_es_504
	.4byte gKBattle_EffNone, KTr_es_505
	.4byte gKBattle_Lv, KTr_es_506
	.4byte LittlerootTown_Text_OurNewHomeLetsGoInside, KTr_es_507
	.4byte LittlerootTown_Text_WaitPlayer, KTr_es_508
	.4byte LittlerootTown_Text_WearTheseRunningShoes, KTr_es_509
	.4byte LittlerootTown_Text_SwitchShoesWithRunningShoes, KTr_es_510
	.4byte LittlerootTown_Text_ExplainRunningShoes, KTr_es_511
	.4byte LittlerootTown_Text_ComeHomeIfAnythingHappens, KTr_es_512
	.4byte LittlerootTown_Text_BirchSpendsDaysInLab, KTr_es_513
	.4byte LittlerootTown_Text_CanYouGoSeeWhatsHappening, KTr_es_514
	.4byte LittlerootTown_Text_YouSavedBirch, KTr_es_515
	.4byte LittlerootTown_Text_GoodLuckCatchingPokemon, KTr_es_516
	.4byte LittlerootTown_Text_TownSign, KTr_es_517
	.4byte LittlerootTown_Text_ProfBirchsLab, KTr_es_518
	.4byte LittlerootTown_Text_PlayersHouse, KTr_es_519
	.4byte LittlerootTown_Text_ProfBirchsHouse, KTr_es_520
	.4byte LittlerootTown_Text_BirchSomethingToShowYouAtLab, KTr_es_521
	.4byte LittlerootTown_Text_Lotad, KTr_es_522
	.4byte LittlerootTown_Text_Surskit, KTr_es_523
	.4byte LittlerootTown_Text_Taillow, KTr_es_524
	.4byte LittlerootTown_Text_Skitty, KTr_es_525
	.4byte LittlerootTown_Text_Zigzagoon, KTr_es_526
	.4byte LittlerootTown_Text_Beautifly, KTr_es_527
	.4byte InsideOfTruck_Text_BoxPrintedWithMonLogo, KTr_es_528
	.4byte Route101_Text_HelpMe, KTr_es_529
	.4byte Route101_Text_PleaseHelp, KTr_es_530
	.4byte Route101_Text_DontLeaveMe, KTr_es_531
	.4byte Route101_Text_YouSavedMe, KTr_es_532
	.4byte Route101_Text_TakeTiredPokemonToPokeCenter, KTr_es_533
	.4byte Route101_Text_WildPokemonInTallGrass, KTr_es_534
	.4byte Route101_Text_RouteSign, KTr_es_535
	.4byte Route101_Text_Taillow, KTr_es_536
	.4byte Route101_Text_Wurmple, KTr_es_537
	.4byte Route101_Text_Lotad, KTr_es_538
	.4byte Route101_Text_Zigzagoon, KTr_es_539
	.4byte Route101_Text_Poochyena, KTr_es_540
	.4byte Route101_Text_TipsSign, KTr_es_541
	.4byte OldaleTown_Text_Zigzagoon, KTr_es_542
	.4byte OldaleTown_Text_Taillow, KTr_es_543
	.4byte OldaleTown_Text_Skitty, KTr_es_544
	.4byte OldaleTown_Text_SavingMyProgress, KTr_es_545
	.4byte OldaleTown_Text_IWorkAtPokemonMart, KTr_es_546
	.4byte OldaleTown_Text_ThisIsAPokemonMart, KTr_es_547
	.4byte OldaleTown_Text_PotionExplanation, KTr_es_548
	.4byte OldaleTown_Text_WaitDontComeInHere, KTr_es_549
	.4byte OldaleTown_Text_DiscoveredFootprints, KTr_es_550
	.4byte OldaleTown_Text_FinishedSketchingFootprints, KTr_es_551
	.4byte OldaleTown_Text_MayLetsGoBack, KTr_es_552
	.4byte OldaleTown_Text_BrendanLetsGoBack, KTr_es_553
	.4byte OldaleTown_Text_TownSign, KTr_es_554
	.4byte OldaleTown_House1_Text_LeftPokemonGoesOutFirst, KTr_es_555
	.4byte OldaleTown_House2_Text_PokemonLevelUp, KTr_es_556
	.4byte OldaleTown_House2_Text_YoullGoFurtherWithStrongPokemon, KTr_es_557
	.4byte OldaleTown_PokemonCenter_1F_Text_TrainersCanUsePC, KTr_es_558
	.4byte OldaleTown_PokemonCenter_1F_Text_BoxesWithPokedex, KTr_es_559
	.4byte OldaleTown_PokemonCenter_1F_Text_PokemonCentersAreGreat, KTr_es_560
	.4byte OldaleTown_PokemonCenter_1F_Text_WirelessClubNotAvailable, KTr_es_561
	.4byte OldaleTown_PokemonCenter_1F_Text_TradedInWirelessClub, KTr_es_562
	.4byte OldaleTown_Mart_Text_PokeBallsAreSoldOut, KTr_es_563
	.4byte OldaleTown_Mart_Text_ImGoingToBuyPokeBalls, KTr_es_564
	.4byte OldaleTown_Mart_Text_RestoreHPWithPotion, KTr_es_565
	.4byte PlayersHouse_1F_Text_IsntItNiceInHere, KTr_es_566
	.4byte PlayersHouse_1F_Text_MoversPokemonGoSetClock, KTr_es_567
	.4byte PlayersHouse_1F_Text_ArentYouInterestedInRoom, KTr_es_568
	.4byte PlayersHouse_1F_Text_GoSetTheClock, KTr_es_569
	.4byte PlayersHouse_1F_Text_OhComeQuickly, KTr_es_570
	.4byte PlayersHouse_1F_Text_MaybeDadWillBeOn, KTr_es_571
	.4byte PlayersHouse_1F_Text_ItsOverWeMissedHim, KTr_es_572
	.4byte PlayersHouse_1F_Text_GoIntroduceYourselfNextDoor, KTr_es_573
	.4byte PlayersHouse_1F_Text_SeeYouHoney, KTr_es_574
	.4byte PlayersHouse_1F_Text_DidYouMeetProfBirch, KTr_es_575
	.4byte PlayersHouse_1F_Text_YouShouldRestABit, KTr_es_576
	.4byte PlayersHouse_1F_Text_TakeCareHoney, KTr_es_577
	.4byte PlayersHouse_1F_Text_GotDadsBadgeHeresSomethingFromMom, KTr_es_578
	.4byte PlayersHouse_1F_Text_DontPushYourselfTooHard, KTr_es_579
	.4byte PlayersHouse_1F_Text_IsThatAPokenav, KTr_es_580
	.4byte PlayersHouse_1F_Text_RegisteredMom, KTr_es_581
	.4byte PlayersHouse_1F_Text_Vigoroth1, KTr_es_582
	.4byte PlayersHouse_1F_Text_Vigoroth2, KTr_es_583
	.4byte PlayersHouse_1F_Text_ReportFromPetalburgGym, KTr_es_584
	.4byte PlayersHouse_1F_Text_TheresAMovieOnTV, KTr_es_585
	.4byte PlayersHouse_1F_Text_RunningShoesManual, KTr_es_586
	.4byte PlayersHouse_1F_Text_TicketFromBrineyCameForYou, KTr_es_587
	.4byte PlayersHouse_1F_Text_PortsInSlateportLilycove, KTr_es_588
	.4byte PlayersHouse_1F_Text_BetterGetBackToGym, KTr_es_589
	.4byte PlayersHouse_1F_Text_DadShouldStayLonger, KTr_es_590
	.4byte PlayersHouse_1F_Text_IsThatABreakingStory, KTr_es_591
	.4byte PlayersHouse_1F_Text_LatiEmergencyNewsFlash, KTr_es_592
	.4byte PlayersHouse_1F_Text_WhatColorDidTheySay, KTr_es_593
	.4byte PlayersHouse_1F_Text_StillUnknownPokemon, KTr_es_594
	.4byte PlayersHouse_2F_Text_ClockIsStopped, KTr_es_595
	.4byte PlayersHouse_2F_Text_HowDoYouLikeYourRoom, KTr_es_596
	.4byte PlayersHouse_2F_Text_Notebook, KTr_es_597
	.4byte Common_Text_LookCloserAtMap, KTr_es_598
	.4byte PlayersHouse_2F_Text_ItsAGameCube, KTr_es_599
	.4byte RivalsHouse_1F_Text_OhYoureTheNewNeighbor, KTr_es_600
	.4byte RivalsHouse_1F_Text_LikeChildLikeFather, KTr_es_601
	.4byte RivalsHouse_1F_Text_TooBusyToNoticeVisit, KTr_es_602
	.4byte RivalsHouse_1F_Text_WentOutToRoute103, KTr_es_603
	.4byte RivalsHouse_1F_Text_ShouldGoHomeEverySoOften, KTr_es_604
	.4byte RivalsHouse_1F_Text_MayWhoAreYou, KTr_es_605
	.4byte RivalsHouse_1F_Text_BrendanWhoAreYou, KTr_es_606
	.4byte RivalsHouse_1F_Text_DoYouHavePokemon, KTr_es_607
	.4byte RivalsHouse_2F_Text_MayWhoAreYou, KTr_es_608
	.4byte RivalsHouse_2F_Text_MayGettingReady, KTr_es_609
	.4byte RivalsHouse_2F_Text_BrendanWhoAreYou, KTr_es_610
	.4byte RivalsHouse_2F_Text_BrendanGettingReady, KTr_es_611
	.4byte RivalsHouse_2F_Text_ItsRivalsPokeBall, KTr_es_612
	.4byte RivalsHouse_2F_Text_MayJustCheckingMyPokedex, KTr_es_613
	.4byte RivalsHouse_2F_Text_MayWhereShouldIGoNext, KTr_es_614
	.4byte RivalsHouse_2F_Text_BrendanJustCheckingMyPokedex, KTr_es_615
	.4byte RivalsHouse_2F_Text_BrendanWhereShouldIGoNext, KTr_es_616
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BirchAwayOnFieldwork, KTr_es_617
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BirchIsntOneForDeskWork, KTr_es_618
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BirchEnjoysRivalsHelpToo, KTr_es_619
	.4byte LittlerootTown_ProfessorBirchsLab_Text_LikeYouToHavePokemon, KTr_es_620
	.4byte LittlerootTown_ProfessorBirchsLab_Text_WhyNotGiveNicknameToMon, KTr_es_621
	.4byte LittlerootTown_ProfessorBirchsLab_Text_MightBeGoodIdeaToGoSeeRival, KTr_es_622
	.4byte LittlerootTown_ProfessorBirchsLab_Text_GetRivalToTeachYou, KTr_es_623
	.4byte LittlerootTown_ProfessorBirchsLab_Text_DontBeThatWay, KTr_es_624
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BirchRivalGoneHome, KTr_es_625
	.4byte LittlerootTown_ProfessorBirchsLab_Text_HeardYouBeatRivalTakePokedex, KTr_es_626
	.4byte LittlerootTown_ProfessorBirchsLab_Text_ReceivedPokedex, KTr_es_627
	.4byte LittlerootTown_ProfessorBirchsLab_Text_ExplainPokedex, KTr_es_628
	.4byte LittlerootTown_ProfessorBirchsLab_Text_CountlessPokemonAwait, KTr_es_629
	.4byte LittlerootTown_ProfessorBirchsLab_Text_MayGotPokedexTooTakeThese, KTr_es_630
	.4byte LittlerootTown_ProfessorBirchsLab_Text_CatchCutePokemonWithPokeBalls, KTr_es_631
	.4byte LittlerootTown_ProfessorBirchsLab_Text_OhYourBagsFull, KTr_es_632
	.4byte LittlerootTown_ProfessorBirchsLab_Text_MayWhereShouldIGoNext, KTr_es_633
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BrendanGotPokedexTooTakeThese, KTr_es_634
	.4byte LittlerootTown_ProfessorBirchsLab_Text_CatchCoolPokemonWithPokeBalls, KTr_es_635
	.4byte LittlerootTown_ProfessorBirchsLab_Text_HeyYourBagsFull, KTr_es_636
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BrendanWhereShouldIGoNext, KTr_es_637
	.4byte LittlerootTown_ProfessorBirchsLab_Text_SeriousLookingMachine, KTr_es_638
	.4byte LittlerootTown_ProfessorBirchsLab_Text_PCUsedForResearch, KTr_es_639
	.4byte LittlerootTown_ProfessorBirchsLab_Text_CrammedWithBooksOnPokemon, KTr_es_640
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BookTooHardToRead, KTr_es_641
	.4byte LittlerootTown_ProfessorBirchsLab_Text_OtherRegionsUpgradeToNational, KTr_es_642
	.4byte LittlerootTown_ProfessorBirchsLab_Text_MayUpgradeSoCool, KTr_es_643
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BrendanYouCanThankMe, KTr_es_644
	.4byte LittlerootTown_ProfessorBirchsLab_Text_OkayAllDone, KTr_es_645
	.4byte LittlerootTown_ProfessorBirchsLab_Text_PokedexUpgradedToNational, KTr_es_646
	.4byte LittlerootTown_ProfessorBirchsLab_Text_GrassyPatchWaiting2, KTr_es_647
	.4byte LittlerootTown_ProfessorBirchsLab_Text_MayTakeBreakFromFieldwork, KTr_es_648
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BrendanTakeBreakFromFieldwork, KTr_es_649
	.4byte LittlerootTown_ProfessorBirchsLab_Text_CompletedDexChoosePokemon, KTr_es_650
	.4byte LittlerootTown_ProfessorBirchsLab_Text_CanHaveAnyOneOfRarePokemon, KTr_es_651
	.4byte LittlerootTown_ProfessorBirchsLab_Text_YoullTakeCyndaquil, KTr_es_652
	.4byte LittlerootTown_ProfessorBirchsLab_Text_YoullTakeTotodile, KTr_es_653
	.4byte LittlerootTown_ProfessorBirchsLab_Text_YoullTakeChikorita, KTr_es_654
	.4byte LittlerootTown_ProfessorBirchsLab_Text_TakeYourTimeAllInvaluable, KTr_es_655
	.4byte LittlerootTown_ProfessorBirchsLab_Text_PickedFinePokemon, KTr_es_656
	.4byte LittlerootTown_ProfessorBirchsLab_Text_ReceivedJohtoStarter, KTr_es_657
	.4byte LittlerootTown_ProfessorBirchsLab_Text_NicknameJohtoStarter, KTr_es_658
	.4byte LittlerootTown_ProfessorBirchsLab_Text_GrassyPatchWaiting, KTr_es_659
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BetterLeaveOthersAlone, KTr_es_660
	.4byte LittlerootTown_ProfessorBirchsLab_Text_DontHaveAnyRoomForPokemon, KTr_es_661
	.4byte LittlerootTown_ProfessorBirchsLab_Text_MayWhatNextImStayingHere, KTr_es_662
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BrendanPreferCollectingSlowly, KTr_es_663
	.4byte LittlerootTown_ProfessorBirchsLab_Text_MayHaveYouGoneToBattleFrontier, KTr_es_664
	.4byte LittlerootTown_ProfessorBirchsLab_Text_BrendanHaveYouGoneToBattleFrontier, KTr_es_665
	.4byte LittlerootTown_ProfessorBirchsLab_Text_ScottAboardSSTidalCall, KTr_es_666
	.4byte gText_PlayerHouseBootPC, KTr_es_667
	.4byte gText_PokemonTrainerSchoolEmail, KTr_es_668
	.4byte MatchCall_Text_BirchRegisterCall, KTr_es_669
	.4byte MatchCall_Text_RegisteredBirch, KTr_es_670
	.4byte gText_NicknameThisPokemon, KTr_es_671
	.4byte gText_TooBadBagIsFull, KTr_es_672
	.4byte gText_HowMayIServeYou, KTr_es_673
	.4byte gText_PleaseComeAgain, KTr_es_674
	.4byte gText_PokemartSign, KTr_es_675
	.4byte gText_PokemonCenterSign, KTr_es_676
	.4byte Route102_Text_RouteSignPetalburg, KTr_es_677
	.4byte gText_WouldYouLikeToRestYourPkmn, KTr_es_678
	.4byte gText_WelcomeCutShort, KTr_es_679
	.4byte gText_IllTakeYourPkmn, KTr_es_680
	.4byte gText_IllTakeYourPkmn2, KTr_es_681
	.4byte gText_RestoredPkmnToFullHealth, KTr_es_682
	.4byte gText_ThankYouForWaiting, KTr_es_683
	.4byte gText_WeHopeToSeeYouAgain, KTr_es_684
	.4byte gText_WeHopeToSeeYouAgain2, KTr_es_685
	.4byte gText_YouWantTheUsual, KTr_es_686
	.4byte gText_PokerusExplanation, KTr_es_687
	.4byte gText_ObtainedTheItem, KTr_es_688
	.4byte gText_ObtainedTheItems, KTr_es_689
	.4byte gText_PutItemInPocket, KTr_es_690
	.4byte gText_PlayerPutItemInBag, KTr_es_691
	.4byte gText_BirchInTrouble, KTr_es_692
	.4byte gText_ExpandedPlaceholder_Brendan, KTr_es_693
	.4byte gText_ExpandedPlaceholder_May, KTr_es_694
	.4byte gKMapName_LittlerootTown, KTr_es_695
	.4byte gKMapName_Route101, KTr_es_696
	.4byte gKMapName_OldaleTown, KTr_es_697
	.4byte gKText_RivalDaughter, KTr_es_698
	.4byte gKText_RivalSon, KTr_es_699
	.4byte gText_NoticesGoldCard, KTr_es_700
	.4byte Text_BootUpPC, KTr_es_701
	.4byte gText_WhichPCShouldBeAccessed, KTr_es_702
	.4byte gText_AccessedSomeonesPC, KTr_es_703
	.4byte gText_StorageSystemOpened, KTr_es_704
	.4byte gText_AccessedPlayersPC, KTr_es_705
	.4byte gText_AccessedLanettesPC, KTr_es_706
	.4byte gText_SomeonesPC, KTr_es_707
	.4byte gText_LanettesPC, KTr_es_708
	.4byte gText_PlayersPC, KTr_es_709
	.4byte gText_HallOfFame, KTr_es_710
	.4byte gText_LogOff, KTr_es_711
	.4byte Text_PictureBookShelf, KTr_es_712
	.4byte Text_BookShelf, KTr_es_713
	.4byte Text_PokemonCenterBookShelf, KTr_es_714
	.4byte Text_EmptyTrashCan, KTr_es_715
	.4byte Text_ShopShelf, KTr_es_716
	.4byte gText_ShopBuy, KTr_es_717
	.4byte gText_ShopSell, KTr_es_718
	.4byte gText_ShopQuit, KTr_es_719
	.4byte gText_InBagVar1, KTr_es_720
	.4byte gText_QuitShopping, KTr_es_721
	.4byte gText_Var1CertainlyHowMany, KTr_es_722
	.4byte gText_Var1CertainlyHowMany2, KTr_es_723
	.4byte gText_Var1AndYouWantedVar2, KTr_es_724
	.4byte gText_HereYouGoThankYou, KTr_es_725
	.4byte gText_YouDontHaveMoney, KTr_es_726
	.4byte gText_NoMoreRoomForThis, KTr_es_727
	.4byte gText_AnythingElseICanHelp, KTr_es_728
	.4byte gText_CanIHelpWithAnythingElse, KTr_es_729
	.4byte gText_ThrowInPremierBall, KTr_es_730
	.4byte gText_ThrowInPremierBalls, KTr_es_731
	.4byte Route103_Text_MayRoute103Pokemon, KTr_es_732
	.4byte Route103_Text_MayLetsBattle, KTr_es_733
	.4byte Route103_Text_MayDefeated, KTr_es_734
	.4byte Route103_Text_MayTimeToHeadBack, KTr_es_735
	.4byte Route103_Text_BrendanRoute103Pokemon, KTr_es_736
	.4byte Route103_Text_BrendanLetsBattle, KTr_es_737
	.4byte Route103_Text_BrendanDefeated, KTr_es_738
	.4byte Route103_Text_BrendanTimeToHeadBack, KTr_es_739
	.4byte Route103_Text_ShouldHaveBroughtPotion, KTr_es_740
	.4byte Route103_Text_ShortcutToOldale, KTr_es_741
	.4byte Route103_Text_RouteSign, KTr_es_742
	.4byte Route103_Text_Taillow, KTr_es_743
	.4byte Route103_Text_Zigzagoon, KTr_es_744
	.4byte Route103_Text_Wingull, KTr_es_745
	.4byte Route103_Text_Poochyena, KTr_es_746
	.4byte Route103_Text_Tentacool, KTr_es_747
	.4byte Route103_Text_DaisyIntro, KTr_es_748
	.4byte Route103_Text_DaisyDefeated, KTr_es_749
	.4byte Route103_Text_DaisyPostBattle, KTr_es_750
	.4byte Route103_Text_AmyIntro, KTr_es_751
	.4byte Route103_Text_AmyDefeated, KTr_es_752
	.4byte Route103_Text_AmyPostBattle, KTr_es_753
	.4byte Route103_Text_AmyNotEnoughPokemon, KTr_es_754
	.4byte Route103_Text_LivIntro, KTr_es_755
	.4byte Route103_Text_LivDefeated, KTr_es_756
	.4byte Route103_Text_LivPostBattle, KTr_es_757
	.4byte Route103_Text_AmyLivRegister, KTr_es_758
	.4byte Route103_Text_LivNotEnoughPokemon, KTr_es_759
	.4byte Route103_Text_AmyRematchIntro, KTr_es_760
	.4byte Route103_Text_AmyRematchDefeated, KTr_es_761
	.4byte Route103_Text_AmyRematchPostBattle, KTr_es_762
	.4byte Route103_Text_AmyRematchNotEnoughPokemon, KTr_es_763
	.4byte Route103_Text_LivRematchIntro, KTr_es_764
	.4byte Route103_Text_LivRematchDefeated, KTr_es_765
	.4byte Route103_Text_LivRematchPostBattle, KTr_es_766
	.4byte Route103_Text_LivRematchNotEnoughPokemon, KTr_es_767
	.4byte Route103_Text_AndrewIntro, KTr_es_768
	.4byte Route103_Text_AndrewDefeated, KTr_es_769
	.4byte Route103_Text_AndrewPostBattle, KTr_es_770
	.4byte Route103_Text_MiguelIntro, KTr_es_771
	.4byte Route103_Text_MiguelDefeated, KTr_es_772
	.4byte Route103_Text_MiguelPostBattle, KTr_es_773
	.4byte Route103_Text_MiguelRegister, KTr_es_774
	.4byte Route103_Text_MiguelRematchIntro, KTr_es_775
	.4byte Route103_Text_MiguelRematchDefeated, KTr_es_776
	.4byte Route103_Text_MiguelRematchPostBattle, KTr_es_777
	.4byte Route103_Text_PeteIntro, KTr_es_778
	.4byte Route103_Text_PeteDefeated, KTr_es_779
	.4byte Route103_Text_PetePostBattle, KTr_es_780
	.4byte Route103_Text_IsabelleIntro, KTr_es_781
	.4byte Route103_Text_IsabelleDefeated, KTr_es_782
	.4byte Route103_Text_IsabellePostBattle, KTr_es_783
	.4byte Route103_Text_RhettIntro, KTr_es_784
	.4byte Route103_Text_RhettDefeated, KTr_es_785
	.4byte Route103_Text_RhettPostBattle, KTr_es_786
	.4byte Route103_Text_MarcosIntro, KTr_es_787
	.4byte Route103_Text_MarcosDefeated, KTr_es_788
	.4byte Route103_Text_MarcosPostBattle, KTr_es_789
	.4byte Route102_Text_CalvinIntro, KTr_es_790
	.4byte Route102_Text_CalvinDefeated, KTr_es_791
	.4byte Route102_Text_CalvinPostBattle, KTr_es_792
	.4byte Route102_Text_CalvinRegister, KTr_es_793
	.4byte Route102_Text_CalvinRegisterShort, KTr_es_794
	.4byte Route102_Text_CalvinRematchIntro, KTr_es_795
	.4byte Route102_Text_CalvinRematchDefeated, KTr_es_796
	.4byte Route102_Text_CalvinRematchPostBattle, KTr_es_797
	.4byte Route102_Text_AllenIntro, KTr_es_798
	.4byte Route102_Text_AllenDefeated, KTr_es_799
	.4byte Route102_Text_AllenPostBattle, KTr_es_800
	.4byte Route102_Text_RickIntro, KTr_es_801
	.4byte Route102_Text_RickDefeated, KTr_es_802
	.4byte Route102_Text_RickPostBattle, KTr_es_803
	.4byte Route102_Text_TianaIntro, KTr_es_804
	.4byte Route102_Text_TianaDefeated, KTr_es_805
	.4byte Route102_Text_TianaPostBattle, KTr_es_806
	.4byte Route102_Text_WatchMeCatchPokemon, KTr_es_807
	.4byte Route102_Text_WallyIDidIt, KTr_es_808
	.4byte Route102_Text_LetsGoBack, KTr_es_809
	.4byte Route102_Text_ImNotVeryTall, KTr_es_810
	.4byte Route102_Text_CatchWholeBunchOfPokemon, KTr_es_811
	.4byte Route102_Text_RouteSignOldale, KTr_es_812
	.4byte Route102_Text_Surskit, KTr_es_813
	.4byte Route102_Text_Lotad, KTr_es_814
	.4byte Route102_Text_Zigzagoon, KTr_es_815
	.4byte Route102_Text_Taillow, KTr_es_816
	.4byte Route102_Text_Wurmple, KTr_es_817
	.4byte Route102_Text_Poochyena, KTr_es_818
	.4byte gKMapText_AreaUnknown, KTr_es_819
	.4byte gKDexText_Seen, KTr_es_820
	.4byte gKDexText_Caught, KTr_es_821
	.4byte gKDexText_NoData, KTr_es_822
	.4byte gKDexText_Menu, KTr_es_823
	.4byte gKDexText_Search, KTr_es_824
	.4byte gKDexText_BackToList, KTr_es_825
	.4byte gKDexText_ListTop, KTr_es_826
	.4byte gKDexText_ListBottom, KTr_es_827
	.4byte gKDexText_BackToDex, KTr_es_828
	.4byte gKDexText_Close, KTr_es_829
	.4byte gKPageText_Height, KTr_es_830
	.4byte gKPageText_Weight, KTr_es_831
	.4byte gKPageText_Next, KTr_es_832
	.4byte gKPageText_NewEntry, KTr_es_833
	.4byte gKPageText_BaseStats, KTr_es_834
	.4byte gKPageText_Abilities, KTr_es_835
	.4byte gKPageText_Hidden, KTr_es_836
	.4byte gKPageText_Breeding, KTr_es_837
	.4byte gKPageText_BreedingKey, KTr_es_838
	.4byte gKPageText_Moves, KTr_es_839
	.4byte gKPageText_Gender, KTr_es_840
	.4byte gKPageText_Genderless, KTr_es_841
	.4byte gKPageText_EggGroup, KTr_es_842
	.4byte gKPageText_Steps, KTr_es_843
	.4byte gKPageText_Catch, KTr_es_844
	.4byte gKPageText_Growth, KTr_es_845
	.4byte gKPageText_BaseExp, KTr_es_846
	.4byte gKPageText_Friendship, KTr_es_847
	.4byte gKPageText_Effort, KTr_es_848
	.4byte gKPageText_Items, KTr_es_849
	.4byte gKPageText_None, KTr_es_850
	.4byte gKPageText_Catch0, KTr_es_851
	.4byte gKPageText_Catch1, KTr_es_852
	.4byte gKPageText_Catch2, KTr_es_853
	.4byte gKPageText_Catch3, KTr_es_854
	.4byte gKPageText_Catch4, KTr_es_855
	.4byte gKPageText_Catch5, KTr_es_856
	.4byte gKPageText_Growth0, KTr_es_857
	.4byte gKPageText_Growth1, KTr_es_858
	.4byte gKPageText_Growth2, KTr_es_859
	.4byte gKPageText_Growth3, KTr_es_860
	.4byte gKPageText_Growth4, KTr_es_861
	.4byte gKPageText_Growth5, KTr_es_862
	.4byte gKPageText_Egg1, KTr_es_863
	.4byte gKPageText_Egg2, KTr_es_864
	.4byte gKPageText_Egg3, KTr_es_865
	.4byte gKPageText_Egg4, KTr_es_866
	.4byte gKPageText_Egg5, KTr_es_867
	.4byte gKPageText_Egg6, KTr_es_868
	.4byte gKPageText_Egg7, KTr_es_869
	.4byte gKPageText_Egg8, KTr_es_870
	.4byte gKPageText_Egg9, KTr_es_871
	.4byte gKPageText_Egg10, KTr_es_872
	.4byte gKPageText_Egg11, KTr_es_873
	.4byte gKPageText_Egg12, KTr_es_874
	.4byte gKPageText_Egg14, KTr_es_875
	.4byte gKPageText_Power, KTr_es_876
	.4byte gKPageText_Accuracy, KTr_es_877
	.4byte gKPageText_Physical, KTr_es_878
	.4byte gKPageText_Special, KTr_es_879
	.4byte gKPageText_Status, KTr_es_880
	.4byte gKPageText_Cool, KTr_es_881
	.4byte gKPageText_Beauty, KTr_es_882
	.4byte gKPageText_Cute, KTr_es_883
	.4byte gKPageText_Smart, KTr_es_884
	.4byte gKPageText_Tough, KTr_es_885
	.4byte gKPageText_HowEgg, KTr_es_886
	.4byte gKPageText_HowTM, KTr_es_887
	.4byte gKPageText_HowHM, KTr_es_888
	.4byte gKPageText_HowLevel, KTr_es_889
	.4byte gKPageText_AtLevel, KTr_es_890
	.4byte gKPageText_LevelUp, KTr_es_891
	.4byte gKPageText_OnLevelUp, KTr_es_892
	.4byte gKPageText_WithFriendship, KTr_es_893
	.4byte gKPageText_Stone, KTr_es_894
	.4byte gKPageText_Item, KTr_es_895
	.4byte gKPageText_With, KTr_es_896
	.4byte gKPageText_Trade, KTr_es_897
	.4byte gKPageText_ByTrade, KTr_es_898
	.4byte gKPageText_SpecialWay, KTr_es_899
	.4byte gKPageText_ByDay, KTr_es_900
	.4byte gKPageText_AtNight, KTr_es_901
	.4byte gKPageText_Forms, KTr_es_902
	.4byte gKPageText_FormOther, KTr_es_903
	.4byte gKPageText_Cry, KTr_es_904
	.4byte gKPageText_Volume, KTr_es_905
	.4byte gKPageText_Listen, KTr_es_906
	.4byte gKSearchText_Sort, KTr_es_907
	.4byte gKSearchText_Accept, KTr_es_908
	.4byte gKSearchText_Name, KTr_es_909
	.4byte gKSearchText_Type1, KTr_es_910
	.4byte gKSearchText_Type2, KTr_es_911
	.4byte gKSearchText_Order, KTr_es_912
	.4byte gKSearchText_Mode, KTr_es_913
	.4byte gKSearchText_Any, KTr_es_914
	.4byte gKSearchText_Red, KTr_es_915
	.4byte gKSearchText_Blue, KTr_es_916
	.4byte gKSearchText_Yellow, KTr_es_917
	.4byte gKSearchText_Green, KTr_es_918
	.4byte gKSearchText_Black, KTr_es_919
	.4byte gKSearchText_Brown, KTr_es_920
	.4byte gKSearchText_Purple, KTr_es_921
	.4byte gKSearchText_Gray, KTr_es_922
	.4byte gKSearchText_White, KTr_es_923
	.4byte gKSearchText_Pink, KTr_es_924
	.4byte gKSearchText_Numerical, KTr_es_925
	.4byte gKSearchText_AToZ, KTr_es_926
	.4byte gKSearchText_Heaviest, KTr_es_927
	.4byte gKSearchText_Lightest, KTr_es_928
	.4byte gKSearchText_Tallest, KTr_es_929
	.4byte gKSearchText_Smallest, KTr_es_930
	.4byte gKSearchText_National, KTr_es_931
	.4byte gKSearchText_Searching, KTr_es_932
	.4byte gKSearchText_Done, KTr_es_933
	.4byte gKSearchText_NoneFound, KTr_es_934
	.4byte gKTypeName_Fighting, KTr_es_935
	.4byte gKTypeName_Flying, KTr_es_936
	.4byte gKTypeName_Poison, KTr_es_937
	.4byte gKTypeName_Ground, KTr_es_938
	.4byte gKTypeName_Rock, KTr_es_939
	.4byte gKTypeName_Bug, KTr_es_940
	.4byte gKTypeName_Ghost, KTr_es_941
	.4byte gKTypeName_Steel, KTr_es_942
	.4byte gKTypeName_Fire, KTr_es_943
	.4byte gKTypeName_Water, KTr_es_944
	.4byte gKTypeName_Grass, KTr_es_945
	.4byte gKTypeName_Electric, KTr_es_946
	.4byte gKTypeName_Psychic, KTr_es_947
	.4byte gKTypeName_Ice, KTr_es_948
	.4byte gKTypeName_Dragon, KTr_es_949
	.4byte gKTypeName_Dark, KTr_es_950
	.4byte gKTypeName_Fairy, KTr_es_951
	.4byte gKTrainText_Train, KTr_es_952
	.4byte gKTrainText_Bags, KTr_es_953
	.4byte gKTrainText_Use, KTr_es_954
	.4byte gKTrainText_Discard, KTr_es_955
	.4byte gKTrainText_EmptyBag, KTr_es_956
	.4byte gKTrainText_Bag, KTr_es_957
	.4byte gKTrainText_ResetBag, KTr_es_958
	.4byte gKTrainText_SoothingBag, KTr_es_959
	.4byte gKTrainText_DescStat, KTr_es_960
	.4byte gKTrainText_DescReset, KTr_es_961
	.4byte gKTrainText_DescSoothing, KTr_es_962
	.4byte gKTrainText_Found, KTr_es_963
	.4byte gKTrainText_NoRoom, KTr_es_964
	.4byte gKTrainText_NoEffect, KTr_es_965
	.4byte gKTrainText_Up, KTr_es_966
	.4byte gKTrainText_ResetDone, KTr_es_967
	.4byte gKTrainText_Friendlier, KTr_es_968
	.4byte gKTrainText_Full, KTr_es_969
	.4byte gKTrainText_TokenBag, KTr_es_970
	.4byte gKTrainText_Tokens, KTr_es_971
	.4byte gKTrainText_DescTokens, KTr_es_972
	.4byte gKTrainText_TokensUp, KTr_es_973
	.4byte gKTrainText_Share, KTr_es_974
	.4byte gKTrainText_Accept, KTr_es_975
	.4byte gKTrainText_Free, KTr_es_976
	.4byte gKTrainText_Cost, KTr_es_977
	.4byte gKTrainText_Short, KTr_es_978
	.4byte gKTrainText_Place, KTr_es_979
	.4byte gKTrainText_ShortHP, KTr_es_980
	.4byte gKTrainText_ShortAtk, KTr_es_981
	.4byte gKTrainText_ShortDef, KTr_es_982
	.4byte gKTrainText_ShortSpe, KTr_es_983
	.4byte gKTrainText_ShortSpD, KTr_es_984
	.4byte gKTrainText_ShortSpA, KTr_es_985
	.4byte gKTrainText_Hits, KTr_es_986
	.4byte gKPauseText_LevelUp, KTr_es_987
	.4byte gText_PkmnIsEvolving, KTr_es_988
	.4byte gText_CongratsPkmnEvolved, KTr_es_989
	.4byte gText_PkmnStoppedEvolving, KTr_es_990
	.4byte gText_XWillBeSentToY, KTr_es_991
	.4byte gText_ByeByeVar1, KTr_es_992
	.4byte gText_XSentOverY, KTr_es_993
	.4byte gText_TakeGoodCareOfX, KTr_es_994
	.4byte gText_CommunicationStandby5, KTr_es_995
	.4byte gKBoxPc_JustOnePkmn, KTr_es_996
	.4byte gKBoxPc_PartyFull, KTr_es_997
	.4byte gKBoxPc_Withdraw, KTr_es_998
	.4byte gKBoxPc_WithdrawDesc, KTr_es_999
	.4byte gKBoxPc_Deposit, KTr_es_1000
	.4byte gKBoxPc_DepositDesc, KTr_es_1001
	.4byte gKBoxPc_Move, KTr_es_1002
	.4byte gKBoxPc_MoveDesc, KTr_es_1003
	.4byte gKBoxPc_Items, KTr_es_1004
	.4byte gKBoxPc_ItemsDesc, KTr_es_1005
	.4byte gKBoxPc_Exit, KTr_es_1006
	.4byte gKBoxPc_ExitDesc, KTr_es_1007
	.4byte gKBoxText_Box, KTr_es_1008
	.4byte gKDexNavText_Grass, KTr_es_1009
	.4byte gKDexNavText_Cave, KTr_es_1010
	.4byte gKDexNavText_Water, KTr_es_1011
	.4byte gKDexNavText_Hidden, KTr_es_1012
	.4byte gKDexNavText_Seen, KTr_es_1013
	.4byte gKDexNavText_Caught, KTr_es_1014
	.4byte gKDexNavText_OnMapR, KTr_es_1015
	.4byte gKDexNavText_NoneYet, KTr_es_1016
	.4byte gKDexNavText_Enter, KTr_es_1017
	.4byte gKDexNavText_Search, KTr_es_1018
	.4byte gKDexNavText_Register, KTr_es_1019
	.4byte gKDexNavText_SearchLevel, KTr_es_1020
	.4byte gKDexNavText_Lv, KTr_es_1021
	.4byte gKDexNavText_Chain, KTr_es_1022
	.4byte gKDexNavText_HiddenAbility, KTr_es_1023
	.4byte gKDexNavText_CatchToSee, KTr_es_1024
	.4byte gKDexNavText_NoAbility, KTr_es_1025
	.4byte gKDexNavText_EggMove, KTr_es_1026
	.4byte gKDexNavText_PerfectIVs, KTr_es_1027
	.4byte gKDexNavText_NotSeen1, KTr_es_1028
	.4byte gKDexNavText_NotSeen2, KTr_es_1029
	.4byte gKDexNavText_Empty, KTr_es_1030
	.4byte gKDexNavText_Searching, KTr_es_1031
	.4byte gKDexNavText_Close, KTr_es_1032
	.4byte DexNav_Text_NotFoundNearby, KTr_es_1033
	.4byte DexNav_Text_TryMovingSlower, KTr_es_1034
	.4byte DexNav_Text_PokemonGotAway, KTr_es_1035
	.4byte DexNav_Text_LostSignal, KTr_es_1036
	.4byte DexNav_Text_TooDark, KTr_es_1037
	.4byte Kuronia_Text_TestGiverDexNav, KTr_es_1038
	.4byte Kuronia_Text_TestGiverDexNavDone, KTr_es_1039
	.4byte gKChallengeText_Title, KTr_es_1040
	.4byte gKChallengeText_AboutNormal, KTr_es_1041
	.4byte gKChallengeText_AboutNuzlocke, KTr_es_1042
	.4byte gKChallengeText_AboutRandomlocke, KTr_es_1043
	.4byte gKChallengeText_NoChange, KTr_es_1044
	.4byte gKChallengeText_Rules, KTr_es_1045
	.4byte gKChallengeText_Lives, KTr_es_1046
	.4byte gKChallengeText_Dupes, KTr_es_1047
	.4byte gKChallengeText_Shiny, KTr_es_1048
	.4byte gKChallengeText_Gifts, KTr_es_1049
	.4byte gKChallengeText_Style, KTr_es_1050
	.4byte gKChallengeText_Items, KTr_es_1051
	.4byte gKChallengeText_Yes, KTr_es_1052
	.4byte gKChallengeText_NoLives, KTr_es_1053
	.4byte gKChallengeText_Allowed, KTr_es_1054
	.4byte gKChallengeText_Count, KTr_es_1055
	.4byte gKChallengeText_Set, KTr_es_1056
	.4byte gKChallengeText_Shift, KTr_es_1057
	.4byte gKChallengeText_Banned, KTr_es_1058
	.4byte gKChallengeText_HelpLives, KTr_es_1059
	.4byte gKChallengeText_HelpDupes, KTr_es_1060
	.4byte gKChallengeText_HelpShiny, KTr_es_1061
	.4byte gKChallengeText_HelpGifts, KTr_es_1062
	.4byte gKChallengeText_HelpStyle, KTr_es_1063
	.4byte gKChallengeText_HelpItems, KTr_es_1064
	.4byte gKChallengeText_Change, KTr_es_1065
	.4byte gKChallengeText_Begin, KTr_es_1066
	.4byte gKChallengeText_Caught, KTr_es_1067
	.4byte gKChallengeText_Defeated, KTr_es_1068
	.4byte gKChallengeText_Fled, KTr_es_1069
	.4byte gKChallengeText_Pending, KTr_es_1070
	.4byte gKChallengeText_CaughtCount, KTr_es_1071
	.4byte gKChallengeText_LostCount, KTr_es_1072
	.4byte gKChallengeText_PendingCount, KTr_es_1073
	.4byte gKChallengeText_OnlyPending, KTr_es_1074
	.4byte gKChallengeText_All, KTr_es_1075
	.4byte gKChallengeText_FallenKey, KTr_es_1076
	.4byte gKChallengeText_NoZones, KTr_es_1077
	.4byte gKChallengeText_FallenBox, KTr_es_1078
	.4byte gKChallengeText_NameLevel, KTr_es_1079
	.4byte gKChallengeText_Data, KTr_es_1080
	.4byte gKChallengeText_Zones, KTr_es_1081
	.4byte gKChallengeText_Fallen, KTr_es_1082
	.4byte gKChallengeText_LastLife, KTr_es_1083
	.4byte gKChallengeText_TeamFell, KTr_es_1084
	.4byte Kuronia_Text_MegaGiverAsk, KTr_es_1085
	.4byte Kuronia_Text_MegaGiverDone, KTr_es_1086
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
	.string "Sí\nNo$"
KTr_es_26: @ gText_Yes
	.string "Sí$"
KTr_es_27: @ gText_No
	.string "No$"
KTr_es_28: @ LittlerootTown_Text_CanUsePCToStoreItems
	.string "Con un PC puedes guardar objetos\ny POKéMON.\p¡El poder de la ciencia es asombroso!$"
KTr_es_29: @ LittlerootTown_Text_IfYouGoInGrassPokemonWillJumpOut
	.string "¡Eh, eh, eh!\p¡Si sales y te metes en la hierba,\nsaltarán POKéMON salvajes!$"
KTr_es_30: @ LittlerootTown_Text_DangerousIfYouDontHavePokemon
	.string "Es peligroso si no tienes\ntu propio POKéMON.$"
KTr_es_31: @ gKSaveText_Title
	.string "Guardar$"
KTr_es_32: @ gKSaveText_Location
	.string "Lugar$"
KTr_es_33: @ gKSaveText_PlayTime
	.string "Tiempo$"
KTr_es_34: @ gKSaveText_LastSaved
	.string "Guardado$"
KTr_es_35: @ gKSaveText_Badges
	.string "Medallas$"
KTr_es_36: @ gKSaveText_Pokedex
	.string "Pokédex$"
KTr_es_37: @ gKSaveText_Ask
	.string "¿Guardar tu aventura hasta aquí?$"
KTr_es_38: @ gKSaveText_Yes
	.string "Guardar tu progreso$"
KTr_es_39: @ gKSaveText_No
	.string "Volver a la aventura$"
KTr_es_40: @ gKSaveText_Different
	.string "Hay otra aventura guardada. ¿Guardar encima?$"
KTr_es_41: @ gKSaveText_DifferentYes
	.string "Guardar encima$"
KTr_es_42: @ gKSaveText_DifferentNo
	.string "Conservar la anterior$"
KTr_es_43: @ gKSaveText_Saving
	.string "Guardando… No apagues la consola.$"
KTr_es_44: @ gKSaveText_Saved
	.string "¡{PLAYER} ha guardado la aventura!$"
KTr_es_45: @ gKSaveText_Failed
	.string "No se ha podido guardar la aventura.$"
KTr_es_46: @ gKBagText_Title
	.string "Mochila$"
KTr_es_47: @ gKBagText_Items
	.string "Objetos$"
KTr_es_48: @ gKBagText_Balls
	.string "Poké Balls$"
KTr_es_49: @ gKBagText_TmHm
	.string "MT y MO$"
KTr_es_50: @ gKBagText_Berries
	.string "Bayas$"
KTr_es_51: @ gKBagText_KeyItems
	.string "Objetos clave$"
KTr_es_52: @ gKBagText_Close
	.string "Cerrar mochila$"
KTr_es_53: @ gKBagText_Use
	.string "Usar$"
KTr_es_54: @ gKBagText_Give
	.string "Dar$"
KTr_es_55: @ gKBagText_Toss
	.string "Tirar$"
KTr_es_56: @ gKBagText_Register
	.string "Registrar$"
KTr_es_57: @ gKBagText_Deselect
	.string "Quitar registro$"
KTr_es_58: @ gKBagText_Cancel
	.string "Cancelar$"
KTr_es_59: @ gKBagText_Check
	.string "Ver$"
KTr_es_60: @ gKBagText_Walk
	.string "Caminar$"
KTr_es_61: @ gKBagText_CheckTag
	.string "Ver etiqueta$"
KTr_es_62: @ gKBagText_Confirm
	.string "Confirmar$"
KTr_es_63: @ gKBagText_Show
	.string "Mostrar$"
KTr_es_64: @ gKBagText_ByName
	.string "Nombre$"
KTr_es_65: @ gKBagText_ByType
	.string "Tipo$"
KTr_es_66: @ gKBagText_ByAmount
	.string "Cantidad$"
KTr_es_67: @ gKBagText_ByIndex
	.string "Número$"
KTr_es_68: @ gKBagText_Hm
	.string "MO{STR_VAR_1}{CLEAR 3}{STR_VAR_2}$"
KTr_es_69: @ gText_Var1IsSelected
	.string "Has elegido\n{STR_VAR_1}.$"
KTr_es_70: @ gText_MoveVar1Where
	.string "¿Adónde mover\n{STR_VAR_1}?$"
KTr_es_71: @ gText_TossHowManyVar1s
	.string "¿Cuántos tirar?\n{STR_VAR_1}$"
KTr_es_72: @ gText_ConfirmTossItems
	.string "¿Seguro que quieres\ntirar {STR_VAR_2}\n{STR_VAR_1}?$"
KTr_es_73: @ gText_ThrewAwayVar2Var1s
	.string "Has tirado {STR_VAR_2}\n{STR_VAR_1}.$"
KTr_es_74: @ Kuronia_Text_TestGiverAsk
	.string "Puedo darte un equipo y objetos para\nhacer pruebas. Tu equipo se reemplazará.\p¿Los quieres?$"
KTr_es_75: @ Kuronia_Text_TestGiverDone
	.string "Listo: seis POKéMON en varios estados\ny la mochila llena de objetos.$"
KTr_es_76: @ gKSummaryText_Info
	.string "INFO$"
KTr_es_77: @ gKSummaryText_Stats
	.string "STATS$"
KTr_es_78: @ gKSummaryText_Moves
	.string "MOVS.$"
KTr_es_79: @ gKSummaryText_Train
	.string "ENTR.$"
KTr_es_80: @ gKSummaryText_Profile
	.string "PERFIL$"
KTr_es_81: @ gKSummaryText_Number
	.string "N.º$"
KTr_es_82: @ gKSummaryText_Species
	.string "Especie$"
KTr_es_83: @ gKSummaryText_OT
	.string "EO$"
KTr_es_84: @ gKSummaryText_Item
	.string "OBJETO$"
KTr_es_85: @ gKSummaryText_None
	.string "Ninguno$"
KTr_es_86: @ gKSummaryText_Exp
	.string "Puntos Exp.$"
KTr_es_87: @ gKSummaryText_ToNext
	.string "Sig. nivel$"
KTr_es_88: @ gKSummaryText_Nature
	.string "Naturaleza$"
KTr_es_89: @ gKSummaryText_Met
	.string "Hallado$"
KTr_es_90: @ gKSummaryText_MetAt
	.string "Nv.{STR_VAR_1}, {STR_VAR_2}$"
KTr_es_91: @ gKSummaryText_Egg
	.string "Un Huevo Pokémon.$"
KTr_es_92: @ gKSummaryText_EggWait
	.string "¿Qué saldrá de él?$"
KTr_es_93: @ gKSummaryText_HP
	.string "PS$"
KTr_es_94: @ gKSummaryText_Attack
	.string "Ataque$"
KTr_es_95: @ gKSummaryText_Defense
	.string "Defensa$"
KTr_es_96: @ gKSummaryText_SpAtk
	.string "At. Esp.$"
KTr_es_97: @ gKSummaryText_SpDef
	.string "Def. Esp.$"
KTr_es_98: @ gKSummaryText_Speed
	.string "Velocidad$"
KTr_es_99: @ gKSummaryText_Ability
	.string "HABILIDAD$"
KTr_es_100: @ gKSummaryText_Power
	.string "Pot.$"
KTr_es_101: @ gKSummaryText_Accuracy
	.string "Prec.$"
KTr_es_102: @ gKSummaryText_ViewStats
	.string "Stats$"
KTr_es_103: @ gKSummaryText_Atk
	.string "Atq$"
KTr_es_104: @ gKSummaryText_Spe
	.string "Vel$"
KTr_es_105: @ gKSummaryText_SpD
	.string "DfE$"
KTr_es_106: @ gKSummaryText_SpA
	.string "AtE$"
KTr_es_107: @ gKSummaryText_HintCantForget
	.string "¡No se puede olvidar!$"
KTr_es_108: @ gKOptionsText_Title
	.string "Opciones$"
KTr_es_109: @ gKOptionsText_TextSpeed
	.string "Vel. del texto$"
KTr_es_110: @ gKOptionsText_BattleScene
	.string "Animaciones$"
KTr_es_111: @ gKOptionsText_BattleStyle
	.string "Estilo combate$"
KTr_es_112: @ gKOptionsText_Sound
	.string "Sonido$"
KTr_es_113: @ gKOptionsText_ButtonMode
	.string "Botones$"
KTr_es_114: @ gKOptionsText_Frame
	.string "Letra$"
KTr_es_115: @ gKOptionsText_FontEmerald
	.string "Clásica$"
KTr_es_116: @ gKOptionsText_FontNarrow
	.string "Estrecha$"
KTr_es_117: @ gKOptionsText_FontSmall
	.string "Pequeña$"
KTr_es_118: @ gKOptionsText_Language
	.string "Idioma$"
KTr_es_119: @ gKOptionsText_Slow
	.string "Lenta$"
KTr_es_120: @ gKOptionsText_Mid
	.string "Media$"
KTr_es_121: @ gKOptionsText_Fast
	.string "Rápida$"
KTr_es_122: @ gKOptionsText_On
	.string "Sí$"
KTr_es_123: @ gKOptionsText_Off
	.string "No$"
KTr_es_124: @ gKOptionsText_Shift
	.string "Cambio$"
KTr_es_125: @ gKOptionsText_Set
	.string "Mantener$"
KTr_es_126: @ gKOptionsText_Stereo
	.string "Estéreo$"
KTr_es_127: @ gKOptionsText_Type
	.string "Tipo {STR_VAR_1}$"
KTr_es_128: @ gKOptionsText_HelpTextSpeed
	.string "La velocidad a la que aparece el texto.$"
KTr_es_129: @ gKOptionsText_HelpBattleScene
	.string "Si los movimientos muestran su animación.$"
KTr_es_130: @ gKOptionsText_HelpBattleStyle
	.string "Cambio: cambiar de Pokémon al caer un rival.$"
KTr_es_131: @ gKOptionsText_HelpSound
	.string "Cómo se oyen la música y los sonidos.$"
KTr_es_132: @ gKOptionsText_HelpButtonMode
	.string "Qué hacen los botones L y R.$"
KTr_es_133: @ gKOptionsText_HelpFrame
	.string "El tipo de letra de los cuadros de mensaje.$"
KTr_es_134: @ gKOptionsText_HelpLanguage
	.string "El idioma de los menús.$"
KTr_es_135: @ gKOptionsText_HelpCards
	.string "¿Conservar estas opciones?$"
KTr_es_136: @ gKOptionsText_Save
	.string "Guardar cambios$"
KTr_es_137: @ gKOptionsText_Discard
	.string "Volver sin guardar$"
KTr_es_138: @ gKBoxText_Party
	.string "Equipo$"
KTr_es_139: @ gKBoxText_OT
	.string "EO $"
KTr_es_140: @ Kuronia_Text_TestGiverBoxes
	.string "Entonces, ¿quieres abrir las cajas\ndel PC? Pondré algunos POKéMON.$"
KTr_es_141: @ gKNamingText_Player
	.string "¿Tu nombre?$"
KTr_es_142: @ gKNamingText_Rival
	.string "¿Nombre del rival?$"
KTr_es_143: @ gKNamingText_Box
	.string "¿Nombre de la caja?$"
KTr_es_144: @ gKNamingText_Mon
	.string "¿Mote de {STR_VAR_1}?$"
KTr_es_145: @ gKNamingText_Walda
	.string "Dile las palabras.$"
KTr_es_146: @ gKNamingText_Code
	.string "Escribe el código:$"
KTr_es_147: @ gKNamingText_Delete
	.string "Borrar$"
KTr_es_148: @ Kuronia_Text_TestGiverNickname
	.string "¿Le pones un mote a tu primer POKéMON?$"
KTr_es_149: @ Kuronia_Text_TestGiverOwnName
	.string "Entonces, ¿cambias tu propio nombre?$"
KTr_es_150: @ gKGenderText_Prompt
	.string "¿Eres un chico o una chica?$"
KTr_es_151: @ gKGenderText_ConfirmBoy
	.string "Entonces, eres un chico, ¿verdad?$"
KTr_es_152: @ gKGenderText_ConfirmGirl
	.string "Entonces, eres una chica, ¿verdad?$"
KTr_es_153: @ gKGenderText_Yes
	.string "Sí$"
KTr_es_154: @ Kuronia_Text_TestGiverGender
	.string "¿Y eliges otra vez entre chico y chica?$"
KTr_es_155: @ gKKeyText_Back
	.string "Atrás$"
KTr_es_156: @ gKKeyText_Move
	.string "Mover$"
KTr_es_157: @ gKKeyText_Mode
	.string "Modo$"
KTr_es_158: @ gKKeyText_Party
	.string "Equipo$"
KTr_es_159: @ gKKeyText_Effects
	.string "Efectos$"
KTr_es_160: @ gKKeyText_Choose
	.string "Elegir$"
KTr_es_161: @ gKKeyText_Swap
	.string "Cambiar$"
KTr_es_162: @ gKKeyText_Forget
	.string "Olvidar$"
KTr_es_163: @ gKPartyText_Summary
	.string "Resumen$"
KTr_es_164: @ gKPartyText_Switch
	.string "Mover$"
KTr_es_165: @ gKPartyText_Item
	.string "Objeto$"
KTr_es_166: @ gKPartyText_TakeItem
	.string "Quitar$"
KTr_es_167: @ gKPartyText_MoveItem
	.string "Mover$"
KTr_es_168: @ gKPartyText_Mail
	.string "Carta$"
KTr_es_169: @ gKPartyText_TakeMail
	.string "Quitar$"
KTr_es_170: @ gKPartyText_Read
	.string "Leer$"
KTr_es_171: @ gKPartyText_Shift
	.string "Cambiar$"
KTr_es_172: @ gKPartyText_SendOut
	.string "Sacar$"
KTr_es_173: @ gKPartyText_Enter
	.string "Participar$"
KTr_es_174: @ gKPartyText_NoEntry
	.string "No participar$"
KTr_es_175: @ gKPartyText_Store
	.string "Dejar$"
KTr_es_176: @ gKPartyText_Bulb
	.string "Bombilla$"
KTr_es_177: @ gKPartyText_Oven
	.string "Microondas$"
KTr_es_178: @ gKPartyText_Washing
	.string "Lavadora$"
KTr_es_179: @ gKPartyText_Fridge
	.string "Frigorífico$"
KTr_es_180: @ gKPartyText_Fan
	.string "Ventilador$"
KTr_es_181: @ gKPartyText_Mower
	.string "Cortacésped$"
KTr_es_182: @ gKPartyText_ChangeForm
	.string "Cambiar forma$"
KTr_es_183: @ gKPartyText_ChangeAbility
	.string "Cambiar habilidad$"
KTr_es_184: @ gKPartyText_Cancel
	.string "Cancelar$"
KTr_es_185: @ gKPartyText_Give
	.string "Dar$"
KTr_es_186: @ gKPartyText_Register
	.string "Registrar$"
KTr_es_187: @ gKPartyText_Trade
	.string "Cambiar$"
KTr_es_188: @ gKPartyText_Toss
	.string "Tirar$"
KTr_es_189: @ gKPartyText_NoPokemon
	.string "No tienes ningún Pokémon.$"
KTr_es_190: @ gMenuText_Confirm
	.string "Confirmar$"
KTr_es_191: @ gText_HP3
	.string "PS$"
KTr_es_192: @ gText_HP4
	.string "PS$"
KTr_es_193: @ gText_Attack3
	.string "Ataque$"
KTr_es_194: @ gText_Defense3
	.string "Defensa$"
KTr_es_195: @ gText_SpAtk3
	.string "At. Esp.$"
KTr_es_196: @ gText_SpAtk4
	.string "At. Esp.$"
KTr_es_197: @ gText_SpDef3
	.string "Def. Esp.$"
KTr_es_198: @ gText_SpDef4
	.string "Def. Esp.$"
KTr_es_199: @ gText_Speed2
	.string "Velocidad$"
KTr_es_200: @ gText_WontHaveEffect
	.string "No tendría ningún efecto.{PAUSE_UNTIL_PRESS}$"
KTr_es_201: @ gText_NextFusionMon
	.string "¿Con quién lo fusionas?$"
KTr_es_202: @ gText_PkmnCantSwitchOut
	.string "¡{STR_VAR_1} no puede\nretirarse!{PAUSE_UNTIL_PRESS}$"
KTr_es_203: @ gText_PkmnAlreadyInBattle
	.string "¡{STR_VAR_1} ya está\nluchando!{PAUSE_UNTIL_PRESS}$"
KTr_es_204: @ gText_PkmnAlreadySelected
	.string "{STR_VAR_1} ya está\nelegido.{PAUSE_UNTIL_PRESS}$"
KTr_es_205: @ gText_PkmnHasNoEnergy
	.string "¡A {STR_VAR_1} no le quedan\nfuerzas para luchar!{PAUSE_UNTIL_PRESS}$"
KTr_es_206: @ gText_CantSwitchWithAlly
	.string "¡No puedes cambiar el Pokémon\nde {STR_VAR_1} por uno tuyo!{PAUSE_UNTIL_PRESS}$"
KTr_es_207: @ gText_EggCantBattle
	.string "¡Un Huevo no puede luchar!{PAUSE_UNTIL_PRESS}$"
KTr_es_208: @ gText_NoMoreThanVar1Pkmn
	.string "No pueden participar más de\n{STR_VAR_1} Pokémon.{PAUSE_UNTIL_PRESS}$"
KTr_es_209: @ gText_SendMailToPC
	.string "¿Envías la carta a tu PC?$"
KTr_es_210: @ gText_MailSentToPC
	.string "La carta se envió a tu PC.{PAUSE_UNTIL_PRESS}$"
KTr_es_211: @ gText_PCMailboxFull
	.string "El buzón de tu PC está lleno.{PAUSE_UNTIL_PRESS}$"
KTr_es_212: @ gText_MailMessageWillBeLost
	.string "Si quitas la carta, se perderá\nel mensaje. ¿Seguro?$"
KTr_es_213: @ gText_RemoveMailBeforeItem
	.string "Quita la carta antes de darle\nun objeto.{PAUSE_UNTIL_PRESS}$"
KTr_es_214: @ gText_PkmnWasGivenItem
	.string "{STR_VAR_1} ahora lleva:\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}$"
KTr_es_215: @ gText_PkmnAlreadyHoldingItemSwitch
	.string "{STR_VAR_1} ya lleva un objeto:\n{STR_VAR_2}.\p¿Quieres cambiar un objeto\npor el otro?$"
KTr_es_216: @ gText_PkmnNotHolding
	.string "{STR_VAR_1} no lleva\nnada.{PAUSE_UNTIL_PRESS}$"
KTr_es_217: @ gText_ReceivedItemFromPkmn
	.string "{STR_VAR_1} te devuelve:\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}$"
KTr_es_218: @ gText_MailTakenFromPkmn
	.string "Le quitaste la carta\nal Pokémon.{PAUSE_UNTIL_PRESS}$"
KTr_es_219: @ gText_SwitchedPkmnItem
	.string "Le quitaste {STR_VAR_2}\ny le diste {STR_VAR_1}.{PAUSE_UNTIL_PRESS}$"
KTr_es_220: @ gText_PkmnHoldingItemCantHoldMail
	.string "Este Pokémon ya lleva un objeto.\nNo puede llevar una carta.{PAUSE_UNTIL_PRESS}$"
KTr_es_221: @ gText_MailTransferredFromMailbox
	.string "La carta se sacó del buzón.{PAUSE_UNTIL_PRESS}$"
KTr_es_222: @ gText_BagFullCouldNotRemoveItem
	.string "La Mochila está llena. No se pudo\nquitar el objeto.{PAUSE_UNTIL_PRESS}$"
KTr_es_223: @ gText_PkmnLearnedMove3
	.string "¡{STR_VAR_1} aprendió\n{STR_VAR_2}!$"
KTr_es_224: @ gText_PkmnCantLearnMove
	.string "{STR_VAR_1} y {STR_VAR_2}\nno son compatibles.\pNo puede aprender\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}$"
KTr_es_225: @ gText_PkmnNeedsToReplaceMove
	.string "{STR_VAR_1} quiere aprender\n{STR_VAR_2}.\pPero {STR_VAR_1} ya conoce\ncuatro movimientos.\p¿Olvida uno para aprender\n{STR_VAR_2}?$"
KTr_es_226: @ gText_StopLearningMove2
	.string "¿Dejas de enseñarle\n{STR_VAR_2}?$"
KTr_es_227: @ gText_MoveNotLearned
	.string "{STR_VAR_1} no aprendió\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}$"
KTr_es_228: @ gText_WhichMoveToForget
	.string "¿Qué movimiento debe olvidar?{PAUSE_UNTIL_PRESS}$"
KTr_es_229: @ gText_12PoofForgotMove
	.string "1, {PAUSE 15}2 y{PAUSE 15}… {PAUSE 15}… {PAUSE 15}… {PAUSE 15}{PLAY_SE SE_BALL_BOUNCE_1}¡puf!\p{STR_VAR_1} olvidó\n{STR_VAR_2}.\pY…{PAUSE_UNTIL_PRESS}$"
KTr_es_230: @ gText_PkmnAlreadyKnows
	.string "{STR_VAR_1} ya conoce\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}$"
KTr_es_231: @ gText_PkmnHPRestoredByVar2
	.string "{STR_VAR_1} recuperó\n{STR_VAR_2} PS.{PAUSE_UNTIL_PRESS}$"
KTr_es_232: @ gText_PkmnCuredOfPoison
	.string "{STR_VAR_1} ya no está\nenvenenado.{PAUSE_UNTIL_PRESS}$"
KTr_es_233: @ gText_PkmnCuredOfParalysis
	.string "{STR_VAR_1} ya no está\nparalizado.{PAUSE_UNTIL_PRESS}$"
KTr_es_234: @ gText_PkmnWokeUp2
	.string "{STR_VAR_1} se despertó.{PAUSE_UNTIL_PRESS}$"
KTr_es_235: @ gText_PkmnBurnHealed
	.string "{STR_VAR_1} se curó\nde la quemadura.{PAUSE_UNTIL_PRESS}$"
KTr_es_236: @ gText_PkmnFrostbiteHealed
	.string "{STR_VAR_1} se curó\nde la congelación.{PAUSE_UNTIL_PRESS}$"
KTr_es_237: @ gText_PkmnThawedOut
	.string "{STR_VAR_1} se descongeló.{PAUSE_UNTIL_PRESS}$"
KTr_es_238: @ gText_PPWasRestored
	.string "Se recuperaron los PP.{PAUSE_UNTIL_PRESS}$"
KTr_es_239: @ gText_PkmnBecameHealthy
	.string "{STR_VAR_1} está sano.{PAUSE_UNTIL_PRESS}$"
KTr_es_240: @ gText_MovesPPIncreased
	.string "Subieron los PP de\n{STR_VAR_1}.{PAUSE_UNTIL_PRESS}$"
KTr_es_241: @ gText_PkmnElevatedToLvVar2
	.string "¡{STR_VAR_1} subió al\nnivel {STR_VAR_2}!$"
KTr_es_242: @ gText_PkmnGainedExp
	.string "¡{STR_VAR_1} ganó\n{STR_VAR_2} puntos de Exp.!{PAUSE_UNTIL_PRESS}$"
KTr_es_243: @ gText_PkmnGainedExpAndElevatedToLvVar3
	.string "¡{STR_VAR_1} ganó {STR_VAR_2} de Exp.\ny subió al nivel {STR_VAR_3}!$"
KTr_es_244: @ gText_PkmnBaseVar2StatIncreased
	.string "{STR_VAR_1} mejoró de base:\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}$"
KTr_es_245: @ gText_PkmnFriendlyBaseVar2Fell
	.string "{STR_VAR_1} es más amistoso.\n¡Bajó de base: {STR_VAR_2}!{PAUSE_UNTIL_PRESS}$"
KTr_es_246: @ gText_PkmnAdoresBaseVar2Fell
	.string "¡{STR_VAR_1} te adora!\n¡Bajó de base: {STR_VAR_2}!{PAUSE_UNTIL_PRESS}$"
KTr_es_247: @ gText_PkmnFriendlyBaseVar2CantFall
	.string "{STR_VAR_1} es más amistoso.\nNo puede bajar más: {STR_VAR_2}.{PAUSE_UNTIL_PRESS}$"
KTr_es_248: @ gText_PkmnSnappedOutOfConfusion
	.string "{STR_VAR_1} ya no está\nconfuso.{PAUSE_UNTIL_PRESS}$"
KTr_es_249: @ gText_PkmnGotOverInfatuation
	.string "{STR_VAR_1} ya no está\nenamorado.{PAUSE_UNTIL_PRESS}$"
KTr_es_250: @ gText_PkmnTransformed
	.string "¡{STR_VAR_1} se transformó!{PAUSE_UNTIL_PRESS}$"
KTr_es_251: @ gText_ThrowAwayItem
	.string "¿Tiras esto?\n{STR_VAR_1}$"
KTr_es_252: @ gText_ItemThrownAway
	.string "Tiraste:\n{STR_VAR_1}.{PAUSE_UNTIL_PRESS}$"
KTr_es_253: @ gText_ChoosePokemon
	.string "Elige un Pokémon.$"
KTr_es_254: @ gText_ChoosePokemon2
	.string "Elige un Pokémon.$"
KTr_es_255: @ gText_MoveToWhere
	.string "¿Con quién lo cambias?$"
KTr_es_256: @ gText_TeachWhichPokemon
	.string "¿A quién se lo enseñas?$"
KTr_es_257: @ gText_UseOnWhichPokemon
	.string "¿Con quién lo usas?$"
KTr_es_258: @ gText_GiveToWhichPokemon
	.string "¿A quién se lo das?$"
KTr_es_259: @ gText_DoWhatWithPokemon
	.string "¿Qué hacer con {STR_VAR_1}?$"
KTr_es_260: @ gText_NothingToCut
	.string "No hay nada que cortar.$"
KTr_es_261: @ gText_CantSurfHere
	.string "Aquí no puedes surfear.$"
KTr_es_262: @ gText_AlreadySurfing
	.string "Ya estás surfeando.$"
KTr_es_263: @ gText_CantUseHere
	.string "Aquí no puedes usarlo.$"
KTr_es_264: @ gText_RestoreWhichMove
	.string "¿Qué movimiento recuperas?$"
KTr_es_265: @ gText_BoostPP
	.string "¿De qué movimiento subes los PP?$"
KTr_es_266: @ gText_DoWhatWithItem
	.string "¿Qué hacer con el objeto?$"
KTr_es_267: @ gText_DoWhatWithMail
	.string "¿Qué hacer con la carta?$"
KTr_es_268: @ gText_NoPokemonForBattle
	.string "¡No hay Pokémon para luchar!$"
KTr_es_269: @ gText_NotEnoughHp
	.string "No tiene bastantes PS…$"
KTr_es_270: @ gText_PokemonAreNeeded
	.string "Hacen falta {STR_VAR_1} Pokémon.$"
KTr_es_271: @ gText_PokemonCantBeSame
	.string "No puede haber Pokémon iguales.$"
KTr_es_272: @ gText_NoIdenticalHoldItems
	.string "No puede haber objetos iguales.$"
KTr_es_273: @ gText_CurrentIsTooFast
	.string "¡La corriente es muy fuerte!$"
KTr_es_274: @ gText_ChoosePokemonCancel
	.string "Elige un Pokémon.$"
KTr_es_275: @ gText_ChoosePokemonConfirm
	.string "Elige y confirma.$"
KTr_es_276: @ gText_SendWhichMonToPC
	.string "¿Cuál envías al PC?$"
KTr_es_277: @ gText_MoveItemWhere
	.string "¿A quién le pasas el objeto?$"
KTr_es_278: @ gText_XsYAnd
	.string "{STR_VAR_2} de {STR_VAR_1} y\n$"
KTr_es_279: @ gText_XsYWereSwapped
	.string "¡{STR_VAR_2} de {STR_VAR_1} se cambiaron!{PAUSE_UNTIL_PRESS}$"
KTr_es_280: @ gText_EnjoyCycling
	.string "¡A disfrutar de la bici!$"
KTr_es_281: @ gText_InUseAlready_PM
	.string "Ya se está usando.$"
KTr_es_282: @ gText_AlreadyHoldingOne
	.string "{STR_VAR_1} ya lleva:\n{STR_VAR_2}.$"
KTr_es_283: @ gText_WhichAppliance
	.string "¿Qué aparato\npides?$"
KTr_es_284: @ gText_NoUse
	.string "No sirve.$"
KTr_es_285: @ gText_Able
	.string "Apto$"
KTr_es_286: @ gText_Able2
	.string "Apto$"
KTr_es_287: @ gText_NotAble
	.string "No apto$"
KTr_es_288: @ gText_Able3
	.string "¡Puede!$"
KTr_es_289: @ gText_NotAble2
	.string "No puede$"
KTr_es_290: @ gText_Learned
	.string "Ya lo sabe$"
KTr_es_291: @ gText_Have
	.string "Lo tiene$"
KTr_es_292: @ gText_DontHave
	.string "No lo tiene$"
KTr_es_293: @ gText_First_PM
	.string "Primero$"
KTr_es_294: @ gText_Second_PM
	.string "Segundo$"
KTr_es_295: @ gText_Third_PM
	.string "Tercero$"
KTr_es_296: @ gText_Fourth
	.string "Cuarto$"
KTr_es_297: @ gText_Fifth
	.string "Quinto$"
KTr_es_298: @ gText_PkmnCantParticipate
	.string "Ese Pokémon no puede participar.{PAUSE_UNTIL_PRESS}$"
KTr_es_299: @ gText_CancelParticipation
	.string "¿Cancelas la participación?$"
KTr_es_300: @ gText_CancelBattle
	.string "¿Cancelas el combate?$"
KTr_es_301: @ gText_ReturnToWaitingRoom
	.string "¿Vuelves a la sala de espera?$"
KTr_es_302: @ gText_CancelChallenge
	.string "¿Cancelas el desafío?$"
KTr_es_303: @ gText_EscapeFromHere
	.string "¿Quieres salir de aquí y volver a\n{STR_VAR_1}?$"
KTr_es_304: @ gText_ReturnToHealingSpot
	.string "¿Quieres volver al último sitio donde\ncuraste, en {STR_VAR_1}?$"
KTr_es_305: @ gText_OnlyPkmnForBattle
	.string "Es tu único Pokémon\npara luchar.$"
KTr_es_306: @ gText_PkmnCantBeTradedNow
	.string "Ese Pokémon no se puede\ncambiar ahora.$"
KTr_es_307: @ gText_PkmnCantBeTraded
	.string "Ese Pokémon no se puede cambiar.$"
KTr_es_308: @ gText_EggCantBeTradedNow
	.string "Un Huevo no se puede cambiar ahora.$"
KTr_es_309: @ gText_OtherTrainersPkmnCantBeTraded
	.string "El Pokémon del otro Entrenador\nno se puede cambiar ahora.$"
KTr_es_310: @ gText_OtherTrainerCantAcceptPkmn
	.string "El otro Entrenador no puede\naceptar ese Pokémon ahora.$"
KTr_es_311: @ gText_CantTradeWithTrainer
	.string "Ahora no puedes cambiar con\nese Entrenador.$"
KTr_es_312: @ gText_NotPkmnOtherTrainerWants
	.string "No es del tipo que quiere\nel otro Entrenador.$"
KTr_es_313: @ gText_ThatIsntAnEgg
	.string "Eso no es un Huevo.$"
KTr_es_314: @ gText_YourPartysFull
	.string "¡Tu equipo está completo!{PAUSE_UNTIL_PRESS}$"
KTr_es_315: @ gKBoxMsg_ExitBox
	.string "¿Sales de las Cajas?$"
KTr_es_316: @ gKBoxMsg_WhatYouDo
	.string "¿Qué quieres hacer?$"
KTr_es_317: @ gKBoxMsg_PickATheme
	.string "Elige un tema.$"
KTr_es_318: @ gKBoxMsg_PickAWallpaper
	.string "Elige el fondo.$"
KTr_es_319: @ gKBoxMsg_JumpToWhichBox
	.string "¿A qué Caja vas?$"
KTr_es_320: @ gKBoxMsg_DepositInWhichBox
	.string "¿En qué Caja lo dejas?$"
KTr_es_321: @ gKBoxMsg_WasDeposited
	.string "{DYNAMIC 0} está en la Caja.$"
KTr_es_322: @ gKBoxMsg_BoxIsFull
	.string "La Caja está llena.$"
KTr_es_323: @ gKBoxMsg_ReleasePoke
	.string "¿Sueltas a este Pokémon?$"
KTr_es_324: @ gKBoxMsg_WasReleased
	.string "Soltaste a {DYNAMIC 0}.$"
KTr_es_325: @ gKBoxMsg_ByeBye
	.string "¡Adiós, {DYNAMIC 0}!$"
KTr_es_326: @ gKBoxMsg_MarkPoke
	.string "Marca a tu Pokémon.$"
KTr_es_327: @ gKBoxMsg_LastPoke
	.string "¡Es tu último Pokémon!$"
KTr_es_328: @ gKBoxMsg_HoldingPoke
	.string "¡Llevas un Pokémon!$"
KTr_es_329: @ gKBoxMsg_WhichOneWillTake
	.string "¿Cuál te llevas?$"
KTr_es_330: @ gKBoxMsg_CantReleaseEgg
	.string "No puedes soltar un Huevo.$"
KTr_es_331: @ gKBoxMsg_CantReleaseFusedMon
	.string "No puedes soltarlo fusionado.$"
KTr_es_332: @ gKBoxMsg_ContinueBox
	.string "¿Sigues con las Cajas?$"
KTr_es_333: @ gKBoxMsg_CameBack
	.string "¡{DYNAMIC 0} ha vuelto!$"
KTr_es_334: @ gKBoxMsg_Worried
	.string "¿Se preocupaba por ti?$"
KTr_es_335: @ gKBoxMsg_PleaseRemoveMail
	.string "Quítale antes la carta.$"
KTr_es_336: @ gKBoxMsg_GiveToMon
	.string "¿Se lo das a un Pokémon?$"
KTr_es_337: @ gKBoxMsg_PlacedInBag
	.string "Guardado en la Mochila.$"
KTr_es_338: @ gKBoxMsg_BagFull
	.string "La Mochila está llena.$"
KTr_es_339: @ gKBoxMsg_PutInBag
	.string "¿Lo guardas en la Mochila?$"
KTr_es_340: @ gKBoxMsg_ItemIsHeld
	.string "Ahora lleva {DYNAMIC 0}.$"
KTr_es_341: @ gKBoxMsg_ChangedToItem
	.string "Cambiado por {DYNAMIC 0}.$"
KTr_es_342: @ gKBoxMsg_CantStoreMail
	.string "¡No puedes guardar cartas!$"
KTr_es_343: @ gText_PkmnIsSelected
	.string "¿Qué hacer con {DYNAMIC 0}?$"
KTr_es_344: @ gKBoxMenu_Cancel
	.string "Cancelar$"
KTr_es_345: @ gKBoxMenu_Store
	.string "Guardar$"
KTr_es_346: @ gKBoxMenu_Withdraw
	.string "Sacar$"
KTr_es_347: @ gKBoxMenu_Move
	.string "Mover$"
KTr_es_348: @ gKBoxMenu_Shift
	.string "Cambiar$"
KTr_es_349: @ gKBoxMenu_Place
	.string "Poner$"
KTr_es_350: @ gKBoxMenu_Summary
	.string "Resumen$"
KTr_es_351: @ gKBoxMenu_Release
	.string "Soltar$"
KTr_es_352: @ gKBoxMenu_Mark
	.string "Marcar$"
KTr_es_353: @ gKBoxMenu_Jump
	.string "Ir a$"
KTr_es_354: @ gKBoxMenu_Wallpaper
	.string "Fondo$"
KTr_es_355: @ gKBoxMenu_Name
	.string "Nombre$"
KTr_es_356: @ gKBoxMenu_Take
	.string "Quitar$"
KTr_es_357: @ gKBoxMenu_Give
	.string "Dar$"
KTr_es_358: @ gKBoxMenu_Switch
	.string "Cambiar$"
KTr_es_359: @ gKBoxMenu_Bag
	.string "Mochila$"
KTr_es_360: @ gKBoxMenu_Info
	.string "Ver$"
KTr_es_361: @ gKBoxMenu_Scenery1
	.string "Paisaje 1$"
KTr_es_362: @ gKBoxMenu_Scenery2
	.string "Paisaje 2$"
KTr_es_363: @ gKBoxMenu_Scenery3
	.string "Paisaje 3$"
KTr_es_364: @ gKBoxMenu_Etcetera
	.string "Otros$"
KTr_es_365: @ gKBoxMenu_Friends
	.string "Amigos$"
KTr_es_366: @ gKBoxMenu_Forest
	.string "Bosque$"
KTr_es_367: @ gKBoxMenu_City
	.string "Ciudad$"
KTr_es_368: @ gKBoxMenu_Desert
	.string "Desierto$"
KTr_es_369: @ gKBoxMenu_Savanna
	.string "Sabana$"
KTr_es_370: @ gKBoxMenu_Crag
	.string "Peñasco$"
KTr_es_371: @ gKBoxMenu_Volcano
	.string "Volcán$"
KTr_es_372: @ gKBoxMenu_Snow
	.string "Nieve$"
KTr_es_373: @ gKBoxMenu_Cave
	.string "Cueva$"
KTr_es_374: @ gKBoxMenu_Beach
	.string "Playa$"
KTr_es_375: @ gKBoxMenu_Seafloor
	.string "Fondo del mar$"
KTr_es_376: @ gKBoxMenu_River
	.string "Río$"
KTr_es_377: @ gKBoxMenu_Sky
	.string "Cielo$"
KTr_es_378: @ gKBoxMenu_Polkadot
	.string "Lunares$"
KTr_es_379: @ gKBoxMenu_Pokecenter
	.string "Centro$"
KTr_es_380: @ gKBoxMenu_Machine
	.string "Máquina$"
KTr_es_381: @ gKBoxMenu_Simple
	.string "Sencillo$"
KTr_es_382: @ gKBoxMenu_Select
	.string "Elegir$"
KTr_es_383: @ gText_Cancel
	.string "Cancelar$"
KTr_es_384: @ gText_Cancel2
	.string "Cancelar$"
KTr_es_385: @ gText_GoBackPrevMenu
	.string "Volver al menú\nanterior.$"
KTr_es_386: @ gText_WhatWouldYouLike
	.string "¿Qué quieres hacer?$"
KTr_es_387: @ gText_NoPokemon
	.string "No hay ningún\nPokémon.$"
KTr_es_388: @ gText_ThatItemIsSoldOut
	.string "Lo siento, pero ese artículo se ha agotado.{PAUSE_UNTIL_PRESS}$"
KTr_es_389: @ gText_SoldOut
	.string "AGOTADO$"
KTr_es_390: @ gText_Var1IsItThatllBeVar2
	.string "¿{STR_VAR_1}?\nSon {STR_VAR_2}¥. ¿Lo quieres?$"
KTr_es_391: @ gText_YouWantedVar1ThatllBeVar2
	.string "¿Quieres {STR_VAR_1}?\nSon {STR_VAR_2}¥. ¿Te parece bien?$"
KTr_es_392: @ gText_ThankYouIllSendItHome
	.string "¡Gracias!\nLo enviaré al PC de tu casa.$"
KTr_es_393: @ gText_ThanksIllSendItHome
	.string "¡Gracias!\nLo enviaré al PC de tu casa.$"
KTr_es_394: @ gText_SpaceForVar1Full
	.string "No queda sitio para {STR_VAR_1}.{PAUSE_UNTIL_PRESS}$"
KTr_es_395: @ gText_NoItems
	.string "No hay objetos.{PAUSE_UNTIL_PRESS}$"
KTr_es_396: @ gText_NoMailHere
	.string "No hay cartas.{PAUSE_UNTIL_PRESS}$"
KTr_es_397: @ gText_WhatToDoWithVar1sMail
	.string "¿Qué quieres hacer con la carta\nde {STR_VAR_1}?$"
KTr_es_398: @ gText_MessageWillBeLost
	.string "Se perderá el mensaje.\n¿Te parece bien?$"
KTr_es_399: @ gText_BagIsFull
	.string "La Mochila está llena.{PAUSE_UNTIL_PRESS}$"
KTr_es_400: @ gText_MailToBagMessageErased
	.string "La carta volvió a la Mochila\ncon el mensaje borrado.{PAUSE_UNTIL_PRESS}$"
KTr_es_401: @ gKPcText_WithdrawDesc
	.string "Saca objetos del PC.$"
KTr_es_402: @ gKPcText_DepositDesc
	.string "Guarda objetos en el PC.$"
KTr_es_403: @ gKPcText_TossDesc
	.string "Tira objetos guardados en el PC.$"
KTr_es_404: @ gKPcText_ItemStorage
	.string "Objetos$"
KTr_es_405: @ gKPcText_Decoration
	.string "Decoración$"
KTr_es_406: @ gKPcText_TurnOff
	.string "Apagar$"
KTr_es_407: @ gKPcText_Read
	.string "Leer$"
KTr_es_408: @ gKPcText_MoveToBag
	.string "A la Mochila$"
KTr_es_409: @ gKPcText_Give
	.string "Dar$"
KTr_es_410: @ gKPcText_WithdrawItem
	.string "Sacar objeto$"
KTr_es_411: @ gKPcText_DepositItem
	.string "Guardar objeto$"
KTr_es_412: @ gKPcText_TossItem
	.string "Tirar objeto$"
KTr_es_413: @ gKPcText_Mailbox
	.string "Buzón$"
KTr_es_414: @ gKPcText_WithdrawHowManyItems
	.string "¿Cuántos sacas?\n{STR_VAR_1}$"
KTr_es_415: @ gKPcText_WithdrawXItems
	.string "Sacaste {STR_VAR_2}:\n{STR_VAR_1}.$"
KTr_es_416: @ gKPcText_NoRoomInBag
	.string "No queda sitio\nen la Mochila.$"
KTr_es_417: @ gKPcText_TooImportantToToss
	.string "¡Es demasiado\nimportante para\ntirarlo!$"
KTr_es_418: @ gText_DadsAdvice
	.string "Consejo de papá…\n¡{PLAYER}, hay un momento y un lugar\lpara cada cosa!{PAUSE_UNTIL_PRESS}$"
KTr_es_419: @ gText_ExpShareOff
	.string "El Repartir Experiencia se apagó.{PAUSE_UNTIL_PRESS}$"
KTr_es_420: @ gText_ExpShareOn
	.string "El Repartir Experiencia se encendió.{PAUSE_UNTIL_PRESS}$"
KTr_es_421: @ gText_PlayerUsedVar2
	.string "{PLAYER} usó:\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}$"
KTr_es_422: @ gText_RepelEffectsLingered
	.string "Aún dura el efecto del\nRepelente anterior.{PAUSE_UNTIL_PRESS}$"
KTr_es_423: @ gText_LureEffectsLingered
	.string "Aún dura el efecto del\nCebo anterior.{PAUSE_UNTIL_PRESS}$"
KTr_es_424: @ gText_BoxFull
	.string "La Caja está llena.{PAUSE_UNTIL_PRESS}$"
KTr_es_425: @ gKUseText_CantDismountBike
	.string "Aquí no puedes bajarte de la bici.{PAUSE_UNTIL_PRESS}$"
KTr_es_426: @ gKUseText_ItemFinderNearby
	.string "¿Eh?\n¡El Zahorí responde!\p¡Hay un objeto enterrado por aquí!{PAUSE_UNTIL_PRESS}$"
KTr_es_427: @ gKUseText_ItemFinderOnTop
	.string "¡Oh!\n¡El Zahorí se agita sin parar!{PAUSE_UNTIL_PRESS}$"
KTr_es_428: @ gKUseText_ItemFinderNothing
	.string "… … … …¡Nada!\nNo responde.{PAUSE_UNTIL_PRESS}$"
KTr_es_429: @ gKUseText_CoinCase
	.string "Tus Fichas:\n{STR_VAR_1}{PAUSE_UNTIL_PRESS}$"
KTr_es_430: @ gKUseText_PowderQty
	.string "Polvo: {STR_VAR_1}{PAUSE_UNTIL_PRESS}$"
KTr_es_431: @ gKUseText_BootedUpTM
	.string "Encendiste una MT.$"
KTr_es_432: @ gKUseText_BootedUpHM
	.string "Encendiste una MO.$"
KTr_es_433: @ gKUseText_TMHMContainedVar1
	.string "Contiene:\n{STR_VAR_1}.\p¿Le enseñas {STR_VAR_1}\na un Pokémon?$"
KTr_es_434: @ gKUseText_UsedVar2WildLured
	.string "{PLAYER} usó:\n{STR_VAR_2}.\pAtraerá a los Pokémon salvajes.{PAUSE_UNTIL_PRESS}$"
KTr_es_435: @ gKUseText_UsedVar2WildRepelled
	.string "{PLAYER} usó:\n{STR_VAR_2}.\pAlejará a los Pokémon salvajes.{PAUSE_UNTIL_PRESS}$"
KTr_es_436: @ gKUseText_PlayedPokeFluteCatchy
	.string "Tocaste la Poké Flauta.\p¡Qué melodía tan pegadiza!{PAUSE_UNTIL_PRESS}$"
KTr_es_437: @ gKUseText_PlayedPokeFlute
	.string "Tocaste la Poké Flauta.$"
KTr_es_438: @ gKUseText_PokeFluteAwakenedMon
	.string "La Poké Flauta despertó a los\nPokémon dormidos.{PAUSE_UNTIL_PRESS}$"
KTr_es_439: @ gKUseText_CantThrowPokeBall_TwoMons
	.string "¡No puedes lanzar la Ball!\n¡Hay dos Pokémon!\p$"
KTr_es_440: @ gKUseText_CantThrowPokeBall_SemiInvulnerable
	.string "¡No puedes lanzar la Ball!\n¡No se ve a ningún Pokémon!\p$"
KTr_es_441: @ gKUseText_CantThrowPokeBall_Disabled
	.string "¡Ahora no puedes usar\nPoké Balls!\p$"
KTr_es_442: @ gText_ReturnToVar1
	.string "Volver\n{STR_VAR_1}.$"
KTr_es_443: @ gText_TheField
	.string "al mapa$"
KTr_es_444: @ gText_TheBattle
	.string "al combate$"
KTr_es_445: @ gText_ThePokemonList
	.string "al equipo$"
KTr_es_446: @ gText_TheShop
	.string "a la tienda$"
KTr_es_447: @ gText_ThePC
	.string "al PC$"
KTr_es_448: @ gText_CantWriteMail
	.string "Aquí no puedes\nescribir cartas.$"
KTr_es_449: @ gText_Var1CantBeHeld
	.string "No se puede llevar: {STR_VAR_1}.$"
KTr_es_450: @ gText_CantBuyKeyItem
	.string "¿{STR_VAR_2}? Oh, no.\nEso no puedo comprarlo.{PAUSE_UNTIL_PRESS}$"
KTr_es_451: @ gText_HowManyToSell
	.string "¿{STR_VAR_2}?\n¿Cuántas unidades quieres vender?$"
KTr_es_452: @ gText_ICanPayVar1
	.string "Puedo pagarte {STR_VAR_1}¥.\n¿Te parece bien?$"
KTr_es_453: @ gText_TurnedOverVar1ForVar2
	.string "Entregaste {STR_VAR_2}\ny recibiste {STR_VAR_1}¥.$"
KTr_es_454: @ gKItemText_Var1CantBeHeldHere
	.string "Aquí no se puede llevar:\n{STR_VAR_1}.$"
KTr_es_455: @ gKItemText_DepositHowManyVar1
	.string "¿Cuántos guardas?\n{STR_VAR_1}$"
KTr_es_456: @ gKItemText_DepositedVar2Var1s
	.string "Guardaste {STR_VAR_2}:\n{STR_VAR_1}.$"
KTr_es_457: @ gKItemText_NoRoomForItems
	.string "No queda sitio\npara guardar.$"
KTr_es_458: @ gKItemText_CantStoreImportantItems
	.string "¡Los objetos clave\nno se guardan en\nel PC!$"
KTr_es_459: @ gKItemText_NothingToSort
	.string "¡No hay nada que ordenar!$"
KTr_es_460: @ gKItemText_SortItemsHow
	.string "¿Cómo los ordenas?$"
KTr_es_461: @ gKItemText_ItemsSorted
	.string "¡Ordenados por {STR_VAR_1}!$"
KTr_es_462: @ gKShopText_Title
	.string "Tienda$"
KTr_es_463: @ gKShopText_Have
	.string "Tienes$"
KTr_es_464: @ gKShopText_Exit
	.string "Salir$"
KTr_es_465: @ gKShopText_HowMany
	.string "¿Cuántos?$"
KTr_es_466: @ gKShopText_Total
	.string "Total$"
KTr_es_467: @ gKShopText_SoldOut
	.string "Agotado$"
KTr_es_468: @ gKShopText_NoMoney
	.string "No tienes suficiente dinero.$"
KTr_es_469: @ gKShopText_IsSoldOut
	.string "Ese artículo está agotado.$"
KTr_es_470: @ gKShopText_Confirm
	.string "¿{STR_VAR_1} x{STR_VAR_2} por {STR_VAR_3}?$"
KTr_es_471: @ gKShopText_Thanks
	.string "¡Muchas gracias!$"
KTr_es_472: @ gKShopText_NoRoom
	.string "No queda sitio en la mochila.$"
KTr_es_473: @ gKShopText_Sent
	.string "Te lo enviaremos al PC de casa.$"
KTr_es_474: @ gKShopText_NoRoomDecor
	.string "No te caben más de ese tipo.$"
KTr_es_475: @ gKShopText_Gift
	.string "¡De regalo, {STR_VAR_1} Honor Ball!$"
KTr_es_476: @ gKStarterText_Choose
	.string "¡Abedul está en apuros! ¡Elige!$"
KTr_es_477: @ gKStarterText_Confirm
	.string "¿Eliges a {STR_VAR_1}?$"
KTr_es_478: @ gKClockText_Title
	.string "Reloj$"
KTr_es_479: @ gKClockText_Hour
	.string "Hora$"
KTr_es_480: @ gKClockText_Am
	.string "a.m.$"
KTr_es_481: @ gKClockText_Pm
	.string "p.m.$"
KTr_es_482: @ gKClockText_Morning
	.string "Mañana$"
KTr_es_483: @ gKClockText_Day
	.string "Día$"
KTr_es_484: @ gKClockText_Evening
	.string "Tarde$"
KTr_es_485: @ gKClockText_Night
	.string "Noche$"
KTr_es_486: @ gKClockText_Now
	.string "La hora de ahora$"
KTr_es_487: @ gKClockText_SetIt
	.string "Ajusta el reloj$"
KTr_es_488: @ gKClockText_Done
	.string "Listo$"
KTr_es_489: @ gKClockText_IsIt
	.string "¿Queda en {STR_VAR_1}?$"
KTr_es_490: @ gKStarterText_Category1
	.string "Geco Bosque$"
KTr_es_491: @ gKStarterText_Category2
	.string "Polluelo$"
KTr_es_492: @ gKStarterText_Category3
	.string "Pez Lodo$"
KTr_es_493: @ gKShopText_Left
	.string "Te queda$"
KTr_es_494: @ gKShopText_Free
	.string "Gratis$"
KTr_es_495: @ gKShopText_BuyIt
	.string "¿Lo compras?$"
KTr_es_496: @ gKBattle_ChooseTarget
	.string "Elige un objetivo$"
KTr_es_497: @ gKMapText_Map
	.string "Mapa$"
KTr_es_498: @ gKMapText_Fly
	.string "Volar$"
KTr_es_499: @ gKBattle_MegaEvolve
	.string "Megaevolucionar$"
KTr_es_500: @ gKBattle_ChoosePokemon
	.string "Elige un Pokémon$"
KTr_es_501: @ gKKeyText_View
	.string "Ver$"
KTr_es_502: @ gKBattle_EffSuper
	.string "Muy eficaz$"
KTr_es_503: @ gKBattle_EffNormal
	.string "Eficaz$"
KTr_es_504: @ gKBattle_EffNotVery
	.string "Poco eficaz$"
KTr_es_505: @ gKBattle_EffNone
	.string "No afecta$"
KTr_es_506: @ gKBattle_Lv
	.string "Lv$"
KTr_es_507: @ LittlerootTown_Text_OurNewHomeLetsGoInside
	.string "MAMÁ: ¡{PLAYER}, cariño, ya llegamos!\pDebe de cansar mucho viajar con\nnuestras cosas en el camión.\pBueno, esta es VILLA RAÍZ.\p¿Qué te parece? ¡Es nuestro nuevo\nhogar!\pTiene su encanto y parece un sitio\ncómodo para vivir, ¿no crees?\pY tendrás tu propia habitación,\n{PLAYER}. ¡Vamos adentro!$"
KTr_es_508: @ LittlerootTown_Text_WaitPlayer
	.string "MAMÁ: ¡Espera, {PLAYER}!$"
KTr_es_509: @ LittlerootTown_Text_WearTheseRunningShoes
	.string "MAMÁ: ¡{PLAYER}! ¡{PLAYER}! ¿Te\npresentaste al PROF. ABEDUL?\p¡Oh! ¡Qué POKéMON tan adorable! ¿Te lo\ndio el PROF. ABEDUL? ¡Qué amable!\pSe nota que sales a tu padre. ¡Los\nPOKéMON y tú hacen buena pareja!\p¡Toma, cariño! Si vas a salir de\naventura, ponte estas DEPORTIVAS.\p¡Irás mucho más rápido con ellas!$"
KTr_es_510: @ LittlerootTown_Text_SwitchShoesWithRunningShoes
	.string "{PLAYER} se puso las DEPORTIVAS.$"
KTr_es_511: @ LittlerootTown_Text_ExplainRunningShoes
	.string "MAMÁ: {PLAYER}, los zapatos traen\ninstrucciones.\p“¡Mantén pulsado el botón B con las\nDEPORTIVAS puestas para correr a toda\lvelocidad!\p“¡Póntelas y sal a recorrer el mundo!”$"
KTr_es_512: @ LittlerootTown_Text_ComeHomeIfAnythingHappens
	.string "… … … … … … … …\pQuién diría que ya tienes tu propio\nPOKéMON… Tu padre se pondrá muy\lcontento.\p… Pero ten cuidado, por favor. Si pasa\nalgo, vuelve a casa.\p¡Ánimo, cariño, ve por ellos!$"
KTr_es_513: @ LittlerootTown_Text_BirchSpendsDaysInLab
	.string "El PROF. ABEDUL pasa días enteros en su\nLABORATORIO y de pronto se va al campo\la seguir investigando…\p¿Cuándo pasa tiempo en su casa?$"
KTr_es_514: @ LittlerootTown_Text_CanYouGoSeeWhatsHappening
	.string "¡Eh, hola!\p¡Hay POKéMON que dan miedo ahí fuera!\n¡Se oyen sus gritos!\pQuiero ir a ver qué ocurre, pero no\ntengo ningún POKéMON…\p¿Puedes ir tú a ver qué pasa?$"
KTr_es_515: @ LittlerootTown_Text_YouSavedBirch
	.string "¡Salvaste al PROF. ABEDUL! ¡Qué alegría!$"
KTr_es_516: @ LittlerootTown_Text_GoodLuckCatchingPokemon
	.string "¿Vas a atrapar POKéMON? ¡Buena suerte!$"
KTr_es_517: @ LittlerootTown_Text_TownSign
	.string "VILLA RAÍZ\n“Un pueblo que no se tiñe de ningún\lcolor.”$"
KTr_es_518: @ LittlerootTown_Text_ProfBirchsLab
	.string "LABORATORIO POKéMON DEL PROF. ABEDUL$"
KTr_es_519: @ LittlerootTown_Text_PlayersHouse
	.string "CASA DE {PLAYER}$"
KTr_es_520: @ LittlerootTown_Text_ProfBirchsHouse
	.string "CASA DEL PROF. ABEDUL$"
KTr_es_521: @ LittlerootTown_Text_BirchSomethingToShowYouAtLab
	.string "PROF. ABEDUL: ¡Vaya, vaya, {PLAYER}! ¡Qué\nbuen trabajo hiciste!\pDesde que te vi supe que tenías algo\nespecial, pero esto no me lo esperaba.\pAh, sí. ¿Aún tienes la POKéDEX que te\ndi?\pQuiero enseñarte algo. Vamos a mi\nLABORATORIO.$"
KTr_es_522: @ LittlerootTown_Text_Lotad
	.string "Lotad: ¡Lo-lotad!$"
KTr_es_523: @ LittlerootTown_Text_Surskit
	.string "Surskit: Skiiit…$"
KTr_es_524: @ LittlerootTown_Text_Taillow
	.string "Taillow: ¡Taii, taillow!$"
KTr_es_525: @ LittlerootTown_Text_Skitty
	.string "Skitty: ¡Miaaa!$"
KTr_es_526: @ LittlerootTown_Text_Zigzagoon
	.string "Zigzagoon: ¡Zigzaag!$"
KTr_es_527: @ LittlerootTown_Text_Beautifly
	.string "Beautifly: Biu, biu.$"
KTr_es_528: @ InsideOfTruck_Text_BoxPrintedWithMonLogo
	.string "La caja lleva impreso un logotipo\nPOKéMON.\pEs de una empresa de mudanzas y\nreparto POKéMON.$"
KTr_es_529: @ Route101_Text_HelpMe
	.string "¡So-socorro!$"
KTr_es_530: @ Route101_Text_PleaseHelp
	.string "¡Hola! ¡Tú, ahí! ¡Por favor, ayúdame!\p¡En mi BOLSA! ¡Hay una POKé BALL!$"
KTr_es_531: @ Route101_Text_DontLeaveMe
	.string "¿A-Adónde vas? ¡No me dejes aquí!$"
KTr_es_532: @ Route101_Text_YouSavedMe
	.string "PROF. ABEDUL: Uf…\pEstudiaba a los POKéMON salvajes entre\nla hierba alta cuando ese me atacó.\pMe has salvado. ¡Muchas gracias!\p¿Eh?\p¡Anda, si eres {PLAYER}!\pEste no es sitio para charlar. Pásate\nluego por mi LABORATORIO POKéMON, ¿de\lacuerdo?$"
KTr_es_533: @ Route101_Text_TakeTiredPokemonToPokeCenter
	.string "Si tus POKéMON se cansan, llévalos a un\nCENTRO POKéMON.\pHay uno muy cerca, en PUEBLO ESCASO.$"
KTr_es_534: @ Route101_Text_WildPokemonInTallGrass
	.string "En la hierba alta te saldrán POKéMON\nsalvajes.\pSi quieres atrapar POKéMON, tienes que\nmeterte en la hierba alta y buscar.$"
KTr_es_535: @ Route101_Text_RouteSign
	.string "RUTA 101\n{UP_ARROW} PUEBLO ESCASO$"
KTr_es_536: @ Route101_Text_Taillow
	.string "Taillow: ¡Taii, taillow!$"
KTr_es_537: @ Route101_Text_Wurmple
	.string "Wurmple: Wurm…$"
KTr_es_538: @ Route101_Text_Lotad
	.string "Lotad: ¡Lo-lotad!$"
KTr_es_539: @ Route101_Text_Zigzagoon
	.string "Zigzagoon: ¡Zigzaag!$"
KTr_es_540: @ Route101_Text_Poochyena
	.string "Poochyena: Grrr… ¡Puch!$"
KTr_es_541: @ Route101_Text_TipsSign
	.string "PISTAS PARA ENTRENADORES\pLas repisas se saltan desde arriba. ¡A\nla vuelta te ahorras la hierba alta!$"
KTr_es_542: @ OldaleTown_Text_Zigzagoon
	.string "Zigzagoon: ¡Zigzaa!$"
KTr_es_543: @ OldaleTown_Text_Taillow
	.string "Taillow: ¡Taillow!$"
KTr_es_544: @ OldaleTown_Text_Skitty
	.string "Skitty: ¡Miaa!$"
KTr_es_545: @ OldaleTown_Text_SavingMyProgress
	.string "Quiero descansar un rato, así que estoy\nguardando mi partida.$"
KTr_es_546: @ OldaleTown_Text_IWorkAtPokemonMart
	.string "¡Hola! Trabajo en la TIENDA POKéMON.$"
KTr_es_547: @ OldaleTown_Text_ThisIsAPokemonMart
	.string "Ahora estamos dentro del CENTRO\nPOKéMON, a la derecha.\pVendemos de todo, incluidas las POKé\nBALLS para atrapar POKéMON.\pToma, te regalo esto de promoción.$"
KTr_es_548: @ OldaleTown_Text_PotionExplanation
	.string "La POCIÓN se usa en cualquier momento.\nA veces resulta más útil que un CENTRO\lPOKéMON.$"
KTr_es_549: @ OldaleTown_Text_WaitDontComeInHere
	.string "¡Aaah! ¡Espera! ¡No pases por aquí, por\nfavor!\p¡Acabo de encontrar las huellas de un\nPOKéMON muy raro!\pEspera a que termine de dibujarlas,\n¿sí?$"
KTr_es_550: @ OldaleTown_Text_DiscoveredFootprints
	.string "¡Acabo de encontrar las huellas de un\nPOKéMON muy raro!\pEspera a que termine de dibujarlas,\n¿sí?$"
KTr_es_551: @ OldaleTown_Text_FinishedSketchingFootprints
	.string "Ya terminé de dibujar las huellas de ese\nPOKéMON tan raro.\pPero resulta que eran mías…$"
KTr_es_552: @ OldaleTown_Text_MayLetsGoBack
	.string "AURA: ¡{PLAYER}! ¡Por aquí! ¡Volvamos\nrápido a casa!$"
KTr_es_553: @ OldaleTown_Text_BrendanLetsGoBack
	.string "BRUNO: Ya vuelvo al LABORATORIO de mi\npadre. {PLAYER}, tú también deberías\ldarte prisa.$"
KTr_es_554: @ OldaleTown_Text_TownSign
	.string "PUEBLO ESCASO\n“Donde todo empieza con poco.”$"
KTr_es_555: @ OldaleTown_House1_Text_LeftPokemonGoesOutFirst
	.string "Al empezar un combate sale primero el\nPOKéMON que está a la izquierda de la\llista.\pCuando tengas más POKéMON, prueba\ncambiar el orden de tu equipo.\pPuede darte ventaja.$"
KTr_es_556: @ OldaleTown_House2_Text_PokemonLevelUp
	.string "Los POKéMON que combaten acaban\nsubiendo de nivel y se hacen más\lfuertes.$"
KTr_es_557: @ OldaleTown_House2_Text_YoullGoFurtherWithStrongPokemon
	.string "Si tus POKéMON se hacen más fuertes,\npodrás llegar más lejos.$"
KTr_es_558: @ OldaleTown_PokemonCenter_1F_Text_TrainersCanUsePC
	.string "Los CENTROS ya no necesitan un PC.\n¡Ahora lo llevas contigo!\pAbre tu menú y pulsa SELECT para ver\ntus CAJAS POKéMON.\pPero no en los GIMNASIOS ni en la LIGA.\n¡Y solo un CENTRO cura a tus POKéMON!$"
KTr_es_559: @ OldaleTown_PokemonCenter_1F_Text_BoxesWithPokedex
	.string "Los CENTROS ya no necesitan un PC.\pCuando el PROF. ABEDUL te dé una\nPOKéDEX, llevarás tus CAJAS contigo.$"
KTr_es_560: @ OldaleTown_PokemonCenter_1F_Text_PokemonCentersAreGreat
	.string "¡Los CENTROS POKéMON son geniales!\pPuedes venir cuanto quieras y todo es\ngratis. ¡No hay de qué preocuparse!$"
KTr_es_561: @ OldaleTown_PokemonCenter_1F_Text_WirelessClubNotAvailable
	.string "Hace poco abrieron el CLUB INALÁMBRICO\nPOKéMON en el piso de arriba.\pPero dicen que aún lo están ajustando.$"
KTr_es_562: @ OldaleTown_PokemonCenter_1F_Text_TradedInWirelessClub
	.string "Hace poco abrieron el CLUB INALÁMBRICO\nPOKéMON en el piso de arriba.\pYo ya intercambié POKéMON allí.$"
KTr_es_563: @ OldaleTown_Mart_Text_PokeBallsAreSoldOut
	.string "El dependiente dice que no queda\nninguna. No puedo comprar POKé BALLS.$"
KTr_es_564: @ OldaleTown_Mart_Text_ImGoingToBuyPokeBalls
	.string "¡Voy a comprar un montón de POKé BALLS\ny a atrapar un montón de POKéMON!$"
KTr_es_565: @ OldaleTown_Mart_Text_RestoreHPWithPotion
	.string "Si un POKéMON se queda sin PS, se\ndebilita y no puede combatir.\pPara evitarlo, recupera sus PS con una\nPOCIÓN.$"
KTr_es_566: @ PlayersHouse_1F_Text_IsntItNiceInHere
	.string "MAMÁ: ¿Ves, {PLAYER}? ¿No es bonita\ntambién por dentro?$"
KTr_es_567: @ PlayersHouse_1F_Text_MoversPokemonGoSetClock
	.string "Los POKéMON de la mudanza lo cargan\ntodo y luego limpian. ¡Qué cómodo!\p{PLAYER}, tu habitación está arriba. ¡Ve\na verla, cariño!\pPAPÁ te compró un reloj nuevo para\ncelebrar la mudanza. ¡No olvides ponerlo\len hora!$"
KTr_es_568: @ PlayersHouse_1F_Text_ArentYouInterestedInRoom
	.string "MAMÁ: ¿Y bien, {PLAYER}?\p¿No tienes ganas de ver tu propia\nhabitación?$"
KTr_es_569: @ PlayersHouse_1F_Text_GoSetTheClock
	.string "MAMÁ: {PLAYER}.\pVe a poner en hora el reloj de tu\nhabitación, cariño.$"
KTr_es_570: @ PlayersHouse_1F_Text_OhComeQuickly
	.string "MAMÁ: ¡Oh! ¡{PLAYER}, {PLAYER}! ¡Corre,\nven!$"
KTr_es_571: @ PlayersHouse_1F_Text_MaybeDadWillBeOn
	.string "MAMÁ: ¡Mira! ¡Es el GIMNASIO de CIUDAD\nPETALIA! ¡Quizá salga PAPÁ!$"
KTr_es_572: @ PlayersHouse_1F_Text_ItsOverWeMissedHim
	.string "MAMÁ: Oh… Ya terminó.\pCreo que salió PAPÁ, pero nos lo\nperdimos. Qué pena.$"
KTr_es_573: @ PlayersHouse_1F_Text_GoIntroduceYourselfNextDoor
	.string "Ah, sí. Un amigo de PAPÁ vive en el\npueblo.\pEs el PROF. ABEDUL.\pVive en la casa de al lado, así que ve a\npresentarte.$"
KTr_es_574: @ PlayersHouse_1F_Text_SeeYouHoney
	.string "MAMÁ: ¡Hasta luego, cariño!$"
KTr_es_575: @ PlayersHouse_1F_Text_DidYouMeetProfBirch
	.string "MAMÁ: ¿Ya te presentaste al PROF.\nABEDUL?$"
KTr_es_576: @ PlayersHouse_1F_Text_YouShouldRestABit
	.string "MAMÁ: ¿Cómo te va, {PLAYER}? Se te nota\nel cansancio.\pCreo que deberías descansar un poco.$"
KTr_es_577: @ PlayersHouse_1F_Text_TakeCareHoney
	.string "MAMÁ: ¡Cuídate mucho, cariño!$"
KTr_es_578: @ PlayersHouse_1F_Text_GotDadsBadgeHeresSomethingFromMom
	.string "MAMÁ: ¿Y eso? ¿PAPÁ te dio esa MEDALLA?\p¡Pues aquí tienes algo de tu MAMÁ!$"
KTr_es_579: @ PlayersHouse_1F_Text_DontPushYourselfTooHard
	.string "No te esfuerces demasiado, cariño.\nSiempre puedes volver a casa.\p¡Ánimo!$"
KTr_es_580: @ PlayersHouse_1F_Text_IsThatAPokenav
	.string "MAMÁ: ¿Qué es eso, cariño? ¿Un POKéNAV?\n¿Te lo dio alguien de DEVON?\pPues oye, ¿por qué no registras a tu\nmadre?\p… … …$"
KTr_es_581: @ PlayersHouse_1F_Text_RegisteredMom
	.string "MAMÁ quedó registrada en el POKéNAV.$"
KTr_es_582: @ PlayersHouse_1F_Text_Vigoroth1
	.string "¡Fuguiiiih!$"
KTr_es_583: @ PlayersHouse_1F_Text_Vigoroth2
	.string "Hugoh, ugo ugo…$"
KTr_es_584: @ PlayersHouse_1F_Text_ReportFromPetalburgGym
	.string "REPORTERA: … Y hasta aquí nuestro\nreportaje desde el GIMNASIO de CIUDAD\lPETALIA.$"
KTr_es_585: @ PlayersHouse_1F_Text_TheresAMovieOnTV
	.string "En la tele ponen una película.\pDos hombres bailan sobre las teclas de\nun piano enorme.\p¡Mejor me pongo en marcha!$"
KTr_es_586: @ PlayersHouse_1F_Text_RunningShoesManual
	.string "Son las instrucciones de las\nDEPORTIVAS.\p“Mantén pulsado el botón B para correr\ncon las DEPORTIVAS puestas.\p“¡Átate bien los cordones y échate a\ncorrer por los caminos!”$"
KTr_es_587: @ PlayersHouse_1F_Text_TicketFromBrineyCameForYou
	.string "PAPÁ: ¿Mmm?\p¡Pero si es {PLAYER}!\pHacía mucho que no te veía. Pareces…\nmás fuerte, no sé.\pEsa impresión me das. ¡Pero tu viejo aún\nno se rinde!\pAh, sí, tengo algo para ti. Te lo manda\nun tal SR. ARENQUE.$"
KTr_es_588: @ PlayersHouse_1F_Text_PortsInSlateportLilycove
	.string "PAPÁ: Mmm, ¿un TICKET para un ferri?\pSi no recuerdo mal, hay puertos en\nCIUDAD PORTUAL y CIUDAD CALAGUA.$"
KTr_es_589: @ PlayersHouse_1F_Text_BetterGetBackToGym
	.string "Será mejor que vuelva al GIMNASIO de\nCIUDAD PETALIA.\pMAMÁ, gracias por cuidar de la casa\nmientras no estoy.$"
KTr_es_590: @ PlayersHouse_1F_Text_DadShouldStayLonger
	.string "MAMÁ: Ay, tu PAPÁ…\pVuelve a casa después de tanto tiempo\ny solo habla de POKéMON.\pDebería relajarse y quedarse un poco\nmás.$"
KTr_es_591: @ PlayersHouse_1F_Text_IsThatABreakingStory
	.string "MAMÁ: ¿Es una noticia de última hora?$"
KTr_es_592: @ PlayersHouse_1F_Text_LatiEmergencyNewsFlash
	.string "¡Interrumpimos la programación por una\nnoticia de última hora!\pEn varios lugares de HOENN han visto\nvolar un POKéMON de color BZZT…\pPor ahora se desconoce qué POKéMON es.\pContinuamos con la película.$"
KTr_es_593: @ PlayersHouse_1F_Text_WhatColorDidTheySay
	.string "MAMÁ: {PLAYER}, ¿lo oíste?\p¿De qué color dijo el locutor que era\nese POKéMON?$"
KTr_es_594: @ PlayersHouse_1F_Text_StillUnknownPokemon
	.string "MAMÁ: ¡Qué cosas! Todavía quedan\nPOKéMON desconocidos.$"
KTr_es_595: @ PlayersHouse_2F_Text_ClockIsStopped
	.string "El reloj está parado…\p¡Mejor lo pongo en hora!$"
KTr_es_596: @ PlayersHouse_2F_Text_HowDoYouLikeYourRoom
	.string "MAMÁ: {PLAYER}, ¿te gusta tu nueva\nhabitación?\p¡Bien! ¡Está todo muy ordenado!\pAbajo también terminaron de colocarlo\ntodo.\p¡Qué prácticos son los POKéMON de\nmudanzas!\pAh, comprueba que no falte nada en tu\nescritorio.$"
KTr_es_597: @ PlayersHouse_2F_Text_Notebook
	.string "{PLAYER} abrió el cuaderno.\pREGLA DE AVENTURA N.º 1\nAbre el MENÚ con START.\pREGLA DE AVENTURA N.º 2\nAnota tu progreso con GUARDAR.\pEl resto de las páginas está en blanco…$"
KTr_es_598: @ Common_Text_LookCloserAtMap
	.string "{PLAYER} miró de cerca el mapa de\n{REGION}.$"
KTr_es_599: @ PlayersHouse_2F_Text_ItsAGameCube
	.string "Es una Nintendo GameCube.\pTiene conectada una Game Boy Advance\nque hace de mando.$"
KTr_es_600: @ RivalsHouse_1F_Text_OhYoureTheNewNeighbor
	.string "Oh, hola. ¿Y tú eres…?\p… … … … … … … … …\p¡Ah, eres {PLAYER}, de la casa de al lado!\n¡Hola!\p{STR_VAR_1} tiene más o menos tu edad.\pLe hacía mucha ilusión conocer a\nalguien nuevo.\pCreo que está arriba.$"
KTr_es_601: @ RivalsHouse_1F_Text_LikeChildLikeFather
	.string "De tal palo, tal astilla.\pA mi marido le vuelven loco los POKéMON,\nigual que a {RIVAL}.\pSi no está en su LABORATORIO, andará\ngateando por la hierba.$"
KTr_es_602: @ RivalsHouse_1F_Text_TooBusyToNoticeVisit
	.string "¡Ay, {RIVAL}!\pCon tantos POKéMON en la cabeza, ni se\nha enterado de tu visita, {PLAYER}.$"
KTr_es_603: @ RivalsHouse_1F_Text_WentOutToRoute103
	.string "Vaya, {RIVAL} se fue hace un momento a\nla RUTA 103.\pDe tal palo, tal astilla. {RIVAL} no\naguanta en casa.$"
KTr_es_604: @ RivalsHouse_1F_Text_ShouldGoHomeEverySoOften
	.string "Me parece maravilloso viajar con\nPOKéMON.\pPero pasa por casa de vez en cuando\npara que tu madre sepa que estás bien.\pQuizá no lo diga, pero seguro que se\npreocupa por ti, {PLAYER}.$"
KTr_es_605: @ RivalsHouse_1F_Text_MayWhoAreYou
	.string "¿Eh? ¿Qui-Quién eres?\p… … … … … … … …\pAh, eres {PLAYER}. Así que la mudanza\nera hoy.\pEsto… Yo soy AURA. ¡Encantada!\pYo… Sueño con hacerme amiga de POKéMON\nde todo el mundo.\pMi padre, el PROF. ABEDUL, me habló de ti,\n{PLAYER}.\pEsperaba que fueras amable y que\npudiéramos llevarnos bien.\pQué tonta, ¿verdad? Si acabamos de\nconocernos, {PLAYER}.\pJejeje…\p¡Oh, no! ¡Se me olvidaba!\p¡Tenía que ayudar a papá a atrapar\nPOKéMON salvajes!\p¡Nos vemos luego, {PLAYER}!$"
KTr_es_606: @ RivalsHouse_1F_Text_BrendanWhoAreYou
	.string "¡Eh! Tú…\p¿Quién eres?\pAh, eres {PLAYER}, ¿no? Se mudaron aquí\nal lado, ¿verdad?\pNo sabía que fueras una chica.\pMi padre, el PROF. ABEDUL, dijo que venía\nla familia de un LÍDER DE GIMNASIO. Me\limaginé a un chico.\pYo me llamo BRUNO. ¡Hola, vecina!\p¿Eh? Oye, {PLAYER}, ¿no tienes ningún\nPOKéMON?\p¿Quieres que vaya a atraparte uno?\pAy, se me olvidaba…\pTengo que ayudar a mi padre a atrapar\nPOKéMON salvajes.\pOtro día será, ¿sí?$"
KTr_es_607: @ RivalsHouse_1F_Text_DoYouHavePokemon
	.string "¡Hola, somos vecinos!\p¿Ya tienes tu propio POKéMON?$"
KTr_es_608: @ RivalsHouse_2F_Text_MayWhoAreYou
	.string "¿Eh? ¿Qui-Quién eres?\p… … … … … … … …\pAh, eres {PLAYER}. Así que la mudanza\nera hoy.\pEsto… Yo soy AURA. ¡Encantada!\pYo… Sueño con hacerme amiga de POKéMON\nde todo el mundo.\pMi padre, el PROF. ABEDUL, me habló de ti,\n{PLAYER}.\pEsperaba que fueras amable y que\npudiéramos llevarnos bien.\pQué tonta, ¿verdad? Si acabamos de\nconocernos, {PLAYER}.\pJejeje…\p¡Oh, no! ¡Se me olvidaba!\p¡Tenía que ayudar a papá a atrapar\nPOKéMON salvajes!\p¡Nos vemos luego, {PLAYER}!$"
KTr_es_609: @ RivalsHouse_2F_Text_MayGettingReady
	.string "¡POKéMON recuperados! Los objetos,\nlistos, y…$"
KTr_es_610: @ RivalsHouse_2F_Text_BrendanWhoAreYou
	.string "¡Eh! Tú…\p¿Quién eres?\pAh, eres {PLAYER}, ¿no? Se mudaron aquí\nal lado, ¿verdad?\pNo sabía que fueras una chica.\pMi padre, el PROF. ABEDUL, dijo que venía\nla familia de un LÍDER DE GIMNASIO. Me\limaginé a un chico.\pYo me llamo BRUNO. ¡Hola, vecina!\p¿Eh? Oye, {PLAYER}, ¿no tienes ningún\nPOKéMON?\p¿Quieres que vaya a atraparte uno?\pAy, se me olvidaba…\pTengo que ayudar a mi padre a atrapar\nPOKéMON salvajes.\pOtro día será, ¿sí?$"
KTr_es_611: @ RivalsHouse_2F_Text_BrendanGettingReady
	.string "POKéMON recuperados… Los objetos,\nguardados, y…$"
KTr_es_612: @ RivalsHouse_2F_Text_ItsRivalsPokeBall
	.string "¡Es la POKé BALL de {RIVAL}!\pMejor la dejo donde está.$"
KTr_es_613: @ RivalsHouse_2F_Text_MayJustCheckingMyPokedex
	.string "AURA: ¡{PLAYER}!\pEstaba revisando mi POKéDEX.\pAún hay muchos POKéMON que he visto,\npero no he atrapado.\pY creo que otros muchos van a\nevolucionar.\p¿Adónde podría ir ahora a atrapar\nPOKéMON?$"
KTr_es_614: @ RivalsHouse_2F_Text_MayWhereShouldIGoNext
	.string "AURA: ¿Adónde podría ir ahora a atrapar\nPOKéMON?\pSería gracioso que nos encontráramos\npor ahí, ¿eh, {PLAYER}?$"
KTr_es_615: @ RivalsHouse_2F_Text_BrendanJustCheckingMyPokedex
	.string "BRUNO: Anda, si es {PLAYER}.\pEstaba echando un vistazo a mi\nPOKéDEX.\pYa sé que me faltan muchos POKéMON,\npero no tiene mala pinta.\pAl verla me entran ganas de volver a los\ncaminos.$"
KTr_es_616: @ RivalsHouse_2F_Text_BrendanWhereShouldIGoNext
	.string "BRUNO: No sé adónde ir ahora a atrapar\nPOKéMON.\pOye, {PLAYER}, si te veo por ahí mientras\nlos busco, podemos tener un combate.$"
KTr_es_617: @ LittlerootTown_ProfessorBirchsLab_Text_BirchAwayOnFieldwork
	.string "¿Eh? ¿El PROF. ABEDUL?\pEstá haciendo trabajo de campo, o sea\nque no está aquí.\pAh, te explico lo que es eso.\pConsiste en estudiar las cosas en la\nnaturaleza, en prados y montañas, y no\len un laboratorio.\pAl PROF. no le va el papeleo. Prefiere\nsalir y vivir las cosas antes que leerlas\laquí.$"
KTr_es_618: @ LittlerootTown_ProfessorBirchsLab_Text_BirchIsntOneForDeskWork
	.string "Al PROF. no le va el papeleo. Prefiere\nsalir y vivir las cosas antes que leerlas\laquí.$"
KTr_es_619: @ LittlerootTown_ProfessorBirchsLab_Text_BirchEnjoysRivalsHelpToo
	.string "El PROF. ABEDUL estudia dónde y cómo\nviven los POKéMON.\pTambién le encanta que {RIVAL} le ayude.\nSe quieren mucho.$"
KTr_es_620: @ LittlerootTown_ProfessorBirchsLab_Text_LikeYouToHavePokemon
	.string "PROF. ABEDUL: Bueno, {PLAYER}.\pTu padre me ha hablado mucho de ti.\pMe dijo que aún no tienes tu propio\nPOKéMON.\p¡Pero en el combate de antes te\ndesenvolviste de maravilla!\p¡Está claro que llevas la sangre de tu\npadre!\pAh, sí. Para darte las gracias por el\nrescate, quiero que te quedes con el\lPOKéMON que usaste.\p¡{PLAYER} recibió a {STR_VAR_1}!$"
KTr_es_621: @ LittlerootTown_ProfessorBirchsLab_Text_WhyNotGiveNicknameToMon
	.string "PROF. ABEDUL: Ya que estamos, ¿por qué\nno le pones un mote a {STR_VAR_1}?$"
KTr_es_622: @ LittlerootTown_ProfessorBirchsLab_Text_MightBeGoodIdeaToGoSeeRival
	.string "PROF. ABEDUL: Si te esfuerzas y ganas\nexperiencia, llegarás muy lejos como\lENTRENADOR.\p{RIVAL} también estudia a los POKéMON\nmientras me ayuda.\p{PLAYER}, ¿no crees que sería buena\nidea ir a ver a {RIVAL}?$"
KTr_es_623: @ LittlerootTown_ProfessorBirchsLab_Text_GetRivalToTeachYou
	.string "PROF. ABEDUL: ¡Genial! {RIVAL} también\nse alegrará.\pQue {RIVAL} te enseñe lo que significa\nser ENTRENADOR.$"
KTr_es_624: @ LittlerootTown_ProfessorBirchsLab_Text_DontBeThatWay
	.string "PROF. ABEDUL: Vamos, no seas así.\nDeberías ir a ver a {RIVAL}.$"
KTr_es_625: @ LittlerootTown_ProfessorBirchsLab_Text_BirchRivalGoneHome
	.string "PROF. ABEDUL: ¿{RIVAL}? Creo que se fue\na casa.\pO quizá ande otra vez gateando por la\nhierba alta…\pSi tú o tus POKéMON se cansan,\ndescansen un poco en casa.$"
KTr_es_626: @ LittlerootTown_ProfessorBirchsLab_Text_HeardYouBeatRivalTakePokedex
	.string "PROF. ABEDUL: ¡Ah, hola, {PLAYER}!\pMe enteré de que venciste a {RIVAL} a la\nprimera. ¡Excelente!\p{RIVAL} me ayuda con mi investigación\ndesde hace mucho tiempo.\pYa tiene mucha experiencia como\nENTRENADOR.\pToma, {PLAYER}. Encargué esta POKéDEX\npara investigar, pero creo que debe ser\ltuya.$"
KTr_es_627: @ LittlerootTown_ProfessorBirchsLab_Text_ReceivedPokedex
	.string "¡{PLAYER} recibió la POKéDEX!$"
KTr_es_628: @ LittlerootTown_ProfessorBirchsLab_Text_ExplainPokedex
	.string "PROF. ABEDUL: La POKéDEX es un aparato\nmuy avanzado que registra solo cada\lPOKéMON que ves o atrapas.\p{RIVAL} la lleva siempre encima.\pCuando atrapa un POKéMON raro y lo\nregistra, viene a buscarme al campo\lpara enseñármelo.$"
KTr_es_629: @ LittlerootTown_ProfessorBirchsLab_Text_CountlessPokemonAwait
	.string "PROF. ABEDUL: ¡Te esperan incontables\nPOKéMON!\p¡Ay, ya me pica otra vez el gusanillo de\nsalir al campo!$"
KTr_es_630: @ LittlerootTown_ProfessorBirchsLab_Text_MayGotPokedexTooTakeThese
	.string "AURA: ¡Guau, {PLAYER}! ¡Tú también\ntienes una POKéDEX!\p¡Qué bien! ¡Como yo! ¡También tengo algo\npara ti!$"
KTr_es_631: @ LittlerootTown_ProfessorBirchsLab_Text_CatchCutePokemonWithPokeBalls
	.string "AURA: ¡Es divertido tener muchos\nPOKéMON!\pVoy a buscar por todas partes, porque\nquiero tener POKéMON distintos.\p¡Si encuentro alguno lindo, lo atraparé\ncon una POKé BALL!$"
KTr_es_632: @ LittlerootTown_ProfessorBirchsLab_Text_OhYourBagsFull
	.string "¿Oh? Tienes la BOLSA llena.$"
KTr_es_633: @ LittlerootTown_ProfessorBirchsLab_Text_MayWhereShouldIGoNext
	.string "AURA: ¿Adónde podría ir ahora a buscar\nPOKéMON?$"
KTr_es_634: @ LittlerootTown_ProfessorBirchsLab_Text_BrendanGotPokedexTooTakeThese
	.string "BRUNO: Vaya… Así que tú también tienes\nuna POKéDEX.\pPues toma, te doy esto.$"
KTr_es_635: @ LittlerootTown_ProfessorBirchsLab_Text_CatchCoolPokemonWithPokeBalls
	.string "BRUNO: Es más divertido tener un montón\nde POKéMON, ¿sabes?\pVoy a explorar por todas partes para\nencontrar POKéMON distintos.\pSi encuentro alguno genial, intentaré\natraparlo con una POKé BALL.$"
KTr_es_636: @ LittlerootTown_ProfessorBirchsLab_Text_HeyYourBagsFull
	.string "Oye, tienes la BOLSA llena.$"
KTr_es_637: @ LittlerootTown_ProfessorBirchsLab_Text_BrendanWhereShouldIGoNext
	.string "BRUNO: ¿Dónde busco POKéMON ahora…?$"
KTr_es_638: @ LittlerootTown_ProfessorBirchsLab_Text_SeriousLookingMachine
	.string "Es una máquina muy seria. El PROF. la\nusará para investigar.$"
KTr_es_639: @ LittlerootTown_ProfessorBirchsLab_Text_PCUsedForResearch
	.string "Es un PC para investigar. Mejor no\ntocarlo.$"
KTr_es_640: @ LittlerootTown_ProfessorBirchsLab_Text_CrammedWithBooksOnPokemon
	.string "Está lleno de libros sobre POKéMON.$"
KTr_es_641: @ LittlerootTown_ProfessorBirchsLab_Text_BookTooHardToRead
	.string "Es un libro demasiado difícil.$"
KTr_es_642: @ LittlerootTown_ProfessorBirchsLab_Text_OtherRegionsUpgradeToNational
	.string "PROF. ABEDUL: Bien…\p{PLAYER} y {RIVAL}, los dos me han\nayudado a estudiar a los POKéMON.\pGracias a ustedes están saliendo a la\nluz datos nuevos.\pParece que en HOENN también hay\nPOKéMON de otras regiones.\pEso demuestra lo rica y variada que es\nla naturaleza de HOENN.\pPor eso creo que debo actualizar sus\nPOKéDEX al MODO NACIONAL.\pA ver, déjenme sus POKéDEX.$"
KTr_es_643: @ LittlerootTown_ProfessorBirchsLab_Text_MayUpgradeSoCool
	.string "AURA: ¡Jejeje!\p¡Qué bien que también actualicen mi\nPOKéDEX!\p¡Es gracias a todos los POKéMON que has\natrapado, {PLAYER}!$"
KTr_es_644: @ LittlerootTown_ProfessorBirchsLab_Text_BrendanYouCanThankMe
	.string "BRUNO: Recorrí todo HOENN buscando\nPOKéMON.\pDame las gracias por el MODO NACIONAL\nde la POKéDEX.\p¡Sí, qué suerte tienes, {PLAYER}!$"
KTr_es_645: @ LittlerootTown_ProfessorBirchsLab_Text_OkayAllDone
	.string "PROF. ABEDUL: ¡Muy bien, listo!$"
KTr_es_646: @ LittlerootTown_ProfessorBirchsLab_Text_PokedexUpgradedToNational
	.string "¡La POKéDEX de {PLAYER} pasó al MODO\nNACIONAL!$"
KTr_es_647: @ LittlerootTown_ProfessorBirchsLab_Text_GrassyPatchWaiting2
	.string "PROF. ABEDUL: Pero escucha. Ganaste la\nLIGA, pero tu viaje POKéMON no ha\lterminado.\pEl camino de los POKéMON no tiene final.\p¡En algún lugar hay un trozo de hierba\nque te espera!$"
KTr_es_648: @ LittlerootTown_ProfessorBirchsLab_Text_MayTakeBreakFromFieldwork
	.string "AURA: Creo que voy a dejar un tiempo el\ntrabajo de campo.\pMe quedaré aquí ayudando al PROF.$"
KTr_es_649: @ LittlerootTown_ProfessorBirchsLab_Text_BrendanTakeBreakFromFieldwork
	.string "BRUNO: Por ahora voy a descansar del\ntrabajo de campo.\pMe quedaré un tiempo aquí ayudando al\nPROF.$"
KTr_es_650: @ LittlerootTown_ProfessorBirchsLab_Text_CompletedDexChoosePokemon
	.string "PROF. ABEDUL: ¡Ah, {PLAYER}! Veamos tu\nPOKéDEX.\p… … … … … …\pSí, no cabe duda.\pDe verdad completaste la POKéDEX de\nHOENN.\pEs más que impresionante.\pTengo un regalo para ti.\pEs mi forma de agradecerte este\ntrabajo fantástico.\p¡Es un POKéMON raro que solo vive en\notra región!\p¡Puedes quedarte con uno de estos tres\nPOKéMON!$"
KTr_es_651: @ LittlerootTown_ProfessorBirchsLab_Text_CanHaveAnyOneOfRarePokemon
	.string "PROF. ABEDUL: ¡Son POKéMON raros que\nsolo viven en otra región!\p¡Puedes quedarte con uno de estos tres\nPOKéMON!$"
KTr_es_652: @ LittlerootTown_ProfessorBirchsLab_Text_YoullTakeCyndaquil
	.string "PROF. ABEDUL: ¡Te fijaste en CYNDAQUIL,\nel POKéMON de FUEGO!\p¡Tienes tan buen ojo como siempre!\pEntonces, ¿eliges a CYNDAQUIL?$"
KTr_es_653: @ LittlerootTown_ProfessorBirchsLab_Text_YoullTakeTotodile
	.string "PROF. ABEDUL: ¡Eliges a TOTODILE, el\nPOKéMON de AGUA!\pSabes escoger bien.\pEntonces, ¿te quedas con TOTODILE?$"
KTr_es_654: @ LittlerootTown_ProfessorBirchsLab_Text_YoullTakeChikorita
	.string "PROF. ABEDUL: ¡Eliges a CHIKORITA, el\nPOKéMON de PLANTA!\pSe nota que sabes lo que haces.\pEntonces, ¿te quedas con CHIKORITA?$"
KTr_es_655: @ LittlerootTown_ProfessorBirchsLab_Text_TakeYourTimeAllInvaluable
	.string "PROF. ABEDUL: Piénsalo con calma.\pLos tres son POKéMON muy valiosos.$"
KTr_es_656: @ LittlerootTown_ProfessorBirchsLab_Text_PickedFinePokemon
	.string "PROF. ABEDUL: ¡Ya veo! ¡Elegiste un\nPOKéMON estupendo!$"
KTr_es_657: @ LittlerootTown_ProfessorBirchsLab_Text_ReceivedJohtoStarter
	.string "¡{PLAYER} recibió a {STR_VAR_1} del PROF.\nABEDUL!$"
KTr_es_658: @ LittlerootTown_ProfessorBirchsLab_Text_NicknameJohtoStarter
	.string "¿Quieres ponerle un mote a {STR_VAR_1}?$"
KTr_es_659: @ LittlerootTown_ProfessorBirchsLab_Text_GrassyPatchWaiting
	.string "PROF. ABEDUL: Escucha, {PLAYER}.\nCompletaste la POKéDEX de HOENN, pero\ltu viaje POKéMON no ha terminado.\pEl camino de los POKéMON no tiene final.\p¡En algún lugar hay un trozo de hierba\nque te espera!$"
KTr_es_660: @ LittlerootTown_ProfessorBirchsLab_Text_BetterLeaveOthersAlone
	.string "Ya recibiste el POKéMON prometido.\nMejor deja en paz a los demás.$"
KTr_es_661: @ LittlerootTown_ProfessorBirchsLab_Text_DontHaveAnyRoomForPokemon
	.string "Oh, no tienes sitio para este POKéMON.$"
KTr_es_662: @ LittlerootTown_ProfessorBirchsLab_Text_MayWhatNextImStayingHere
	.string "AURA: {PLAYER}, después de esto… ¿Qué\nvas a hacer?\p¿Vas a seguir combatiendo para\nmejorar?\p¿O intentarás completar la POKéDEX\nNACIONAL?\pYo me quedo aquí ayudando al PROF.$"
KTr_es_663: @ LittlerootTown_ProfessorBirchsLab_Text_BrendanPreferCollectingSlowly
	.string "BRUNO: Más que coleccionar POKéMON,\nprefiero criar con calma al que elegí.$"
KTr_es_664: @ LittlerootTown_ProfessorBirchsLab_Text_MayHaveYouGoneToBattleFrontier
	.string "AURA: ¡Ah, hola, {PLAYER}! ¿Ya fuiste a\nese sitio, el FRENTE BATALLA?$"
KTr_es_665: @ LittlerootTown_ProfessorBirchsLab_Text_BrendanHaveYouGoneToBattleFrontier
	.string "BRUNO: ¡Eh, {PLAYER}! ¿Ya fuiste a ese\nsitio, el FRENTE BATALLA?$"
KTr_es_666: @ LittlerootTown_ProfessorBirchsLab_Text_ScottAboardSSTidalCall
	.string "… … … … … … ¡Bip!\pSCOTT: ¡Hola, hola, {PLAYER}! Soy yo,\nSCOTT.\pEstoy a bordo del S.S. MAREA. ¡Qué bien\nse está en el mar!\pPor cierto…\pHay un sitio al que me gustaría\ninvitarte.\pSi te interesa, toma un ferri en CIUDAD\nPORTUAL o en CIUDAD CALAGUA.\pTe contaré los detalles cuando nos\nveamos. ¡Te espero!\p… … … … … … ¡Clic!$"
KTr_es_667: @ gText_PlayerHouseBootPC
	.string "{PLAYER} encendió el PC.$"
KTr_es_668: @ gText_PokemonTrainerSchoolEmail
	.string "Hay un correo de la ESCUELA DE\nENTRENADORES POKéMON.\p… … … … … …\pUn POKéMON puede aprender hasta\ncuatro movimientos.\pLa habilidad de un ENTRENADOR se ve en\nlos movimientos que elige.\p… … … … … …$"
KTr_es_669: @ MatchCall_Text_BirchRegisterCall
	.string "PROF. ABEDUL: ¡Ah, {PLAYER}! ¡Ya me\ncontaron!\pParece que a tu POKéNAV le añadieron el\nBUSCAPERSONAS.\p¡Pues yo también me registro!\pAsí podré revisar tu POKéDEX aunque\nestés lejos.\p… … … … … …$"
KTr_es_670: @ MatchCall_Text_RegisteredBirch
	.string "El PROF. ABEDUL quedó registrado en el\nPOKéNAV.$"
KTr_es_671: @ gText_NicknameThisPokemon
	.string "¿Quieres ponerle un mote a {STR_VAR_1}?$"
KTr_es_672: @ gText_TooBadBagIsFull
	.string "¡Qué pena! La BOLSA está llena…$"
KTr_es_673: @ gText_HowMayIServeYou
	.string "¡Hola!\p¿En qué puedo ayudarte?$"
KTr_es_674: @ gText_PleaseComeAgain
	.string "¡Vuelve cuando quieras!$"
KTr_es_675: @ gText_PokemartSign
	.string "“¡Todo lo que necesitas!”\nTIENDA POKéMON$"
KTr_es_676: @ gText_PokemonCenterSign
	.string "“¡Un descanso para tus compañeros!”\nCENTRO POKéMON$"
KTr_es_677: @ Route102_Text_RouteSignPetalburg
	.string "RUTA 102\n{LEFT_ARROW} CIUDAD PETALIA$"
KTr_es_678: @ gText_WouldYouLikeToRestYourPkmn
	.string "¡Hola! Te damos la bienvenida al CENTRO\nPOKéMON.\pAquí curamos a tus POKéMON cansados.\p¿Quieres que descansen tus POKéMON?$"
KTr_es_679: @ gText_WelcomeCutShort
	.string "¡Hola! Te damos la bienvenida al CENTRO\nPOKéMON.\pAquí curamos a tus POKéMON cansados.\p¿Quieres que…?$"
KTr_es_680: @ gText_IllTakeYourPkmn
	.string "Muy bien, déjame tus POKéMON unos\nsegundos.$"
KTr_es_681: @ gText_IllTakeYourPkmn2
	.string "Muy bien, déjame tus POKéMON unos\nsegundos.$"
KTr_es_682: @ gText_RestoredPkmnToFullHealth
	.string "Gracias por esperar.\pTus POKéMON ya están en plena forma.$"
KTr_es_683: @ gText_ThankYouForWaiting
	.string "Gracias por esperar.$"
KTr_es_684: @ gText_WeHopeToSeeYouAgain
	.string "¡Esperamos volver a verte!$"
KTr_es_685: @ gText_WeHopeToSeeYouAgain2
	.string "¡Esperamos volver a verte!$"
KTr_es_686: @ gText_YouWantTheUsual
	.string "¡Qué alegría verte, {PLAYER}! Lo de\nsiempre, ¿verdad?$"
KTr_es_687: @ gText_PokerusExplanation
	.string "Puede que tus POKéMON tengan el\nPOKéRUS.\pSe sabe muy poco de él, solo que son\nseres microscópicos que se pegan a los\lPOKéMON.\pDicen que los POKéMON infectados\ncrecen muy bien.$"
KTr_es_688: @ gText_ObtainedTheItem
	.string "¡Conseguiste {STR_VAR_2}!$"
KTr_es_689: @ gText_ObtainedTheItems
	.string "¡Conseguiste {STR_VAR_1} {STR_VAR_2}!$"
KTr_es_690: @ gText_PutItemInPocket
	.string "{PLAYER} guardó {STR_VAR_2} en el bolsillo\n{STR_VAR_3}.$"
KTr_es_691: @ gText_PlayerPutItemInBag
	.string "{PLAYER} guardó {STR_VAR_2} en la BOLSA.$"
KTr_es_692: @ gText_BirchInTrouble
	.string "¡El PROF. ABEDUL está en apuros!\n¡Saca un POKéMON y rescátalo!$"
KTr_es_693: @ gText_ExpandedPlaceholder_Brendan
	.string "BRUNO$"
KTr_es_694: @ gText_ExpandedPlaceholder_May
	.string "AURA$"
KTr_es_695: @ gKMapName_LittlerootTown
	.string "VILLA RAÍZ$"
KTr_es_696: @ gKMapName_Route101
	.string "RUTA 101$"
KTr_es_697: @ gKMapName_OldaleTown
	.string "PUEBLO ESCASO$"
KTr_es_698: @ gKText_RivalDaughter
	.string "Mi hija$"
KTr_es_699: @ gKText_RivalSon
	.string "Mi hijo$"
KTr_es_700: @ gText_NoticesGoldCard
	.string "E-esa tarjeta… ¡¿No será la TARJETA\nORO?!\p¡Oh, qué brillo tan bonito! ¡Las cuatro\nestrellas parecen relucir!\pHe visto a varios ENTRENADORES con la\nTARJETA PLATA, pero, {PLAYER}, eres el\lprimer caso que veo con la TARJETA ORO.\p{PLAYER}, ¡será un honor cuidar de tus\nPOKéMON!$"
KTr_es_701: @ Text_BootUpPC
	.string "{PLAYER} encendió el PC.$"
KTr_es_702: @ gText_WhichPCShouldBeAccessed
	.string "¿A qué PC quieres acceder?$"
KTr_es_703: @ gText_AccessedSomeonesPC
	.string "Accediste al PC DE ALGUIEN.$"
KTr_es_704: @ gText_StorageSystemOpened
	.string "Se abrió el Sistema de Almacenamiento\nde POKéMON.$"
KTr_es_705: @ gText_AccessedPlayersPC
	.string "Accediste al PC de {PLAYER}.$"
KTr_es_706: @ gText_AccessedLanettesPC
	.string "Accediste al PC DE AREDIA.$"
KTr_es_707: @ gText_SomeonesPC
	.string "PC DE ALGUIEN$"
KTr_es_708: @ gText_LanettesPC
	.string "PC DE AREDIA$"
KTr_es_709: @ gText_PlayersPC
	.string "PC DE {PLAYER}$"
KTr_es_710: @ gText_HallOfFame
	.string "HALL DE LA FAMA$"
KTr_es_711: @ gText_LogOff
	.string "DESCONECTAR$"
KTr_es_712: @ Text_PictureBookShelf
	.string "Hay una colección de cuentos\nilustrados de POKéMON.$"
KTr_es_713: @ Text_BookShelf
	.string "Está lleno de libros de todo tipo.$"
KTr_es_714: @ Text_PokemonCenterBookShelf
	.string "¡Son revistas POKéMON!\nAMIGO POKéMON…\pMANUAL POKéMON…\nPOKéMON ADORABLES…$"
KTr_es_715: @ Text_EmptyTrashCan
	.string "Está vacío.$"
KTr_es_716: @ Text_ShopShelf
	.string "Los estantes están llenos de artículos\nPOKéMON de todo tipo.$"
KTr_es_717: @ gText_ShopBuy
	.string "Comprar$"
KTr_es_718: @ gText_ShopSell
	.string "Vender$"
KTr_es_719: @ gText_ShopQuit
	.string "Salir$"
KTr_es_720: @ gText_InBagVar1
	.string "TIENES: {STR_VAR_1}$"
KTr_es_721: @ gText_QuitShopping
	.string "Salir de la tienda.$"
KTr_es_722: @ gText_Var1CertainlyHowMany
	.string "¿{STR_VAR_1}? Claro.\n¿Cuántas unidades quieres?$"
KTr_es_723: @ gText_Var1CertainlyHowMany2
	.string "¿{STR_VAR_1}? Claro.\n¿Cuántas unidades quieres?$"
KTr_es_724: @ gText_Var1AndYouWantedVar2
	.string "¿{STR_VAR_1}? ¿Y quieres {STR_VAR_2}?\nSerán ¥{STR_VAR_3}.$"
KTr_es_725: @ gText_HereYouGoThankYou
	.string "¡Aquí tienes!\n¡Muchas gracias!$"
KTr_es_726: @ gText_YouDontHaveMoney
	.string "No tienes suficiente dinero.{PAUSE_UNTIL_PRESS}$"
KTr_es_727: @ gText_NoMoreRoomForThis
	.string "No te queda sitio para\neste objeto.{PAUSE_UNTIL_PRESS}$"
KTr_es_728: @ gText_AnythingElseICanHelp
	.string "¿Puedo ayudarte en algo más?$"
KTr_es_729: @ gText_CanIHelpWithAnythingElse
	.string "¿Puedo ayudarte en algo más?$"
KTr_es_730: @ gText_ThrowInPremierBall
	.string "Te regalo también una PREMIER BALL.{PAUSE_UNTIL_PRESS}$"
KTr_es_731: @ gText_ThrowInPremierBalls
	.string "Te regalo también {STR_VAR_1} PREMIER\nBALLS.{PAUSE_UNTIL_PRESS}$"
KTr_es_732: @ Route103_Text_MayRoute103Pokemon
	.string "AURA: A ver… Los POKéMON que viven en la\nRUTA 103 son…$"
KTr_es_733: @ Route103_Text_MayLetsBattle
	.string "¡Ah, hola, {PLAYER}!\p… Ya veo, mi padre te regaló un POKéMON.\pYa que estamos aquí, ¡hagamos un\ncombate rápido!\pAsí sabrás lo que se siente al ser\nENTRENADOR.$"
KTr_es_734: @ Route103_Text_MayDefeated
	.string "¡Vaya! ¡Es genial! ¡{PLAYER}, se te da muy\nbien!$"
KTr_es_735: @ Route103_Text_MayTimeToHeadBack
	.string "AURA: Creo que ya sé por qué mi padre se\nfija tanto en ti.\pAcaban de darte ese POKéMON y ya te\ntiene cariño.\pSeguro que puedes hacerte amigo de\ncualquier POKéMON.\pBueno, es hora de volver al\nLABORATORIO.$"
KTr_es_736: @ Route103_Text_BrendanRoute103Pokemon
	.string "BRUNO: Vale, así que en la RUTA 103\nviven este y ese otro…$"
KTr_es_737: @ Route103_Text_BrendanLetsBattle
	.string "¡Eh, si es {PLAYER}!\p… Ah, claro, papá te dio un POKéMON.\pYa que estamos aquí, ¿qué tal un\ncombate rápido?\p¡Te enseñaré lo que es ser ENTRENADOR!$"
KTr_es_738: @ Route103_Text_BrendanDefeated
	.string "Vaya, {PLAYER}, no se te da nada mal.$"
KTr_es_739: @ Route103_Text_BrendanTimeToHeadBack
	.string "BRUNO: Creo que ya lo entiendo. Ya sé\npor qué mi padre se fija tanto en ti.\pMira, tu POKéMON ya te tiene cariño, y\neso que te lo acaban de dar.\p{PLAYER}, me da que podrías hacerte\namigo de cualquier POKéMON.\pDeberíamos volver al LABORATORIO.$"
KTr_es_740: @ Route103_Text_ShouldHaveBroughtPotion
	.string "Mi POKéMON está agotadísimo… Tendría\nque haber traído una POCIÓN…$"
KTr_es_741: @ Route103_Text_ShortcutToOldale
	.string "Si cruzas el mar desde aquí, llegas\nantes a PUEBLO ESCASO.\pJe, je, je, qué práctico, ¿verdad?$"
KTr_es_742: @ Route103_Text_RouteSign
	.string "RUTA 103\n{DOWN_ARROW} PUEBLO ESCASO$"
KTr_es_743: @ Route103_Text_Taillow
	.string "Taillow: ¡Taii, taillow!$"
KTr_es_744: @ Route103_Text_Zigzagoon
	.string "Zigzagoon: ¡Zigzaag!$"
KTr_es_745: @ Route103_Text_Wingull
	.string "Wingull: ¡Uiin-gull!$"
KTr_es_746: @ Route103_Text_Poochyena
	.string "Poochyena: Grrr… ¡Puch!$"
KTr_es_747: @ Route103_Text_Tentacool
	.string "Tentacool: Tenta… cul.$"
KTr_es_748: @ Route103_Text_DaisyIntro
	.string "¿Te atrajo nuestro aroma, que calma el\nalma?$"
KTr_es_749: @ Route103_Text_DaisyDefeated
	.string "Nuestro aroma no te despistó…$"
KTr_es_750: @ Route103_Text_DaisyPostBattle
	.string "La aromaterapia usa las fragancias\npara sanar la mente.$"
KTr_es_751: @ Route103_Text_AmyIntro
	.string "EVA: Yo soy EVA y esta es mi hermana\npequeña, LIS. ¡Combatimos juntas!$"
KTr_es_752: @ Route103_Text_AmyDefeated
	.string "EVA: Oh, oh… Perdimos.$"
KTr_es_753: @ Route103_Text_AmyPostBattle
	.string "EVA: Hay que pensar en muchas cosas\ncuando combates contra dos\lENTRENADORES.$"
KTr_es_754: @ Route103_Text_AmyNotEnoughPokemon
	.string "EVA: Oh, oh… Solo llevas un POKéMON. Así\nno puedes combatir con nosotras.$"
KTr_es_755: @ Route103_Text_LivIntro
	.string "LIS: Combatimos las dos en equipo.$"
KTr_es_756: @ Route103_Text_LivDefeated
	.string "LIS: Oh, hermana, perdimos…$"
KTr_es_757: @ Route103_Text_LivPostBattle
	.string "LIS: Mi hermana mayor y yo nos\nentendemos de maravilla…\pPero aun así perdimos…$"
KTr_es_758: @ Route103_Text_AmyLivRegister
	.string "LIS: En realidad somos mucho mejores…\n¡Es verdad! ¡Ya lo verás la próxima vez!$"
KTr_es_759: @ Route103_Text_LivNotEnoughPokemon
	.string "LIS: ¡Para combatir con nosotras hay\nque llevar dos POKéMON! ¡Si no, no es\ljusto!$"
KTr_es_760: @ Route103_Text_AmyRematchIntro
	.string "EVA: Yo soy EVA y esta es mi hermana\npequeña, LIS. ¡Combatimos juntas!$"
KTr_es_761: @ Route103_Text_AmyRematchDefeated
	.string "EVA: ¡Jo! Otra vez no pudimos ganar…$"
KTr_es_762: @ Route103_Text_AmyRematchPostBattle
	.string "EVA: Hay que pensar en muchas cosas\ncuando combates contra dos\lENTRENADORES.$"
KTr_es_763: @ Route103_Text_AmyRematchNotEnoughPokemon
	.string "EVA: Oh, oh… Solo llevas un POKéMON. Así\nno puedes combatir con nosotras.$"
KTr_es_764: @ Route103_Text_LivRematchIntro
	.string "LIS: Combatimos las dos en equipo.$"
KTr_es_765: @ Route103_Text_LivRematchDefeated
	.string "LIS: Jooo, hermana, perdimos otra vez…$"
KTr_es_766: @ Route103_Text_LivRematchPostBattle
	.string "LIS: Mi hermana mayor y yo nos\nentendemos de maravilla…\p¿Y por qué volvimos a perder?$"
KTr_es_767: @ Route103_Text_LivRematchNotEnoughPokemon
	.string "LIS: ¡Para combatir con nosotras hay\nque llevar dos POKéMON! ¡Si no, no es\ljusto!$"
KTr_es_768: @ Route103_Text_AndrewIntro
	.string "¡Agh! ¡Se me enredó todo el sedal! ¡Me\nestoy poniendo de mal humor! ¡Se acabó!\l¡A combatir!$"
KTr_es_769: @ Route103_Text_AndrewDefeated
	.string "¡Agh! ¡Perdí! ¡Ahora estoy todavía más\nenfadado!$"
KTr_es_770: @ Route103_Text_AndrewPostBattle
	.string "Agh, sigo que echo humo… Grrrrr…$"
KTr_es_771: @ Route103_Text_MiguelIntro
	.string "¡Mi POKéMON es una monada! ¡Ven, que te\nlo enseño!$"
KTr_es_772: @ Route103_Text_MiguelDefeated
	.string "¡Ay, madre! ¡Mi POKéMON querido!$"
KTr_es_773: @ Route103_Text_MiguelPostBattle
	.string "¡Mi POKéMON es adorable hasta cuando\nse debilita!$"
KTr_es_774: @ Route103_Text_MiguelRegister
	.string "¡Haré que vuelvas a ver a mi adorable\nPOKéMON!$"
KTr_es_775: @ Route103_Text_MiguelRematchIntro
	.string "¡Hola! ¡Mi adorable POKéMON está\ntodavía más mono!$"
KTr_es_776: @ Route103_Text_MiguelRematchDefeated
	.string "¡Oh! ¡Mi POKéMON querido!$"
KTr_es_777: @ Route103_Text_MiguelRematchPostBattle
	.string "Cuanto más tiempo paso con mi POKéMON,\nmás adorable me parece.$"
KTr_es_778: @ Route103_Text_PeteIntro
	.string "Una distancia así… ¡se cruza a nado!$"
KTr_es_779: @ Route103_Text_PeteDefeated
	.string "¡Oh, qué bien lo hiciste!$"
KTr_es_780: @ Route103_Text_PetePostBattle
	.string "Ah, ahora te entiendo.\pSi yo tuviera un POKéMON tan fiable,\n¡también haría SURF con él!$"
KTr_es_781: @ Route103_Text_IsabelleIntro
	.string "¡Mira por dónde vas! ¡Que chocamos!$"
KTr_es_782: @ Route103_Text_IsabelleDefeated
	.string "Ay…$"
KTr_es_783: @ Route103_Text_IsabellePostBattle
	.string "No nado muy bien y estaba practicando…\nPerdona, casi choco contigo.$"
KTr_es_784: @ Route103_Text_RhettIntro
	.string "¡Hala! ¿Cómo te metiste en un sitio tan\npequeño?$"
KTr_es_785: @ Route103_Text_RhettDefeated
	.string "¡Hala! ¡Qué manera de combatir!$"
KTr_es_786: @ Route103_Text_RhettPostBattle
	.string "¿A ti también te gustan los sitios\nestrechos?$"
KTr_es_787: @ Route103_Text_MarcosIntro
	.string "¿Te atrajo el lamento de mi guitarra?$"
KTr_es_788: @ Route103_Text_MarcosDefeated
	.string "Mi concierto en solitario, arruinado…$"
KTr_es_789: @ Route103_Text_MarcosPostBattle
	.string "Tocaba la guitarra donde no hay casi\nnadie, pero se juntaron muchos fans.\pJe, quizá debería hacerme profesional.$"
KTr_es_790: @ Route102_Text_CalvinIntro
	.string "¡Si llevas POKéMON contigo, eres\nENTRENADOR POKéMON de verdad!\p¡No puedes rechazar mi desafío!$"
KTr_es_791: @ Route102_Text_CalvinDefeated
	.string "Aj, perdí… Tendría que haber entrenado\nmás a los míos…$"
KTr_es_792: @ Route102_Text_CalvinPostBattle
	.string "Oye, tú. Si eres tan fuerte, ¡haberlo\ndicho antes!$"
KTr_es_793: @ Route102_Text_CalvinRegister
	.string "He entrenado mucho desde la última vez\nque te vi.\pQuiero volver a luchar contra ti. ¿Me\nregistras en tu POKéNAV?$"
KTr_es_794: @ Route102_Text_CalvinRegisterShort
	.string "Quiero volver a luchar contra ti. ¿Me\nregistras en tu POKéNAV?$"
KTr_es_795: @ Route102_Text_CalvinRematchIntro
	.string "Desde que perdí contra ti, he entrenado\nsin parar a mis POKéMON.\p¡No puedes rechazar mi desafío!$"
KTr_es_796: @ Route102_Text_CalvinRematchDefeated
	.string "Aj, perdí… ¿Será que entreno mal?$"
KTr_es_797: @ Route102_Text_CalvinRematchPostBattle
	.string "Si tú te haces más fuerte, yo también.$"
KTr_es_798: @ Route102_Text_AllenIntro
	.string "¿Acabas de empezar como ENTRENADOR?\n¡Yo también soy principiante!$"
KTr_es_799: @ Route102_Text_AllenDefeated
	.string "Te llamé porque creía que podía\nganarte…$"
KTr_es_800: @ Route102_Text_AllenPostBattle
	.string "Aún no he ganado ni una vez… A ver si\ngano pronto…$"
KTr_es_801: @ Route102_Text_RickIntro
	.string "¡Jajá! ¡Nuestras miradas se cruzaron!\n¡Mis POKéMON BICHO se encargan de ti!$"
KTr_es_802: @ Route102_Text_RickDefeated
	.string "¡Ay! ¡Por los suelos!$"
KTr_es_803: @ Route102_Text_RickPostBattle
	.string "Si cruzas la mirada con un ENTRENADOR,\ntienes que luchar. ¡Es la regla!$"
KTr_es_804: @ Route102_Text_TianaIntro
	.string "Voy a seguir ganando hasta ser la mejor\nENTRENADORA.\p¡Ayúdame a subir!$"
KTr_es_805: @ Route102_Text_TianaDefeated
	.string "Al final te ayudé yo a ti…$"
KTr_es_806: @ Route102_Text_TianaPostBattle
	.string "Para seguir subiendo tengo que atrapar\nmás POKéMON.$"
KTr_es_807: @ Route102_Text_WatchMeCatchPokemon
	.string "BLASCO: {PLAYER}…\nLos POKéMON se esconden en la hierba\lalta, ¿verdad?\pMira a ver si consigo atrapar uno como\nes debido.\p… ¡Anda!$"
KTr_es_808: @ Route102_Text_WallyIDidIt
	.string "BLASCO: Lo conseguí… Es mi…\n¡Mi POKéMON!$"
KTr_es_809: @ Route102_Text_LetsGoBack
	.string "¡Gracias, {PLAYER}! ¡Volvamos al\nGIMNASIO!$"
KTr_es_810: @ Route102_Text_ImNotVeryTall
	.string "No soy… muy alto, así que me hundo en la\nhierba alta.\pLa hierba se me mete en la nariz y…\nFua, fua, fua, fua…\p¡Achííís!$"
KTr_es_811: @ Route102_Text_CatchWholeBunchOfPokemon
	.string "¡Voy a atrapar un montón de POKéMON!$"
KTr_es_812: @ Route102_Text_RouteSignOldale
	.string "RUTA 102\n{RIGHT_ARROW} PUEBLO ESCASO$"
KTr_es_813: @ Route102_Text_Surskit
	.string "Surskit: ¡Surr… skit!$"
KTr_es_814: @ Route102_Text_Lotad
	.string "Lotad: Lo-lo-lotad.$"
KTr_es_815: @ Route102_Text_Zigzagoon
	.string "Zigzagoon: ¡Zigzaag!$"
KTr_es_816: @ Route102_Text_Taillow
	.string "Taillow: ¡Taii, taillow!$"
KTr_es_817: @ Route102_Text_Wurmple
	.string "Wurmple: Wuur… wurmple.$"
KTr_es_818: @ Route102_Text_Poochyena
	.string "Poochyena: Grrr… ¡Pooch!$"
KTr_es_819: @ gKMapText_AreaUnknown
	.string "Zona desconocida$"
KTr_es_820: @ gKDexText_Seen
	.string "Vistos$"
KTr_es_821: @ gKDexText_Caught
	.string "Atrapados$"
KTr_es_822: @ gKDexText_NoData
	.string "Sin datos$"
KTr_es_823: @ gKDexText_Menu
	.string "Menú$"
KTr_es_824: @ gKDexText_Search
	.string "Buscar$"
KTr_es_825: @ gKDexText_BackToList
	.string "Volver a la lista$"
KTr_es_826: @ gKDexText_ListTop
	.string "Al principio$"
KTr_es_827: @ gKDexText_ListBottom
	.string "Al final$"
KTr_es_828: @ gKDexText_BackToDex
	.string "Volver a la Pokédex$"
KTr_es_829: @ gKDexText_Close
	.string "Cerrar$"
KTr_es_830: @ gKPageText_Height
	.string "Altura$"
KTr_es_831: @ gKPageText_Weight
	.string "Peso$"
KTr_es_832: @ gKPageText_Next
	.string "Seguir$"
KTr_es_833: @ gKPageText_NewEntry
	.string "¡Datos añadidos a la Pokédex!$"
KTr_es_834: @ gKPageText_BaseStats
	.string "Stats base$"
KTr_es_835: @ gKPageText_Abilities
	.string "Habilidades$"
KTr_es_836: @ gKPageText_Hidden
	.string "Oculta$"
KTr_es_837: @ gKPageText_Breeding
	.string "Crianza y más$"
KTr_es_838: @ gKPageText_BreedingKey
	.string "Crianza$"
KTr_es_839: @ gKPageText_Moves
	.string "Movimientos$"
KTr_es_840: @ gKPageText_Gender
	.string "Sexo$"
KTr_es_841: @ gKPageText_Genderless
	.string "Sin sexo$"
KTr_es_842: @ gKPageText_EggGroup
	.string "Huevo$"
KTr_es_843: @ gKPageText_Steps
	.string "Pasos$"
KTr_es_844: @ gKPageText_Catch
	.string "Captura$"
KTr_es_845: @ gKPageText_Growth
	.string "Crece$"
KTr_es_846: @ gKPageText_BaseExp
	.string "Exp. base$"
KTr_es_847: @ gKPageText_Friendship
	.string "Amistad$"
KTr_es_848: @ gKPageText_Effort
	.string "Esfuerzo$"
KTr_es_849: @ gKPageText_Items
	.string "Objetos$"
KTr_es_850: @ gKPageText_None
	.string "Ninguno$"
KTr_es_851: @ gKPageText_Catch0
	.string "Legendario$"
KTr_es_852: @ gKPageText_Catch1
	.string "Muy difícil$"
KTr_es_853: @ gKPageText_Catch2
	.string "Difícil$"
KTr_es_854: @ gKPageText_Catch3
	.string "Media$"
KTr_es_855: @ gKPageText_Catch4
	.string "Fácil$"
KTr_es_856: @ gKPageText_Catch5
	.string "Muy fácil$"
KTr_es_857: @ gKPageText_Growth0
	.string "Medio rápido$"
KTr_es_858: @ gKPageText_Growth1
	.string "Errático$"
KTr_es_859: @ gKPageText_Growth2
	.string "Fluctuante$"
KTr_es_860: @ gKPageText_Growth3
	.string "Medio lento$"
KTr_es_861: @ gKPageText_Growth4
	.string "Rápido$"
KTr_es_862: @ gKPageText_Growth5
	.string "Lento$"
KTr_es_863: @ gKPageText_Egg1
	.string "Monstruo$"
KTr_es_864: @ gKPageText_Egg2
	.string "Agua 1$"
KTr_es_865: @ gKPageText_Egg3
	.string "Bicho$"
KTr_es_866: @ gKPageText_Egg4
	.string "Volador$"
KTr_es_867: @ gKPageText_Egg5
	.string "Campo$"
KTr_es_868: @ gKPageText_Egg6
	.string "Hada$"
KTr_es_869: @ gKPageText_Egg7
	.string "Planta$"
KTr_es_870: @ gKPageText_Egg8
	.string "Humanoide$"
KTr_es_871: @ gKPageText_Egg9
	.string "Agua 3$"
KTr_es_872: @ gKPageText_Egg10
	.string "Mineral$"
KTr_es_873: @ gKPageText_Egg11
	.string "Amorfo$"
KTr_es_874: @ gKPageText_Egg12
	.string "Agua 2$"
KTr_es_875: @ gKPageText_Egg14
	.string "Dragón$"
KTr_es_876: @ gKPageText_Power
	.string "Potencia$"
KTr_es_877: @ gKPageText_Accuracy
	.string "Precisión$"
KTr_es_878: @ gKPageText_Physical
	.string "Físico$"
KTr_es_879: @ gKPageText_Special
	.string "Especial$"
KTr_es_880: @ gKPageText_Status
	.string "Estado$"
KTr_es_881: @ gKPageText_Cool
	.string "Carisma$"
KTr_es_882: @ gKPageText_Beauty
	.string "Belleza$"
KTr_es_883: @ gKPageText_Cute
	.string "Dulzura$"
KTr_es_884: @ gKPageText_Smart
	.string "Ingenio$"
KTr_es_885: @ gKPageText_Tough
	.string "Dureza$"
KTr_es_886: @ gKPageText_HowEgg
	.string "Huevo$"
KTr_es_887: @ gKPageText_HowTM
	.string "MT$"
KTr_es_888: @ gKPageText_HowHM
	.string "MO$"
KTr_es_889: @ gKPageText_HowLevel
	.string "Nv.$"
KTr_es_890: @ gKPageText_AtLevel
	.string "Al nivel$"
KTr_es_891: @ gKPageText_LevelUp
	.string "Nivel$"
KTr_es_892: @ gKPageText_OnLevelUp
	.string "Al subir de nivel$"
KTr_es_893: @ gKPageText_WithFriendship
	.string "Con amistad$"
KTr_es_894: @ gKPageText_Stone
	.string "Piedra$"
KTr_es_895: @ gKPageText_Item
	.string "Objeto$"
KTr_es_896: @ gKPageText_With
	.string "Con$"
KTr_es_897: @ gKPageText_Trade
	.string "Cambio$"
KTr_es_898: @ gKPageText_ByTrade
	.string "Por intercambio$"
KTr_es_899: @ gKPageText_SpecialWay
	.string "De forma especial$"
KTr_es_900: @ gKPageText_ByDay
	.string ", de día$"
KTr_es_901: @ gKPageText_AtNight
	.string ", de noche$"
KTr_es_902: @ gKPageText_Forms
	.string "Formas$"
KTr_es_903: @ gKPageText_FormOther
	.string "Forma$"
KTr_es_904: @ gKPageText_Cry
	.string "Grito$"
KTr_es_905: @ gKPageText_Volume
	.string "Volumen$"
KTr_es_906: @ gKPageText_Listen
	.string "Oír$"
KTr_es_907: @ gKSearchText_Sort
	.string "Ordenar$"
KTr_es_908: @ gKSearchText_Accept
	.string "Aceptar$"
KTr_es_909: @ gKSearchText_Name
	.string "Nombre$"
KTr_es_910: @ gKSearchText_Type1
	.string "Tipo 1$"
KTr_es_911: @ gKSearchText_Type2
	.string "Tipo 2$"
KTr_es_912: @ gKSearchText_Order
	.string "Orden$"
KTr_es_913: @ gKSearchText_Mode
	.string "Modo$"
KTr_es_914: @ gKSearchText_Any
	.string "Cualquiera$"
KTr_es_915: @ gKSearchText_Red
	.string "Rojo$"
KTr_es_916: @ gKSearchText_Blue
	.string "Azul$"
KTr_es_917: @ gKSearchText_Yellow
	.string "Amarillo$"
KTr_es_918: @ gKSearchText_Green
	.string "Verde$"
KTr_es_919: @ gKSearchText_Black
	.string "Negro$"
KTr_es_920: @ gKSearchText_Brown
	.string "Marrón$"
KTr_es_921: @ gKSearchText_Purple
	.string "Morado$"
KTr_es_922: @ gKSearchText_Gray
	.string "Gris$"
KTr_es_923: @ gKSearchText_White
	.string "Blanco$"
KTr_es_924: @ gKSearchText_Pink
	.string "Rosa$"
KTr_es_925: @ gKSearchText_Numerical
	.string "Numérico$"
KTr_es_926: @ gKSearchText_AToZ
	.string "De la A a la Z$"
KTr_es_927: @ gKSearchText_Heaviest
	.string "Más pesados$"
KTr_es_928: @ gKSearchText_Lightest
	.string "Más ligeros$"
KTr_es_929: @ gKSearchText_Tallest
	.string "Más altos$"
KTr_es_930: @ gKSearchText_Smallest
	.string "Más bajos$"
KTr_es_931: @ gKSearchText_National
	.string "Nacional$"
KTr_es_932: @ gKSearchText_Searching
	.string "Buscando…$"
KTr_es_933: @ gKSearchText_Done
	.string "Búsqueda completada.$"
KTr_es_934: @ gKSearchText_NoneFound
	.string "No se encontró ninguno.$"
KTr_es_935: @ gKTypeName_Fighting
	.string "Lucha$"
KTr_es_936: @ gKTypeName_Flying
	.string "Volador$"
KTr_es_937: @ gKTypeName_Poison
	.string "Veneno$"
KTr_es_938: @ gKTypeName_Ground
	.string "Tierra$"
KTr_es_939: @ gKTypeName_Rock
	.string "Roca$"
KTr_es_940: @ gKTypeName_Bug
	.string "Bicho$"
KTr_es_941: @ gKTypeName_Ghost
	.string "Fantasma$"
KTr_es_942: @ gKTypeName_Steel
	.string "Acero$"
KTr_es_943: @ gKTypeName_Fire
	.string "Fuego$"
KTr_es_944: @ gKTypeName_Water
	.string "Agua$"
KTr_es_945: @ gKTypeName_Grass
	.string "Planta$"
KTr_es_946: @ gKTypeName_Electric
	.string "Eléctrico$"
KTr_es_947: @ gKTypeName_Psychic
	.string "Psíquico$"
KTr_es_948: @ gKTypeName_Ice
	.string "Hielo$"
KTr_es_949: @ gKTypeName_Dragon
	.string "Dragón$"
KTr_es_950: @ gKTypeName_Dark
	.string "Siniestro$"
KTr_es_951: @ gKTypeName_Fairy
	.string "Hada$"
KTr_es_952: @ gKTrainText_Train
	.string "Entrenar$"
KTr_es_953: @ gKTrainText_Bags
	.string "Sacos$"
KTr_es_954: @ gKTrainText_Use
	.string "Usar$"
KTr_es_955: @ gKTrainText_Discard
	.string "Tirar$"
KTr_es_956: @ gKTrainText_EmptyBag
	.string "Saco vacío$"
KTr_es_957: @ gKTrainText_Bag
	.string "Saco$"
KTr_es_958: @ gKTrainText_ResetBag
	.string "Saco Reinicio$"
KTr_es_959: @ gKTrainText_SoothingBag
	.string "Saco Relax$"
KTr_es_960: @ gKTrainText_DescStat
	.string "{STR_VAR_1} +{STR_VAR_2}$"
KTr_es_961: @ gKTrainText_DescReset
	.string "Esfuerzo a cero$"
KTr_es_962: @ gKTrainText_DescSoothing
	.string "Más amistad$"
KTr_es_963: @ gKTrainText_Found
	.string "¡Hay un saco nuevo!$"
KTr_es_964: @ gKTrainText_NoRoom
	.string "No caben más sacos$"
KTr_es_965: @ gKTrainText_NoEffect
	.string "No le haría nada$"
KTr_es_966: @ gKTrainText_Up
	.string "¡{STR_VAR_1} +{STR_VAR_2}!$"
KTr_es_967: @ gKTrainText_ResetDone
	.string "¡Esfuerzo a cero!$"
KTr_es_968: @ gKTrainText_Friendlier
	.string "¡Te quiere más!$"
KTr_es_969: @ gKTrainText_Full
	.string "¡Entrenado al máximo!$"
KTr_es_970: @ gKTrainText_TokenBag
	.string "Saco Fichas$"
KTr_es_971: @ gKTrainText_Tokens
	.string "Fichas$"
KTr_es_972: @ gKTrainText_DescTokens
	.string "Fichas +{STR_VAR_2}$"
KTr_es_973: @ gKTrainText_TokensUp
	.string "¡Fichas +{STR_VAR_2}!$"
KTr_es_974: @ gKTrainText_Share
	.string "Repartir$"
KTr_es_975: @ gKTrainText_Accept
	.string "Aceptar$"
KTr_es_976: @ gKTrainText_Free
	.string "Libres$"
KTr_es_977: @ gKTrainText_Cost
	.string "Cuesta$"
KTr_es_978: @ gKTrainText_Short
	.string "Faltan {STR_VAR_2} fichas$"
KTr_es_979: @ gKTrainText_Place
	.string "Coloca los libres$"
KTr_es_980: @ gKTrainText_ShortHP
	.string "PS$"
KTr_es_981: @ gKTrainText_ShortAtk
	.string "Atq$"
KTr_es_982: @ gKTrainText_ShortDef
	.string "Def$"
KTr_es_983: @ gKTrainText_ShortSpe
	.string "Vel$"
KTr_es_984: @ gKTrainText_ShortSpD
	.string "DfE$"
KTr_es_985: @ gKTrainText_ShortSpA
	.string "AtE$"
KTr_es_986: @ gKTrainText_Hits
	.string "{STR_VAR_3} golpes$"
KTr_es_987: @ gKPauseText_LevelUp
	.string "Nivelar$"
KTr_es_988: @ gText_PkmnIsEvolving
	.string "¡Anda!\n¡{STR_VAR_1} está evolucionando!$"
KTr_es_989: @ gText_CongratsPkmnEvolved
	.string "¡Enhorabuena! ¡Tu {STR_VAR_1}\nevolucionó a {STR_VAR_2}!{WAIT_SE}\p$"
KTr_es_990: @ gText_PkmnStoppedEvolving
	.string "¿Eh? ¡{STR_VAR_1}\ndejó de evolucionar!\p$"
KTr_es_991: @ gText_XWillBeSentToY
	.string "{STR_VAR_2} se enviará\na {STR_VAR_1}.$"
KTr_es_992: @ gText_ByeByeVar1
	.string "¡Adiós, {STR_VAR_2}!$"
KTr_es_993: @ gText_XSentOverY
	.string "{STR_VAR_1} envía a {STR_VAR_3}.$"
KTr_es_994: @ gText_TakeGoodCareOfX
	.string "¡Cuida bien de {STR_VAR_3}!$"
KTr_es_995: @ gText_CommunicationStandby5
	.string "Esperando comunicación…$"
KTr_es_996: @ gKBoxPc_JustOnePkmn
	.string "Solo llevas un Pokémon contigo.$"
KTr_es_997: @ gKBoxPc_PartyFull
	.string "¡Tu equipo está completo!$"
KTr_es_998: @ gKBoxPc_Withdraw
	.string "SACAR POKéMON$"
KTr_es_999: @ gKBoxPc_WithdrawDesc
	.string "Pasa a tu equipo Pokémon guardados\nen las Cajas.$"
KTr_es_1000: @ gKBoxPc_Deposit
	.string "DEJAR POKéMON$"
KTr_es_1001: @ gKBoxPc_DepositDesc
	.string "Guarda en las Cajas Pokémon de tu equipo.$"
KTr_es_1002: @ gKBoxPc_Move
	.string "MOVER POKéMON$"
KTr_es_1003: @ gKBoxPc_MoveDesc
	.string "Ordena los Pokémon de las Cajas\ny de tu equipo.$"
KTr_es_1004: @ gKBoxPc_Items
	.string "MOVER OBJETOS$"
KTr_es_1005: @ gKBoxPc_ItemsDesc
	.string "Mueve los objetos que llevan los\nPokémon de las Cajas o de tu equipo.$"
KTr_es_1006: @ gKBoxPc_Exit
	.string "¡HASTA LUEGO!$"
KTr_es_1007: @ gKBoxPc_ExitDesc
	.string "Vuelve al menú anterior.$"
KTr_es_1008: @ gKBoxText_Box
	.string "CAJA$"
KTr_es_1009: @ gKDexNavText_Grass
	.string "Hierba$"
KTr_es_1010: @ gKDexNavText_Cave
	.string "Cueva$"
KTr_es_1011: @ gKDexNavText_Water
	.string "Agua$"
KTr_es_1012: @ gKDexNavText_Hidden
	.string "Oculto$"
KTr_es_1013: @ gKDexNavText_Seen
	.string "Vistos: $"
KTr_es_1014: @ gKDexNavText_Caught
	.string "Capturados: $"
KTr_es_1015: @ gKDexNavText_OnMapR
	.string "En el mapa, R busca a$"
KTr_es_1016: @ gKDexNavText_NoneYet
	.string "ninguno aún$"
KTr_es_1017: @ gKDexNavText_Enter
	.string "Entrar$"
KTr_es_1018: @ gKDexNavText_Search
	.string "Buscar$"
KTr_es_1019: @ gKDexNavText_Register
	.string "Registrar$"
KTr_es_1020: @ gKDexNavText_SearchLevel
	.string "Búsqueda$"
KTr_es_1021: @ gKDexNavText_Lv
	.string "Nv.$"
KTr_es_1022: @ gKDexNavText_Chain
	.string "Cadena$"
KTr_es_1023: @ gKDexNavText_HiddenAbility
	.string "Habilidad oculta$"
KTr_es_1024: @ gKDexNavText_CatchToSee
	.string "Captúralo para verla$"
KTr_es_1025: @ gKDexNavText_NoAbility
	.string "Ninguna$"
KTr_es_1026: @ gKDexNavText_EggMove
	.string "Movimiento huevo$"
KTr_es_1027: @ gKDexNavText_PerfectIVs
	.string "IV perfectos$"
KTr_es_1028: @ gKDexNavText_NotSeen1
	.string "Aún no lo has visto:$"
KTr_es_1029: @ gKDexNavText_NotSeen2
	.string "encuéntralo primero.$"
KTr_es_1030: @ gKDexNavText_Empty
	.string "Aquí no hay Pokémon salvajes.$"
KTr_es_1031: @ gKDexNavText_Searching
	.string "Buscando…$"
KTr_es_1032: @ gKDexNavText_Close
	.string "¡Cerca! Mantén A para ir despacio.$"
KTr_es_1033: @ DexNav_Text_NotFoundNearby
	.string "No aparece por aquí cerca.\n¡Prueba a buscar en otra zona!$"
KTr_es_1034: @ DexNav_Text_TryMovingSlower
	.string "¡El Pokémon se ha escapado!\nPrueba a acercarte más despacio.$"
KTr_es_1035: @ DexNav_Text_PokemonGotAway
	.string "¡El Pokémon se ha escapado!$"
KTr_es_1036: @ DexNav_Text_LostSignal
	.string "No hay reacción.\n¡Se ha perdido la señal!$"
KTr_es_1037: @ DexNav_Text_TooDark
	.string "¡Está demasiado oscuro para\nbuscar a un Pokémon!$"
KTr_es_1038: @ Kuronia_Text_TestGiverDexNav
	.string "¿Y activar el DexNav en el menú?$"
KTr_es_1039: @ Kuronia_Text_TestGiverDexNavDone
	.string "Listo: ya sale en el menú de pausa.$"
KTr_es_1040: @ gKChallengeText_Title
	.string "Modo de juego$"
KTr_es_1041: @ gKChallengeText_AboutNormal
	.string "La aventura de siempre,\nsin reglas añadidas.$"
KTr_es_1042: @ gKChallengeText_AboutNuzlocke
	.string "Solo el primer Pokémon\nde cada zona.\nEl que cae debilitado\nse pierde para siempre.\nVa a la caja Caídos y\nsu objeto, a la mochila.\nMote obligatorio.$"
KTr_es_1043: @ gKChallengeText_AboutRandomlocke
	.string "Las reglas del Nuzlocke\ny además al azar: los\nsalvajes, los iniciales y\nlos equipos rivales.$"
KTr_es_1044: @ gKChallengeText_NoChange
	.string "No se cambia después.$"
KTr_es_1045: @ gKChallengeText_Rules
	.string "{STR_VAR_1}: reglas$"
KTr_es_1046: @ gKChallengeText_Lives
	.string "Vidas$"
KTr_es_1047: @ gKChallengeText_Dupes
	.string "Cláusula de duplicados$"
KTr_es_1048: @ gKChallengeText_Shiny
	.string "Cláusula shiny$"
KTr_es_1049: @ gKChallengeText_Gifts
	.string "Pokémon de regalo$"
KTr_es_1050: @ gKChallengeText_Style
	.string "Estilo de combate$"
KTr_es_1051: @ gKChallengeText_Items
	.string "Objetos en combate$"
KTr_es_1052: @ gKChallengeText_Yes
	.string "Sí$"
KTr_es_1053: @ gKChallengeText_NoLives
	.string "Sin vidas$"
KTr_es_1054: @ gKChallengeText_Allowed
	.string "Permitidos$"
KTr_es_1055: @ gKChallengeText_Count
	.string "Gastan la zona$"
KTr_es_1056: @ gKChallengeText_Set
	.string "Fijo$"
KTr_es_1057: @ gKChallengeText_Shift
	.string "Cambio$"
KTr_es_1058: @ gKChallengeText_Banned
	.string "No con entrenadores$"
KTr_es_1059: @ gKChallengeText_HelpLives
	.string "Sin vidas, la partida pasa a modo Normal.$"
KTr_es_1060: @ gKChallengeText_HelpDupes
	.string "Uno de una línea ya capturada no cuenta.$"
KTr_es_1061: @ gKChallengeText_HelpShiny
	.string "Un variocolor siempre se puede capturar.$"
KTr_es_1062: @ gKChallengeText_HelpGifts
	.string "Los que te regalan: aparte, o gastan la zona.$"
KTr_es_1063: @ gKChallengeText_HelpStyle
	.string "Fijo: sin cambiar de Pokémon tras debilitar.$"
KTr_es_1064: @ gKChallengeText_HelpItems
	.string "Si la mochila se abre contra entrenadores.$"
KTr_es_1065: @ gKChallengeText_Change
	.string "Cambiar$"
KTr_es_1066: @ gKChallengeText_Begin
	.string "Empezar$"
KTr_es_1067: @ gKChallengeText_Caught
	.string "Capturado$"
KTr_es_1068: @ gKChallengeText_Defeated
	.string "Derrotado$"
KTr_es_1069: @ gKChallengeText_Fled
	.string "Huyó$"
KTr_es_1070: @ gKChallengeText_Pending
	.string "Pendiente$"
KTr_es_1071: @ gKChallengeText_CaughtCount
	.string "Capturados$"
KTr_es_1072: @ gKChallengeText_LostCount
	.string "Perdidos$"
KTr_es_1073: @ gKChallengeText_PendingCount
	.string "Pendientes$"
KTr_es_1074: @ gKChallengeText_OnlyPending
	.string "Solo pendientes$"
KTr_es_1075: @ gKChallengeText_All
	.string "Todas$"
KTr_es_1076: @ gKChallengeText_FallenKey
	.string "Caídos$"
KTr_es_1077: @ gKChallengeText_NoZones
	.string "Aún no hay zonas que mostrar.$"
KTr_es_1078: @ gKChallengeText_FallenBox
	.string "Caja Caídos$"
KTr_es_1079: @ gKChallengeText_NameLevel
	.string "{STR_VAR_1} · Nv. {STR_VAR_2}$"
KTr_es_1080: @ gKChallengeText_Data
	.string "Datos$"
KTr_es_1081: @ gKChallengeText_Zones
	.string "Zonas$"
KTr_es_1082: @ gKChallengeText_Fallen
	.string "Caídos$"
KTr_es_1083: @ gKChallengeText_LastLife
	.string "Perdiste tu última vida.\nLa partida sigue en modo Normal.$"
KTr_es_1084: @ gKChallengeText_TeamFell
	.string "Tu equipo cayó entero.\nLa partida sigue en modo Normal.$"
KTr_es_1085: @ Kuronia_Text_MegaGiverAsk
	.string "Puedo darte las ocho MEDALLAS, el\nMEGAARO y un CHARIZARD con su piedra.\pIrá el primero del equipo.\n¿Los quieres?$"
KTr_es_1086: @ Kuronia_Text_MegaGiverDone
	.string "Listo: ocho MEDALLAS, el MEGAARO y\nCHARIZARD con la CHARIZARDITA X.$"

