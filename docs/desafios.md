# Modos desafío: tope de nivel, Nuzlocke y Randomlocke (T5, fase A)

Documento de diseño para Noom. **No hay código escrito**: esto dice qué reglas se proponen, por dónde entrarían en el motor y qué falta decidir.
Hoja: `previews/menu/desafio_boceto.png` (guion `tools/title_mock/challenge_mock.py`). Fecha: 28 dic 2026.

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

Cuatro modos, que se eligen una vez al empezar la partida (hoja, panel a): **Normal**, **Tope de nivel**, **Nuzlocke**, **Randomlocke**.

### 3.1 Tope de nivel (solo, y dentro de los otros dos)

| Tramo de la historia | Se cierra al conseguir | Tope |
|---|---|---|
| Inicio | Medalla 1 (Petra) | 15 |
| | Medalla 2 (Marcial) | 19 |
| | Medalla 3 (Erico) | 24 |
| | Medalla 4 (Candela) | 29 |
| | Medalla 5 (Norman) | 31 |
| | Medalla 6 (Alana) | 33 |
| | Medalla 7 (Vito y Leti) | 42 |
| | Medalla 8 (Galano) | 46 |
| Liga (Sixto 49, Fátima 51, Nívea 53, Dracón 55, Plubio 58) | Campeón | 58 |
| Después de la Liga | — | 100 (sin tope) |

Es, número por número, la tabla que ya está escrita en `sLevelCapFlagMap` (`src/caps.c`, `GetCurrentLevelCap`) [leído] y la de F2/F4. F2 baja el tope dentro de la
Liga miembro a miembro (49, 51, 53, 55, 58); aquí se propone un solo 58 porque entre salas no se puede entrenar y cinco tramos más no cambian nada.
F2 añade 78 para Máximo en Cascada Meteoro; se propone dejarlo libre (decisión 3).

**Lo que obliga el juego:** ningún Pokémon gana experiencia ni nivel por encima del tope (combate, Repartir Exp., Caramelo Raro, Caramelos Exp., guardería).
**Lo que queda al jugador:** nada; es automático. El aviso sale la primera vez que uno llega al tope (hoja, panel c).

### 3.2 Nuzlocke

| Regla | Lo obliga el juego | Queda al jugador |
|---|---|---|
| Primer encuentro de cada zona | Sí: fuera del primero, las Poké Balls no se pueden lanzar | — |
| El primero se debilita o huye | Sí: la zona pasa a «Derrotado» o «Huyó» y queda cerrada | — |
| Debilitado = perdido | Sí: no se cura ni se revive; va a una caja y no puede salir a combatir (decisión 2) | — |
| Mote obligatorio | Sí: sin la pregunta Sí/No, se abre el teclado | El mote |
| Sin equipo vivo = fin | Sí: partida terminada (decisión 5) | — |
| Cláusula de duplicados | Opción al empezar (por defecto Sí) | Activarla |
| Cláusula shiny | Opción al empezar (por defecto Sí) | Activarla |
| Pokémon de regalo, huevos y fijos | Opción: «Permitidos» (aparte de la zona) o «Cuentan como encuentro» | Elegir |
| Tope de nivel | Siempre activo en este modo (decisión 1) | — |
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
| Legendarios y megas en salvajes y rivales | Fuera del sorteo hasta la medalla 8 (decisión 4) |

## 4. Qué trae ya el motor y por dónde entra cada regla

### 4.1 Tope de nivel

`include/config/caps.h` está hoy en `B_EXP_CAP_TYPE = EXP_CAP_NONE`, `B_LEVEL_CAP_TYPE = LEVEL_CAP_NONE`, `B_RARE_CANDY_CAP = FALSE` [leído]: el tope existe pero está apagado.
Son constantes de compilación, no opciones de partida. Propuesta: encenderlas (`EXP_CAP_HARD`, `LEVEL_CAP_FLAG_LIST`, `B_RARE_CANDY_CAP TRUE`) y que
`GetCurrentLevelCap()` devuelva `MAX_LEVEL` cuando la partida no está en un modo con tope; con tope 100 todo lo de abajo se comporta como ahora [sin comprobar en la ROM].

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
| Frente de Batalla, Colina Entrenador | `src/battle_tower.c`, `src/trainer_hill.c` | Tocan nivel de rivales o temporal [sin comprobar]; posteriores a la Liga, con tope 100 |
| Menú de depuración | `src/debug.c` | [sin comprobar]; no cuenta para el jugador |

Para los cuatro huecos, la regla «por ningún medio» pide una sola pieza nueva: al entrar un Pokémon en el equipo o en las cajas, si su nivel supera el tope,
bajarlo al tope (experiencia justa de ese nivel y stats recalculados). El sitio común es `GiveCapturedMonToPlayer` (`src/pokemon.c`) para capturas [leído que existe;
**sin comprobar** que regalos e intercambios pasen por él]. Alternativa más simple: no dejar lanzar la Ball o rechazar el intercambio. Ver decisión 6.

El aviso (panel c): en `Cmd_getexp`, cuando la experiencia se recorta a 0 por el tope, un mensaje de combate una vez por Pokémon y combate; fuera de combate,
la rama de `ItemUseCB_RareCandy` que hoy dice que no tendrá efecto. Cadenas nuevas `gK...` en español e inglés.

Final de tabla: `FLAG_IS_CHAMPION` se pone en `data/scripts/hall_of_fame.inc` [leído] y además la usan `src/link.c` y `src/link_rfu_3.c` para el enlace; sirve como fin del tope.

### 4.2 Nuzlocke

| Regla | Archivo y función | Nota |
|---|---|---|
| Saber la zona | `gMapHeader.regionMapSectionId` (`MAPSEC_*`, `include/constants/region_map_sections.h`) | Un solo estado por nombre de zona: todos los pisos de una cueva cuentan como una, que es lo que piden las reglas [leído] |
| Marcar zona visitada | `src/overworld.c`, `LoadMapFromCameraTransition` y `LoadMapFromWarp` | Ambas existen [leído]; el punto exacto dentro de ellas, sin comprobar |
| Qué salvaje sale | `src/wild_encounter.c`, `TryGenerateWildMon` → `CreateWildMon`; pesca en `GenerateFishingWildMon`; golpe roca en `RockSmashWildEncounter`; Dulce Aroma en `SweetScentWildEncounter` | Hierba, agua, rocas y pesca acaban en `CreateWildMon` [leído]; Dulce Aroma llama a `TryGenerateWildMon` [leído por búsqueda]; golpe roca sin comprobar |
| Resultado del primer encuentro | `src/battle_setup.c`, `CB2_EndWildBattle`, leyendo `gBattleOutcome` | `B_OUTCOME_CAUGHT` → capturado; `B_OUTCOME_WON` → derrotado; `B_OUTCOME_MON_FLED` y `B_OUTCOME_MON_TELEPORTED` → huyó; `B_OUTCOME_RAN` y `B_OUTCOME_PLAYER_TELEPORTED` (huyó el jugador) → decisión 7 [leído] |
| Fijos y legendarios | `src/battle_setup.c`, `CB2_EndScriptedWildBattle` | Otro final de combate: hay que tratarlo aparte [leído] |
| Prohibir la Ball fuera del primero | `src/item_use.c`, `GetBallThrowableState` (ya devuelve `BALL_THROW_UNABLE_DISABLED_FLAG` con `WE_FLAG_NO_CATCHING`) | Se añade la condición del modo; el mensaje de «no se puede» ya existe [leído] |
| Duplicados | Misma comprobación, antes de gastar el encuentro: línea evolutiva con `GetSpeciesPreEvolution` (`src/pokemon.c`) y la bandera de capturado de la Pokédex (`GetSetPokedexFlag`) | Usar la Pokédex cuenta también a los ya perdidos; para «que tengas ahora» habría que recorrer equipo y cajas [sin comprobar el coste] |
| Shiny | `IsMonShiny` (`src/pokemon.c`) sobre el rival, en la misma comprobación | [leído que existe] |
| Mote obligatorio | `src/battle_script_commands.c`, `Cmd_trygivecaughtmonnick` (hoy pregunta Sí/No) | Saltar la pregunta; el teclado deja salir con B y nombre vacío [sin comprobar] |
| Debilitado = perdido | Bloquear la cura: `src/script_pokemon_util.c`, `HealPlayerParty` → `HealPokemon` (`src/pokemon.c`); revivir: rama `ITEM4_REVIVE` del efecto de objeto en `src/pokemon.c`; Ceniza Sagrada: `ItemUseOutOfBattle_SacredAsh` (`src/item_use.c`); movimiento Plegaria Vital: `HandleSetEffectRevivalBlessing` (`src/battle_set_effect.c`) | Los cuatro existen [leído]; con `OW_PC_HEAL >= GEN_8` `HealPlayerParty` cura también las cajas: los caídos guardados no deben curarse |
| Dónde va el caído | Al acabar el combate (`HandleEndTurn_FinishBattle`, `src/battle_main.c`) [sin comprobar el punto] | Decisión 2 |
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
- Opciones (`src/kuronia_options.c`): siete filas hoy (`OPT_TEXT_SPEED` … `OPT_LANGUAGE`) [leído]. Propuesta: el modo **no** se cambia ahí; como mucho una fila que lo muestre, apagada.
- La pantalla de zonas (panel b): entrada nueva. Sitio propuesto: el menú de pausa (`src/kuronia_pause.c`), solo visible en Nuzlocke y Randomlocke [sin comprobar si el carrusel admite una entrada condicional].

## 5. Qué se guarda

| Dato | Tamaño | Dónde |
|---|---|---|
| Modo (4 valores) y reglas elegidas (duplicados, shiny, regalos, estilo, objetos) | 1 byte: 2 + 5 bits, sobra 1 | `gSaveBlock2Ptr->pokedex.filler` (`include/global.h`): quedan 88 bytes libres tras los del entreno [leído] |
| Semilla del Randomlocke | 4 bytes | Mismo relleno |
| Partida terminada (Nuzlocke perdido) | 1 bit | El que sobra arriba |
| Estado por zona | 3 bits: 0 no visitada, 1 pendiente, 2 capturado, 3 derrotado, 4 huyó (quedan 3 valores libres) | Ver abajo |
| Especie del primer encuentro (para el icono y el nombre de la lista) | 11 bits si hay menos de 2048 especies [sin comprobar el número exacto] | Ver abajo |
| Tope de nivel | 0 | Se deriva de las medallas |
| Caído | 0 si los caídos se reconocen por PS 0 dentro de la caja; 1 bit por Pokémon si hace falta marcarlos | [sin comprobar] si queda algún bit libre en `struct BoxPokemon` |

Estado y especie caben juntos en **2 bytes por zona**. Hay unas 210 zonas (`MAPSEC_COUNT`; el JSON de secciones tiene 209 entradas, número exacto de la constante sin comprobar)
y 141 de ellas tienen datos de salvajes sumando Hoenn y Kanto (contado con un guion sobre `src/data/wild_encounters.json` y los `map.json`). Tabla completa: **unos 420 bytes**.
- `SaveBlock3` admite 1624 bytes y con la configuración actual solo usa 1 (`dexNavChain`; el resto de campos están apagados por configuración) [leído]: cabe de sobra, y `ClearSav3` lo limpia en cada partida nueva.
- Sin la especie (solo estado, 3 bits): 79 bytes, que cabrían en el relleno de 88; pero la lista perdería el icono de lo capturado, que Noom pidió. Se recomienda `SaveBlock3`.
- El mote y el nivel del capturado **no** se guardan en la tabla: la lista muestra especie e icono.

## 6. La hoja (`previews/menu/desafio_boceto.png`)

| Panel | Qué enseña |
|---|---|
| a | Partida nueva: cuatro modos a la izquierda, a la derecha lo que hace el elegido y el aviso «No se cambia después» |
| a2 | Reglas del modo antes de empezar: seis filas con su valor, una línea que explica la fila elegida; START empieza |
| b | Zonas visitadas: recuento en la franja («Capturados 7 · Perdidos 2 · Pendientes 3»), cinco filas a la vista con icono, zona, especie y estado; SELECT deja solo las pendientes |
| c | Tope de nivel: la tabla con las medallas, el tope actual encendido, y el mensaje cuando un Pokémon llega |

Medidas: cinco filas de 25 px en la lista (marco de seis lados de 32×23 con el icono a tres cuartos, como la lista de la Pokédex). Siete filas más bajas no caben con icono.
El nombre de zona tiene 78 px: «Bosque Petalia» cabe; nombres más largos del juego no se midieron. Dibujado sin referencia: las marcas de derrotado (aspa) y huyó (flecha), los
colores de estado (verde, rojo, ámbar) y la caja del mensaje del panel c, que en el juego sería la del combate. «Perdidos» suma derrotados y huidos.
Según `CLAUDE.md` la pantalla debería añadirse a `ui_mocks2.py` y a `docs/inventario_ui.md`; no se hizo porque el encargo solo permite cuatro archivos.

## 7. Riesgos

1. **Constantes de compilación.** Encender `B_EXP_CAP_TYPE` afecta a toda partida; depende de que `GetCurrentLevelCap()` devuelva 100 fuera del modo. Hay que probar que una partida Normal no cambia.
2. **Bloqueos del Nuzlocke.** Sin Pokémon vivos que sepan Corte, Surf o Fuerza la historia se atasca; y un equipo de un solo Pokémon vivo en un combate doble obligatorio (Vito y Leti).
3. **Curación de cajas** (`HealPlayerBoxes`) y cualquier guion que cure (`special HealPlayerParty` en casas, tras la Liga): cada uno es una vía para revivir.
4. **Combates que el juego obliga a perder o que no deben contar** (tutorial de Blasco, primer combate): si gastan zona o matan, el modo nace roto.
5. **Randomlocke y guiones.** Combates escritos para una especie concreta (Kecleon invisible, Zigzagoon de Abedul, legendarios de la trama, megas) pueden romperse al cambiar la especie.
6. **Randomlocke y tamaño.** Elegir «fuerza parecida» pide recorrer especies en el momento; coste sin medir.
7. **Intercambios** traen Pokémon sobre el tope y fuera de la regla del primer encuentro: lo más simple es cerrarlos en los modos desafío.
8. **Relleno de `SaveBlock2`.** `NewGameInitData` no lo limpia y `ResetPokedex` (`src/pokedex.c`) no toca el relleno [leído]: el modo quedaría de una partida a la siguiente si no se escribe siempre.
   Lo mismo parece pasar hoy con los sacos y las fichas del entreno (`kuroniaBags`, `kuroniaTokens`: fuera de `kuronia_training.c` nadie los nombra) [sin comprobar en la ROM].
9. **Mapas nuevos de Kuronia.** La zona sale del `regionMapSectionId` de cada mapa: un mapa con la sección mal puesta contaría como otra zona.

## 8. Decisiones que necesita Noom

1. ¿El tope de nivel va siempre dentro de Nuzlocke y Randomlocke, o es una opción más? Recomendación: siempre, y además como modo suelto.
2. ¿Qué pasa con el caído: se libera solo, o va a una caja «Caídos» de la que no puede salir? Recomendación: caja, para poder verlos.
3. ¿Tope después de la Liga? Recomendación: ninguno (100).
4. Randomlocke: ¿legendarios y megas desde el principio? Recomendación: fuera del sorteo hasta la medalla 8.
5. Sin equipo vivo: ¿se acaba la partida (no se puede continuar) o se avisa y sigue como partida Normal? Recomendación: avisar y seguir como Normal, sin borrar nada.
6. Pokémon que llega por encima del tope (captura, regalo, intercambio): ¿se baja al tope o se impide? Recomendación: bajarlo al tope, e intercambios cerrados en modos desafío.
7. Si el jugador huye del primer encuentro: ¿la zona queda perdida o sigue pendiente? Recomendación: perdida («Huyó»), como dicen las reglas; antes de tener Poké Balls, pendiente.
8. ¿Dónde se abre la pantalla de zonas? Recomendación: en el menú de pausa, solo en estos modos.
9. ¿Aprueba la hoja `previews/menu/desafio_boceto.png` (los cuatro paneles) o quiere alternativas?
