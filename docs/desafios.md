# Modos desafío: tope de nivel, Nuzlocke y Randomlocke (T5, fase A)

Documento de diseño para Noom. **No hay código escrito**: esto dice qué reglas se proponen, por dónde entrarían en el motor y qué falta decidir.
Hoja: `previews/menu/desafio_boceto.png` (guion `tools/title_mock/challenge_mock.py`). Fecha: 28 dic 2026.

**Segunda versión, con las correcciones de Noom:** solo tres modos (Normal, Nuzlocke, Randomlocke); el tope de nivel no es un modo ni va por medallas, lo suben los eventos de la historia;
el caído va a una caja «Caídos»; acción nueva «Nivelar» en el menú de pausa; cuatro maneras de dibujar «Derrotado» y «Huyó» para elegir.

Marcas: **[leído]** = comprobado leyendo el archivo y la función que se nombran. **[sin comprobar]** = deducido, no leído o no probado. Nada se compiló ni se probó en la ROM.

## 1. Fuentes

| # | Página | Para qué se usó |
|---|---|---|
| F1 | Bulbapedia, «Nuzlocke Challenge»: https://bulbapedia.bulbagarden.net/wiki/Nuzlocke_Challenge | Reglas básicas, reglas casi universales y cláusulas opcionales |
| F2 | Nuzlocke University, «Hardcore Nuzlocke level caps by generation»: https://nuzlockeuniversity.ca/2022/01/18/hardcore-nuzlocke-level-caps-by-generation | Topes de nivel de Esmeralda por líder, Alto Mando y Campeón |
| F3 | PokéCommunity, «The Randomized Nuzlocke Challenge»: https://www.pokecommunity.com/threads/the-randomized-nuzlocke-challenge.316211/ | Qué se aleatoriza en un Nuzlocke aleatorio |
| F4 | Pokémon Database, «Emerald Gym Leaders & Elite Four»: https://pokemondb.net/emerald/gymleaders-elitefour | Nivel más alto de cada jefe (contraste de F2) |

Las reglas están escritas con palabras propias. «Randomlocke» no aparece como término en F1 (allí es la variante «Randomizer»); se usa el nombre que pidió Noom.
Los niveles de F2 y F4 coinciden con los del repositorio: `src/data/trainers.party` y la tabla que ya trae `GetCurrentLevelCap()` en `src/caps.c` [leído].

## 2. Qué dicen las reglas habituales

**Nuzlocke (F1).** Dos reglas de base: (1) en cada zona solo se puede atrapar al primer Pokémon salvaje que sale, y si se debilita o huye esa zona queda sin
captura; (2) un Pokémon debilitado se da por muerto: se libera o se guarda para siempre en una caja, y no se revive. Casi todo el mundo añade: mote obligatorio,
y perder un combate con todo el equipo debilitado termina la partida aunque queden Pokémon en el PC.

Cláusulas opcionales más usadas (F1): **duplicados** (si lo primero que sale es de una línea evolutiva que ya se tiene, no cuenta y se sigue buscando);
**shiny** (un variocolor se puede atrapar aunque no sea el primero); **regalos** (los Pokémon que da un personaje se aceptan aparte del encuentro de la zona);
**tope de nivel** (nadie por encima del as del siguiente líder); **estilo Fijo**; **límites de objetos** (sin objetos en combate, sin curas, sin objetos equipados);
**inicio lento** (los encuentros anteriores a tener Poké Balls no cuentan). «Hardcore» es la etiqueta de las variantes que limitan objetos y sobrenivel.

**Randomlocke (F1, F3).** Un Nuzlocke sobre un juego aleatorizado. El hilo de F3 aleatoriza iniciales, salvajes, Pokémon fijos y equipos de entrenadores (con
fuerza parecida y el rival conservando su inicial), y corrige las evoluciones imposibles. Movimientos, habilidades, tipos y objetos quedan a gusto del jugador, con
el aviso de que pueden endurecer mucho la partida.

## 3. Reglas propuestas

Tres modos, que se eligen una vez al empezar la partida (hoja, panel a): **Normal**, **Nuzlocke**, **Randomlocke**. El tope de nivel no es un modo: es un mecanismo de la historia (3.1).

### 3.1 Tope de nivel: lo fijan los eventos de la historia

El tope vive en **una variable de evento**; un guion la sube en los momentos que Noom elija (`setvar VAR_..., n`). No depende de las medallas y no tiene pantalla propia.
Ningún Pokémon gana experiencia ni nivel por encima de ese valor (combate, Repartir Exp., Caramelo Raro, Caramelos Exp., guardería).

El motor ya lo trae: con `B_LEVEL_CAP_TYPE = LEVEL_CAP_VARIABLE`, `GetCurrentLevelCap()` (`src/caps.c`) devuelve `VarGet(B_LEVEL_CAP_VARIABLE)` [leído]. Tres cosas a tener en cuenta:
- `include/caps.h` no compila si `B_LEVEL_CAP_VARIABLE` es 0 con ese tipo [leído]: hay que darle una variable.
- **Variable libre propuesta: `VAR_UNUSED_0x40F7`** (`include/constants/vars.h`). Nadie la nombra en `src/`, `data/` ni `include/` [buscado]; el mismo número solo aparece en `include/constants/vars_frlg.h`, que es de la compilación de Rojo Fuego. Están igual de libres `0x40F8` a `0x40FD`. **No** sirven `VAR_UNUSED_0x404E` ni `0x4083`: las usa el DexNav (`include/config/dexnav.h`) [leído].
- `InitEventData` (`src/event_data.c`) pone todas las variables a 0 al empezar partida [leído], y con tope 0 `TryIncrementMonLevel` no dejaría subir a nadie. Propuesta: que `GetCurrentLevelCap()` trate el 0 como «sin tope» (`MAX_LEVEL`), o que la partida nueva escriba el primer valor.

**Momentos de la historia de Hoenn donde un guion podría subirlo (propuesta para que Noom la edite; los valores finales los pone él).** La columna de referencia es el nivel más alto del siguiente rival fuerte, leído en `src/data/trainers.party`; no es el valor del tope.

| # | Momento (el guion sube el tope aquí) | Siguiente rival fuerte | Su nivel más alto | Tope |
|---|---|---|---|---|
| 1 | Al recibir el inicial | Rival en la Ruta 103 | 5 | por decidir |
| 2 | Tras vencer al rival en la Ruta 103 | Petra | 15 | por decidir |
| 3 | Tras la Medalla Piedra | Rival en Férrica (15), Marcial | 19 | por decidir |
| 4 | Tras la Medalla Puño | Rival en la Ruta 110 (20), Erico | 24 | por decidir |
| 5 | Tras la Medalla Dinamo | Magno en el Monte Cenizo (25), Candela | 29 | por decidir |
| 6 | Tras la Medalla Calor | Norman | 31 | por decidir |
| 7 | Tras la Medalla Equilibrio | Rival en la Ruta 119 (31), Alana | 33 | por decidir |
| 8 | Tras la Medalla Pluma | Rival en Calagua (34), Magno en la Guarida Magma | 39 | por decidir |
| 9 | Tras la Guarida Magma | Vito y Leti | 42 | por decidir |
| 10 | Tras la Medalla Mente | Magno en Algaria (44), Aquiles en la Caverna Abisal | 43–44 | por decidir |
| 11 | Tras despertar a Rayquaza | Galano | 46 | por decidir |
| 12 | Tras la Medalla Lluvia | Blasco en la Calle Victoria (45), Alto Mando (49–55), Plubio | 58 | por decidir |
| 13 | Al entrar en el Hall de la Fama | — | — | sin tope (por decidir) |

Todos los niveles de la tabla se leyeron en `trainers.party` (los de líderes y Liga coinciden con F2 y F4); Aquiles, de la entrada `ARCHIE` (41, 41, 43). El orden de los sucesos es el de Esmeralda de memoria: **sin comprobar** contra los guiones de `data/maps/`, y la historia de Kuronia puede cambiarlo.

### 3.2 Nuzlocke

| Regla | Lo obliga el juego | Queda al jugador |
|---|---|---|
| Primer encuentro de cada zona | Sí: fuera del primero, las Poké Balls no se pueden lanzar | — |
| El primero se debilita o huye | Sí: la zona pasa a «Derrotado» o «Huyó» y queda cerrada | — |
| Debilitado = perdido | Sí: no se cura ni se revive; al acabar el combate va a la caja «Caídos» y no puede salir de ella (3.4) | — |
| Mote obligatorio | Sí: sin la pregunta Sí/No, se abre el teclado | El mote |
| Sin equipo vivo = fin | Sí: partida terminada (decisión 3) | — |
| Cláusula de duplicados | Opción al empezar (por defecto Sí) | Activarla |
| Cláusula shiny | Opción al empezar (por defecto Sí) | Activarla |
| Pokémon de regalo, huevos y fijos | Opción: «Permitidos» (aparte de la zona) o «Cuentan como encuentro» | Elegir |
| Tope de nivel | El de la historia, igual que en Normal (3.1) | — |
| Estilo de combate Fijo | Opción al empezar | Elegir |
| Objetos en combate | Opción al empezar | Elegir |
| Encuentros antes de tener Poké Balls | No cuentan (inicio lento, F1): la zona sigue «Pendiente» | — |

### 3.3 Randomlocke

Todas las reglas del Nuzlocke, más lo que se sortea con una semilla fijada al empezar la partida (la misma partida da siempre lo mismo):

| Se aleatoriza | Propuesta |
|---|---|
| Pokémon salvajes | Sí, por zona y ranura: la misma hierba da siempre la misma lista sorteada |
| Iniciales | Sí, tres al azar de fase básica |
| Equipos de entrenadores | Sí, por fuerza parecida (suma de stats base cercana); líderes incluidos |
| Pokémon fijos y de regalo | Sí |
| Movimientos, habilidades, tipos, objetos | No en la primera versión (F3 los deja opcionales y avisa de que desequilibran) |
| Legendarios y megas en salvajes y rivales | Fuera del sorteo hasta la medalla 8 (decisión 2) |

### 3.4 Caja «Caídos» (Nuzlocke y Randomlocke)

- **Qué caja:** la última del PC, la 14 (índice 13 de `TOTAL_BOXES_COUNT = 14`, 30 sitios cada una; `include/pokemon_storage_system.h` [leído]), con el nombre «Caídos» fijo. En estos modos deja de ser una caja normal.
- **Cuándo entra:** al terminar el combate, no en mitad. En `CB2_EndWildBattle`, `CB2_EndScriptedWildBattle` y `CB2_EndTrainerBattle` (`src/battle_setup.c`) [leídas las dos primeras; la tercera, por búsqueda]: por cada Pokémon del equipo con 0 PS, `SetBoxMonAt(13, GetFirstFreeBoxSpot(13), &mon->box)` (`src/pokemon_storage_system.c`, ambas existen [leído]), se vacía su sitio y `CompactPartySlots()` cierra el hueco. El objeto que llevaba vuelve a la mochila [sin comprobar la función].
- **No se cura:** `HealPlayerBoxes` (`src/script_pokemon_util.c`), que con `OW_PC_HEAL >= GEN_8` cura las cajas, debe saltarse esta [leído que recorre todas].
- **No puede salir:** en el PC, las acciones de la caja se deciden en `SetMenuTexts_Mon` y se ejecutan en los casos `MENU_WITHDRAW`, `MENU_MOVE`, `MENU_SHIFT`, `MENU_PLACE` (`src/pokemon_storage_system.c`) [vistos por búsqueda, no leídos enteros]: en la caja Caídos solo quedarían «Datos» y «Atrás»; tampoco se puede depositar en ella ni liberar (decisión 4).
- **Las capturas no caen ahí:** `CopyMonToPC` (`src/pokemon.c`) recorre todas las cajas buscando sitio [leído]: debe saltarse la 14.
- **Si se llena (30 caídos):** se propone que la caja anterior (la 13) pase a ser también de caídos, y así hacia atrás; si esa tiene Pokémon vivos, se libera al caído más antiguo. Decisión 5.
- **Veneno fuera de combate:** `OW_POISON_DAMAGE` está en `GEN_LATEST` [leído], que según su comentario ya no hace daño al andar: nadie cae fuera de combate [sin probar].
- **Fin de partida:** si tras mover a los caídos no queda nadie vivo en el equipo, se aplica la regla de «sin equipo vivo».
- Panel d de la hoja: los caídos en gris, el elegido en color, solo «Datos». El aspecto real dependerá del rediseño de las cajas, que sigue en pausa.

### 3.5 «Nivelar»: acción del menú de pausa (los tres modos)

Sube a cada Pokémon del equipo hasta el **tope menos 2**. El que ya está en ese nivel o por encima no cambia. Los huevos no cuentan. Paneles c1 a c4.

Cómo lo haría el código, con lo que ya existe:
1. **Experiencia.** Para cada uno: `objetivo = GetCurrentLevelCap() - 2`; si `GetMonData(mon, MON_DATA_LEVEL) < objetivo`, su experiencia pasa a `gExperienceTables[gSpeciesInfo[especie].growthRate][objetivo]` y lo ganado es la diferencia con `MON_DATA_EXP`. Es la misma cuenta que hace el Caramelo Raro en el efecto de objeto de `src/pokemon.c` (experiencia del nivel siguiente) y la guardería en `GetExpAtLevelCap` (`src/daycare.c`) [leído]. Después `CalculateMonStats(mon)`.
2. **Lo que se ve.** El menú de pausa ya dibuja el equipo en seis tarjetas de 76×44, tres por fila (`DrawCard`, `src/kuronia_pause.c`; `CARD_PITCH_X = 80`) con su icono [leído]: «+experiencia» va sobre el icono de cada tarjeta y el nivel nuevo en su cabecera. Suena `FANFARE_LEVEL_UP`, el mismo que usa `ItemUseCB_RareCandy` [leído], una vez; `SE_EXP` existe para la cuenta [leído en `include/constants/songs.h`].
3. **Movimientos, uno a uno por Pokémon y nivel a nivel.** Es el bucle de `Task_TryLearnNewMoves` y `Task_TryLearningNextMove` (`src/party_menu.c`): para cada nivel entre el antiguo + 1 y el nuevo, `MonTryLearningNewMove` (`src/pokemon.c`); si aprende, `DisplayMonLearnedMove`; si ya sabe cuatro (`MON_HAS_MAX_MOVES`), `DisplayMonNeedsToReplaceMove` → `Task_ReplaceMoveYesNo` → el resumen para elegir cuál olvidar (`CB2_ShowSummaryScreenToForgetMove`) → vuelta por `CB2_ReturnToPartyMenuWhileLearningMove`; decir que no pasa por `StopLearningMovePrompt` [todo leído]. Esas tareas son `static` y hablan con el menú de equipo (`gPartyMenu.slotId`, `DisplayPartyMenuMessage`): **la pantalla que toma el relevo es el menú de equipo** (panel c3), como con un caramelo.
4. **Evolución, al acabar los movimientos de ese Pokémon.** `PartyMenuTryEvolution` (`src/party_menu.c`) llama a `GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, ...)` y, si hay destino, a `BeginEvolutionScene` con `gCB2_AfterEvolution` como vuelta [leído]. La pantalla de evolución enseña ella misma los movimientos de la forma nueva (`MonTryLearningNewMoveEvolution`, `src/evolution_scene.c`) [visto por búsqueda].
5. **Con B** mantenida durante la evolución, esta se detiene (`EVOSTATE_CANCEL` en `src/evolution_scene.c`, solo si `canStopEvo`) [leído]: el Pokémon se queda con el nivel nuevo sin evolucionar, y volverá a intentarlo la próxima vez que suba de nivel, como siempre.
6. **Otra vez y el siguiente.** Al volver de la evolución se pregunta de nuevo por si le toca otra (un Mudkip que pasa del 5 al 48 evoluciona dos veces), y luego se pasa al siguiente del equipo. El combate ya encadena evoluciones de varios Pokémon así: `TryEvolvePokemon` y `WaitForEvoSceneToFinish` (`src/battle_main.c`) [vistos por búsqueda]. Al acabar el último, vuelta al menú de pausa.

Límites que hay que conocer:
- Un salto largo pregunta por **cada** movimiento del camino: del 5 al 48 pueden ser más de diez preguntas por Pokémon. Así se comporta hoy el Caramelo Exp. Decisión 7.
- Los movimientos que la forma evolucionada aprende en niveles ya pasados no se ofrecen (pasa igual con los caramelos); se recuperan con el recordador de movimientos, que el menú de equipo incluye (`move_relearner.h` en `src/party_menu.c`) [sin comprobar que esté activo].
- No da puntos de esfuerzo ni amistad. Evoluciones por amistad, objeto o intercambio no se disparan salvo que su condición ya se cumpla.
- Debilitados: se propone que también suban (siguen debilitados).

Dónde entra en la rueda: las entradas son el enum `KPAUSE_*` (`include/kuronia_pause.h`), con su icono en `sIconGfx` y su nombre en `sOptionNames` (`src/kuronia_pause.c`), y `sKuroniaPauseActions` las une a `MENU_ACTION_*` en `src/start_menu.c`; `OpenKuroniaPause` solo pone las que están activas [leído]. Una entrada nueva pide **un icono de 32×32 nuevo** (normal y encendido): en la hoja es un apaño de dos flechas, no arte. Teclas ya usadas en la pausa: cruceta, A, B, START y SELECT (`KuroniaPause_Input`) [leído]; L y R están libres.

## 4. Qué trae ya el motor y por dónde entra cada regla

### 4.1 Tope de nivel

`include/config/caps.h` está hoy en `B_EXP_CAP_TYPE = EXP_CAP_NONE`, `B_LEVEL_CAP_TYPE = LEVEL_CAP_NONE`, `B_RARE_CANDY_CAP = FALSE` [leído]: el tope existe pero está apagado.
Son constantes de compilación. Propuesta: `EXP_CAP_HARD`, `LEVEL_CAP_VARIABLE` con `B_LEVEL_CAP_VARIABLE = VAR_UNUSED_0x40F7` (renombrada) y `B_RARE_CANDY_CAP TRUE`; ver 3.1 para el valor 0.
La tabla por medallas `sLevelCapFlagMap` de `src/caps.c` deja de usarse. Vale para los tres modos, porque el tope es de la historia [sin comprobar en la ROM].

| Vía para subir | Archivo y función | Estado con las constantes encendidas |
|---|---|---|
| Experiencia de combate y Repartir Exp. | `src/battle_script_commands.c`, `Cmd_getexp` (llama a `GetSoftLevelCapExpValue` y recorta lo que pasa del tope) | Cubierto [leído] |
| Subida de nivel en sí | `src/pokemon.c`, `TryIncrementMonLevel` (no sube si `nextLevel > GetCurrentLevelCap()`) | Cubierto [leído] |
| Caramelo Raro | `src/party_menu.c`, `ItemUseCB_RareCandy` (no aplica el efecto si ya está en el tope) | Cubierto [leído] |
| Caramelos Exp. | `src/pokemon.c`, rama de `sExpCandyExperienceTable` dentro del efecto de objeto (recorta la experiencia al tope) | Cubierto [leído] |
| Guardería | `src/daycare.c`, `TakeSelectedPokemonFromDaycare` y `GetNumLevelsGainedFromSteps` | Cubierto siempre, también hoy [leído] |
| Capturar un salvaje por encima del tope | `src/battle_script_commands.c`, `Cmd_givecaughtmon`; nivel elegido en `src/wild_encounter.c`, `ChooseWildMonLevel` | **Hueco**: nada lo impide |
| Regalos y fijos (`givemon`, `setwildbattle`) | `src/script_pokemon_util.c`, `ScriptGiveMon`, `ScriptGiveMonParameterized`, `CreateScriptedWildMon` | **Hueco** |
| Intercambio con un personaje | `src/trade.c`, `CreateInGameTradePokemon` | **Hueco** |
| Intercambio por cable o inalámbrico | `src/trade.c`, `TradeMons` | **Hueco** |
| Entreno base (sacos) | `src/kuronia_training.c` | No da experiencia ni nivel: solo se halló una lectura del nivel para mostrarlo [leído por búsqueda, no entero] |
| Frente de Batalla, Colina Entrenador | `src/battle_tower.c`, `src/trainer_hill.c` | Tocan nivel de rivales o temporal [sin comprobar] |
| Menú de depuración | `src/debug.c` | [sin comprobar]; no cuenta para el jugador |

Para los cuatro huecos, la regla «por ningún medio» pide una sola pieza nueva: al entrar un Pokémon en el equipo o en las cajas, si su nivel supera el tope,
bajarlo al tope (experiencia justa de ese nivel y stats recalculados). El sitio común es `GiveCapturedMonToPlayer` (`src/pokemon.c`) para capturas [leído que existe;
**sin comprobar** que regalos e intercambios pasen por él]. Alternativa más simple: no dejar lanzar la Ball o rechazar el intercambio. Ver decisión 9.

Aviso al llegar al tope: Noom quitó esa pantalla. Queda, si se quiere, una línea de texto en el combate cuando `Cmd_getexp` recorta la experiencia a 0, y el «no tendrá efecto» que `ItemUseCB_RareCandy` ya muestra [leído]. Sin pantalla propia.

### 4.2 Nuzlocke

| Regla | Archivo y función | Nota |
|---|---|---|
| Saber la zona | `gMapHeader.regionMapSectionId` (`MAPSEC_*`, `include/constants/region_map_sections.h`) | Un solo estado por nombre de zona: todos los pisos de una cueva cuentan como una, que es lo que piden las reglas [leído] |
| Marcar zona visitada | `src/overworld.c`, `LoadMapFromCameraTransition` y `LoadMapFromWarp` | Ambas existen [leído]; el punto exacto dentro de ellas, sin comprobar |
| Qué salvaje sale | `src/wild_encounter.c`, `TryGenerateWildMon` → `CreateWildMon`; pesca en `GenerateFishingWildMon`; golpe roca en `RockSmashWildEncounter`; Dulce Aroma en `SweetScentWildEncounter` | Hierba, agua, rocas y pesca acaban en `CreateWildMon` [leído]; Dulce Aroma llama a `TryGenerateWildMon` [leído por búsqueda]; golpe roca sin comprobar |
| Resultado del primer encuentro | `src/battle_setup.c`, `CB2_EndWildBattle`, leyendo `gBattleOutcome` | `B_OUTCOME_CAUGHT` → capturado; `B_OUTCOME_WON` → derrotado; `B_OUTCOME_MON_FLED` y `B_OUTCOME_MON_TELEPORTED` → huyó; `B_OUTCOME_RAN` y `B_OUTCOME_PLAYER_TELEPORTED` (huyó el jugador) → decisión 10 [leído] |
| Fijos y legendarios | `src/battle_setup.c`, `CB2_EndScriptedWildBattle` | Otro final de combate: hay que tratarlo aparte [leído] |
| Prohibir la Ball fuera del primero | `src/item_use.c`, `GetBallThrowableState` (ya devuelve `BALL_THROW_UNABLE_DISABLED_FLAG` con `WE_FLAG_NO_CATCHING`) | Se añade la condición del modo; el mensaje de «no se puede» ya existe [leído] |
| Duplicados | Misma comprobación, antes de gastar el encuentro: línea evolutiva con `GetSpeciesPreEvolution` (`src/pokemon.c`) y la bandera de capturado de la Pokédex (`GetSetPokedexFlag`) | Usar la Pokédex cuenta también a los ya perdidos; para «que tengas ahora» habría que recorrer equipo y cajas [sin comprobar el coste] |
| Shiny | `IsMonShiny` (`src/pokemon.c`) sobre el rival, en la misma comprobación | [leído que existe] |
| Mote obligatorio | `src/battle_script_commands.c`, `Cmd_trygivecaughtmonnick` (hoy pregunta Sí/No) | Saltar la pregunta; el teclado deja salir con B y nombre vacío [sin comprobar] |
| Debilitado = perdido | Bloquear la cura: `src/script_pokemon_util.c`, `HealPlayerParty` → `HealPokemon` (`src/pokemon.c`); revivir: rama `ITEM4_REVIVE` del efecto de objeto en `src/pokemon.c`; Ceniza Sagrada: `ItemUseOutOfBattle_SacredAsh` (`src/item_use.c`); movimiento Plegaria Vital: `HandleSetEffectRevivalBlessing` (`src/battle_set_effect.c`) | Los cuatro existen [leído]; con `OW_PC_HEAL >= GEN_8` `HealPlayerParty` cura también las cajas: los caídos guardados no deben curarse |
| Dónde va el caído | A la caja «Caídos», al acabar el combate: ver 3.4 | Decidido por Noom |
| Fin de partida | `src/battle_setup.c`: `CB2_EndWildBattle` y `CB2_EndTrainerBattle` llaman a `CB2_WhiteOut` cuando `IsPlayerDefeated` | En modo Nuzlocke, en vez de eso, la pantalla de fin [leído] |
| Regalos y huevos | `ScriptGiveMon`, `ScriptGiveEgg` (`src/script_pokemon_util.c`) | Según la opción, gastan o no el encuentro de la zona [leído que existen] |
| Estilo Fijo | `gSaveBlock2Ptr->optionsBattleStyle` (`include/global.h`), fila `OPT_BATTLE_STYLE` de `src/kuronia_options.c` | Fijarlo y apagar la fila en Opciones [leído] |
| Objetos en combate | `IsAllowedToUseBag` (`src/battle_util.c`), que lee la variable `B_VAR_NO_BAG_USE` (sin mochila contra entrenadores o en todo combate) | Existe [leído]; si la variable está asignada en la configuración, sin comprobar |

Casos que hay que decidir en el código y que las reglas no resuelven solas: combates salvajes dobles (`WE_DOUBLE_WILD_CHANCE` está en 0, no ocurren hoy [leído]);
errantes (`BattleSetup_StartRoamerBattle`); Zona Safari (`CB2_EndSafariBattle`); el tutorial de Blasco (`StartWallyTutorialBattle`), que no debe gastar la Ruta 102;
el primer combate con el inicial (`CB2_EndFirstBattle`), que no debe gastar la Ruta 101; repelentes (no hay encuentro, no se gasta nada).

### 4.3 Randomlocke

| Qué | Archivo y función | Nota |
|---|---|---|
| Salvajes | `src/wild_encounter.c`, `CreateWildMon(species, level)` | Sustituir la especie por una función de (semilla, zona, especie original): estable y sin guardar tablas [leído el punto] |
| Entrenadores | `src/battle_main.c`, `CreateNPCTrainerPartyFromTrainer` | Existe [leído por búsqueda]; movimientos fijados del equipo original dejarían de valer: usar los de nivel [sin comprobar] |
| Iniciales | `src/kuronia_starter.c` | [sin comprobar]: no se leyó cómo guarda las tres especies |
| Fijos y regalos | `CreateScriptedWildMon`, `ScriptGiveMon` (`src/script_pokemon_util.c`) | Mismo sustituto [leído que existen] |
| Semilla | 4 bytes nuevos en la partida | Fijada al empezar |
| Zona de la Pokédex y DexNav | `src/pokedex_area_screen.c`, `src/dexnav.c`, `GetLocalWildMon` (`src/wild_encounter.c`) | Leen las tablas originales: mostrarían hábitats falsos [sin comprobar]; en este modo, «Zona desconocida» |

### 4.4 Dónde se elige el modo

- Partida nueva: `src/kuronia_main_menu.c` (`CB2_KuroniaMainMenu`) deja la elección en `gKuroniaMenuChoice` y `src/main_menu.c` la ejecuta; el género ya tiene pantalla propia
  (`KGender_Open`, llamada desde `main_menu.c`) [leído]. La pantalla de modo iría igual: una pantalla nueva antes de la charla, o justo antes o después del género.
- `NewGameInitData` (`src/new_game.c`) borra `SaveBlock1` y `SaveBlock3` (`ClearSav1`, `ClearSav3`) pero **no** `SaveBlock2` [leído]: el modo debe escribirse después de esa llamada o en `SaveBlock2`.
- Solo tres modos: Normal, Nuzlocke, Randomlocke. El tope no se elige.
- Opciones (`src/kuronia_options.c`): siete filas hoy (`OPT_TEXT_SPEED` … `OPT_LANGUAGE`) [leído]. Propuesta: el modo **no** se cambia ahí; como mucho una fila que lo muestre, apagada.
- La pantalla de zonas (panel b): entrada nueva. Sitio propuesto: el menú de pausa (`src/kuronia_pause.c`), solo visible en Nuzlocke y Randomlocke [sin comprobar si el carrusel admite una entrada condicional].

## 5. Qué se guarda

| Dato | Tamaño | Dónde |
|---|---|---|
| Modo (3 valores) y reglas elegidas (duplicados, shiny, regalos, estilo, objetos) | 1 byte: 2 + 5 bits, sobra 1 | `gSaveBlock2Ptr->pokedex.filler` (`include/global.h`): quedan 88 bytes libres tras los del entreno [leído] |
| Semilla del Randomlocke | 4 bytes | Mismo relleno |
| Partida terminada (Nuzlocke perdido) | 1 bit | El que sobra arriba |
| Estado por zona | 3 bits: 0 no visitada, 1 pendiente, 2 capturado, 3 derrotado, 4 huyó (quedan 3 valores libres) | Ver abajo |
| Especie del primer encuentro (para el icono y el nombre de la lista) | 11 bits si hay menos de 2048 especies [sin comprobar el número exacto] | Ver abajo |
| Tope de nivel | 0 bytes nuevos | La variable de evento `VAR_UNUSED_0x40F7`, que ya se guarda con las demás en `SaveBlock1` |
| Caído | 0: es caído el que está en la caja 14 | Cuántas cajas son de caídos si se llena la 14: 1 byte más en el relleno |

Estado y especie caben juntos en **2 bytes por zona**. Hay unas 210 zonas (`MAPSEC_COUNT`; el JSON de secciones tiene 209 entradas, número exacto de la constante sin comprobar)
y 141 de ellas tienen datos de salvajes sumando Hoenn y Kanto (contado con un guion sobre `src/data/wild_encounters.json` y los `map.json`). Tabla completa: **unos 420 bytes**.
- `SaveBlock3` admite 1624 bytes y con la configuración actual solo usa 1 (`dexNavChain`; el resto de campos están apagados por configuración) [leído]: cabe de sobra, y `ClearSav3` lo limpia en cada partida nueva.
- Sin la especie (solo estado, 3 bits): 79 bytes, que cabrían en el relleno de 88; pero la lista perdería el icono de lo capturado, que Noom pidió. Se recomienda `SaveBlock3`.
- El mote y el nivel del capturado **no** se guardan en la tabla: la lista muestra especie e icono.

## 6. La hoja (`previews/menu/desafio_boceto.png`)

| Panel | Qué enseña |
|---|---|
| a | Partida nueva: los tres modos a la izquierda, a la derecha lo que hace el elegido y «No se cambia después» |
| a2 | Reglas del modo antes de empezar: cinco filas con su valor y una línea que explica la elegida; START empieza |
| b | Zonas visitadas: recuento en la franja («Capturados 7 · Perdidos 2 · Pendientes 3»), cinco filas con icono, zona, especie y estado; SELECT deja solo las pendientes. Los perdidos van dibujados con la manera 1 |
| b2 | «Derrotado» y «Huyó», cuatro maneras numeradas: 1, el icono real en gris con una marca pequeña en la esquina; 2, el icono a color, la fila apagada y el símbolo a la derecha; 3, solo un símbolo (Poké Ball rota, huellas); 4, el icono desvanecido y solo la palabra |
| c1 | Menú de pausa con la acción nueva «Nivelar» elegida (icono provisional) |
| c2 | Justo después: «+experiencia» sobre el icono de cada tarjeta y el nivel nuevo en la cabecera; «Igual» en los que no cambian |
| c3 | Lo que sigue para uno con algo pendiente: el menú de equipo con la pregunta del movimiento |
| c4 | El orden por cada Pokémon: experiencia, movimientos, olvidar, evolución, otra evolución, siguiente |
| d | Caja «Caídos»: treinta sitios, los caídos en gris, solo «Datos» |

Medidas: en b, cinco filas de 25 px (marco de 32×23 con el icono a tres cuartos, como la lista de la Pokédex); el nombre de zona tiene 78 px. En b2 la marca de la esquina mide 11×11 y los símbolos sueltos 13×13: se leen a tamaño real, pero la Poké Ball rota es la menos clara.
En c2 **caben**: el equipo no va en una fila de seis sino en tarjetas de 76 px, tres por fila; el número más largo posible («+1250000», de nivel 1 a 100 en el grupo lento) mide menos que la tarjeta. Seis iconos en una sola fila (40 px cada uno) no dejarían sitio a siete cifras.
c1 y c2 están pintados encima de una captura real del menú de pausa (`menu_pausa_carrusel_real.png`), y c3 sobre una captura antigua del menú de equipo (`equipo_real.png`), por eso salen en inglés y con el equipo de pruebas; los números de c2 son de ejemplo (tope 50).
Dibujado sin referencia: marcas, símbolos y colores de estado de b y b2, el icono de «Nivelar», la etiqueta oscura bajo los números de c2, el cuadro de texto de c3 y toda la caja d.
Según `CLAUDE.md` la pantalla debería añadirse a `ui_mocks2.py` y a `docs/inventario_ui.md`; no se hizo porque el encargo solo permite cuatro archivos.

## 7. Riesgos

1. **Tope en 0.** La variable empieza en 0 en cada partida nueva: si ningún guion la pone y el 0 no se trata como «sin tope», nadie sube de nivel. Y un guion que se salte deja el tope atrasado.
2. **Bloqueos del Nuzlocke.** Sin Pokémon vivos que sepan Corte, Surf o Fuerza la historia se atasca; y un equipo de un solo Pokémon vivo en un combate doble obligatorio (Vito y Leti).
3. **Curación de cajas** (`HealPlayerBoxes`) y cualquier guion que cure (`special HealPlayerParty` en casas, tras la Liga): cada uno es una vía para revivir.
4. **Combates que el juego obliga a perder o que no deben contar** (tutorial de Blasco, primer combate): si gastan zona o matan, el modo nace roto.
5. **Randomlocke y guiones.** Combates escritos para una especie concreta (Kecleon invisible, Zigzagoon de Abedul, legendarios de la trama, megas) pueden romperse al cambiar la especie.
6. **Randomlocke y tamaño.** Elegir «fuerza parecida» pide recorrer especies en el momento; coste sin medir.
7. **Intercambios** traen Pokémon sobre el tope y fuera de la regla del primer encuentro: lo más simple es cerrarlos en los modos desafío.
8. **Relleno de `SaveBlock2`.** `NewGameInitData` no lo limpia y `ResetPokedex` (`src/pokedex.c`) no toca el relleno [leído]: el modo quedaría de una partida a la siguiente si no se escribe siempre.
   Lo mismo parece pasar hoy con los sacos y las fichas del entreno (`kuroniaBags`, `kuroniaTokens`: fuera de `kuronia_training.c` nadie los nombra) [sin comprobar en la ROM].
9. **Mapas nuevos de Kuronia.** La zona sale del `regionMapSectionId` de cada mapa: un mapa con la sección mal puesta contaría como otra zona.

10. **«Nivelar» quita el entrenamiento.** Gratis y sin límite, deja sin sentido la experiencia de combate por debajo del tope menos 2; es lo que se busca en un juego con tope, pero conviene decidirlo (decisión 6).
11. **«Nivelar» depende de tareas `static` del menú de equipo**: habrá que abrirles una entrada o pasar por él; y encadenar seis Pokémon con evoluciones es el camino menos probado.
12. **Caja Caídos**: quien ya tenga Pokémon en la caja 14 al activarse la regla; en partida nueva está vacía, así que solo afecta si el modo pudiera cambiarse (no puede).

## 8. Decisiones que necesita Noom

Ya decididas por Noom: tres modos; tope por eventos de la historia; el caído va a la caja «Caídos»; sin pantalla de tope.

1. ¿Qué manera de dibujar «Derrotado» y «Huyó» (panel b2, 1 a 4)? Recomendación: la 1 (se sigue viendo qué especie era).
2. Randomlocke: ¿legendarios y megas desde el principio? Recomendación: fuera del sorteo hasta la medalla 8.
3. Sin equipo vivo: ¿se acaba la partida o se avisa y sigue como Normal? Recomendación: avisar y seguir como Normal, sin borrar nada.
4. Caja Caídos: ¿se pueden liberar los caídos desde ella? Recomendación: no; solo verlos.
5. Caja Caídos llena (30): ¿la caja anterior pasa a ser de caídos, o se libera al más antiguo? Recomendación: usar la caja anterior.
6. «Nivelar»: ¿entrada nueva en la rueda (pide un icono nuevo de 32×32) o atajo con R en la barra? ¿Gratis o limitada? Recomendación: entrada en la rueda, gratis y sin límite, visible solo cuando hay tope y alguien por debajo del tope menos 2.
7. «Nivelar» con salto largo: ¿preguntar cada movimiento del camino (como el Caramelo Exp.) o aprender solo en huecos libres y dejar el resto al recordador? Recomendación: preguntar cada uno; es lo que ya hace el motor.
8. Tabla de momentos y valores del tope (3.1): Noom pone los números. ¿Valor 0 = sin tope? Recomendación: sí.
9. Pokémon que llega por encima del tope (captura, regalo, intercambio): ¿se baja al tope o se impide? Recomendación: bajarlo, e intercambios cerrados en Nuzlocke y Randomlocke.
10. Huir del primer encuentro: ¿zona perdida o pendiente? Recomendación: perdida («Huyó»); antes de tener Poké Balls, pendiente.
11. ¿Dónde se abre la pantalla de zonas? Recomendación: en el menú de pausa, solo en Nuzlocke y Randomlocke.

## Decisiones de Noom del 28 dic 2026 (tarde)

- **Fondo** de las pantallas de desafío: el celeste 5 de `desafio_celestes_boceto.png` (`FONDO = 'celeste'` en `challenge_mock.py`).
- **Zonas visitadas:** una Poké Ball en la esquina del marco dice el estado (entera: capturado; gris: derrotado; solo el aro: huyó). Sin X, sin flecha y sin contador «x de y» en ninguna pantalla.
- **Caja Caídos:** sin «7 de 30». El objeto que lleva el Pokémon que cae **vuelve a la mochila**.
- **Vidas:** es una regla que se fija al empezar la partida (con vidas o sin ellas). Una vez empezada, el modo y sus reglas no se cambian. Si hay vidas y se pierden todas, la partida **pasa a modo Normal**.
  - Sin decidir: qué quita una vida y cuántas se pueden elegir.
- **Nivelar:** quien no sube no lleva la palabra «Igual», y la experiencia ganada va sin placa oscura detrás (ya en la ROM).
