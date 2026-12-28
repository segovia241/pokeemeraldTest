# Intercambio Prodigioso y Regalo Misterioso (agente PRODIGIOSO, fase de boceto)

Documento de diseño para Noom. **No hay código escrito en la ROM**: dice cómo son los originales, qué han hecho otros hacks, qué trae ya nuestro motor y qué se propone.
Hoja: `previews/menu/prodigioso_regalo_boceto.png` (guion `tools/title_mock/wonder_mock.py`). Fecha: 28 dic 2026.

Marcas: **[leído]** = comprobado leyendo el archivo y la función que se nombran. **[buscado]** = comprobado con una búsqueda en el repositorio. **[web]** = lo dice la fuente citada.
**[de memoria]** = lo recuerdo de los juegos, no lo hallé en una fuente. **[sin comprobar]** = deducido. Nada se compiló ni se probó.

## 1. Fuentes

| # | Página | Para qué |
|---|---|---|
| F1 | Bulbapedia, «Wonder Trade»: https://bulbapedia.bulbagarden.net/wiki/Wonder_Trade | El original: dónde está, qué no se puede enviar, premio |
| F2 | Polished Crystal, wiki y guía: https://github-wiki-see.page/m/Rangi42/polishedcrystal/wiki/Wonder-Trade y https://www.polisheddex.app/guides/wonder-trade | El prodigioso sin conexión mejor documentado |
| F3 | Zeturic, `bpre-wonder-trade`: https://github.com/Zeturic/bpre-wonder-trade/blob/master/README.md | Prodigioso para Rojo Fuego sacado de los equipos rivales |
| F4 | PokéCommunity, tutorial de Rojo Fuego: https://www.pokecommunity.com/threads/fire-red-wonder-trade-tut.400414/latest | La versión más simple (por guion) y sus fallos |
| F5 | PokéHarbor, ficha de Modern Emerald: https://www.pokeharbor.com/2023/05/pokemon-modern-emerald/ | Límites de un hack de Esmeralda (día, medalla, modos) |
| F6 | Fichas de R.O.W.E. (GBAtemp) y Super Emerald (PokéCommunity) | Solo confirman que lo tienen; no dan reglas |
| F7 | Tutorial de la expansión, `docs/tutorials/how_to_code_entry.md` y `how_to_random_mon_generator.md` (en el repositorio) | Códigos escritos y sorteo de especies que el motor ya trae |

No se halló ninguna rama pública de pokeemerald-expansion con un prodigioso listo para copiar; las búsquedas dieron solo forks genéricos.

## 2. Intercambio Prodigioso: el original

- En la sexta generación está en el primer menú del PSS, y el compañero queda apuntado como conocido [web F1].
- **No se puede enviar** [web F1]: huevos; Pokémon que lleven megapiedra u orbe de color; Pikachu Coqueta; Pokémon con las cintas Clásica, Premier o Cumpleaños; y los que el juego juzga ilegítimos. Los dos primeros casos y el último acaban en «no se encontró compañero»; los «especiales», en un aviso de que no se pueden intercambiar.
- **Premio**: Pokémillas, más cuanto más lejos vive el compañero [web F1].
- Los servidores de 3DS cerraron el 8 de abril de 2024 [web F1]: el original ya no funciona, así que cualquier versión nuestra es por fuerza una simulación.
- **Lo que F1 no dice y pongo de memoria** [de memoria]: se elige un Pokémon del equipo o de las cajas, se confirma, sale «buscando compañero», aparecen el nombre y el país o región del otro entrenador, y la animación de intercambio enseña lo que llega; no se elige ni se ve antes qué se recibe. La animación del prodigioso en ROZA **no la tengo documentada**: se asume la del intercambio normal.

## 3. Cómo lo han hecho otros sin conexión

| Hack | Qué se recibe | Límites y acceso |
|---|---|---|
| Polished Crystal [web F2] | Especie al azar **del mismo nivel que el enviado**, solo especies válidas a ese nivel (tabla de nivel mínimo y máximo por especie). Shiny 1/1024 (cuatro veces lo normal). Las tres habilidades, oculta incluida, a 1/3. Sexo a 1/2. Objeto según el nivel (del 1 al 10, 70 % sin objeto; bayas más raras y un 1 % de Caramelo Raro, Restos, Huevo Suerte… al subir). Entrenador original sacado de listas internas. Huevo por huevo | Una máquina en un edificio de Trigal. No salen legendarios, Pokémon fijos ni Unown. Las fuentes no dicen límite diario |
| `bpre-wonder-trade` [web F3] | Un Pokémon del equipo de un entrenador del juego, con su nombre, su ID y sus movimientos | Lista negra de entrenadores; avisa de que así salen especies de la Pokédex nacional antes de tiempo y muchos reclutas |
| Tutorial de Rojo Fuego [web F4] | Especie al azar con un filtro de prohibidas (huecos, legendarios) y **nivel fijo 50**; el propio autor señala el fallo de los niveles imposibles | Un NPC. Sin límite |
| Modern Emerald [web F5] | La ficha no lo dice | **Sótano de cada Centro Pokémon. Desde la quinta medalla. Tres al día**, con una opción para quitar el límite. En partidas aleatorias, desde el principio; en partidas desafío, solo tras pasarse el juego |
| R.O.W.E., Super Emerald [web F6] | No lo dicen | Super Emerald lo pone en personajes repartidos por el mapa |

Lo que se repite y funciona: **mismo nivel que el enviado** (cierra el abuso de niveles), **fuera legendarios**, **tope diario**, y un punto fijo en el Centro. Lo que falla: nivel fijo y especie sin filtrar.

## 4. Qué trae ya nuestro código

| Pieza | Dónde | Sirve para |
|---|---|---|
| Intercambio con personaje | `src/trade.c`: `sIngameTrades` (`src/data/trade.h`), `CreateInGameTradePokemonInternal`, `DoInGameTradeScene` → `CB2_InitInGameTrade` [leído] | El prodigioso **es** un intercambio con personaje cuyo Pokémon se fabrica al momento. La escena, el paso a la Pokédex y la evolución por intercambio de lo recibido (`STATE_TRY_EVOLUTION` con `EVO_MODE_TRADE`) ya están [leído] |
| El enviado puede salir del PC | `GetSelectedBoxMonFromPcOrParty`, `PC_MON_CHOSEN`, `src/chooseboxmon.c` [buscado] | «[SELECT] Cajas» del panel P1 |
| Sorteo de especie | `src/random_mon_generation.c`: `GetRandomSpecies(optionId, args)` con opciones en `src/data/random_mon_generator.h` (lista de prohibidas, `banLegendary`, `banMythical`, `banSubLegendary`, `banUltraBeast`, `banParadox`, formas, y una `filterFunc` propia; hay un filtro de suma de stats base, `IsInBstRangeFilterFunc`) [leído por búsqueda, F7] | Una opción nueva `SPECIES_GENERATOR_WONDER_TRADE` con su filtro |
| Sorteo de objeto y de Ball | `GetRandomItem`, `BALL_RANDOM` [F7] | Objeto equipado y Ball de lo recibido |
| Fabricar el Pokémon | `CreateMon`, `GiveMonInitialMoveset`, `GetSpeciesEggMoves`, `GetSpeciesBaseStatTotal`, `GetSpeciesPreEvolution` (`include/pokemon.h`) [buscado] | Nivel, movimientos, movimiento huevo, etapa |
| Reloj real | `OW_USE_FAKE_RTC FALSE` [leído]; `ClearDailyFlags` desde `UpdatePerDay` (`src/clock.c`); banderas diarias libres `FLAG_UNUSED_0x923` a `0x929` [buscado] | Tope diario sin guardar nada nuevo |
| Experiencia de Pokémon ajeno | `IsTradedMon` en `Cmd_getexp` [buscado] | Lo recibido gana más experiencia, como todo intercambiado. `B_OBEDIENCE_MECHANICS` está en `GEN_LATEST`: la obediencia va por nivel de encuentro para todos [sin probar] |
| Animación | La rehace el agente INTERCAMBIO sobre la sala de evolución | **Se reutiliza tal cual**; ver «Lo que hay que pedir» |

**Lo que hay que pedir a INTERCAMBIO** (`src/trade.c` es suyo): tres funciones leen el nombre del compañero y el mote de `sIngameTrades[gSpecialVar_0x8005]`: `BufferTradeSceneStrings`, `BufferInGameTradeMonName` y `GetInGameTradeSpeciesInfo` [leído]. El prodigioso necesita que, con un índice reservado (propongo `0xFF`), esos datos salgan del Pokémon que ya está en `gParties[B_TRAINER_OPPONENT_A][0]` (su `MON_DATA_OT_NAME` y su mote). Son unas seis líneas. Con eso, un archivo nuevo `src/kuronia_wonder.c` fabrica el Pokémon, lo deja en ese sitio y llama a `DoInGameTradeScene`.

No hay nada llamado «wonder trade» en el repositorio [buscado].

## 5. Propuesta de Intercambio Prodigioso

**Acceso (recomendado): un mostrador en el Centro Pokémon.** Nuestro Centro (`LAYOUT_KURONIA_POKEMON_CENTER_1F`) no tiene PC ni segundo piso; el de Pueblo Escaso solo tiene enfermera, vendedor y tres visitantes [leído su `map.json`]. Un personaje o una máquina junto al mostrador, igual en todos los Centros. Alternativas: carta nueva en el carrusel de pausa (pide un icono de 32×32 nuevo y hay que cerrarlo en gimnasios y Liga, como las cajas), o una opción dentro de las cajas del PC (son de otro agente y siguen sin diseño).

| Regla | Valor propuesto | Alternativa |
|---|---|---|
| Se abre | Con la primera medalla y al menos dos Pokémon | Quinta medalla, como Modern Emerald |
| Tope | **3 al día** (reloj real; tres banderas diarias) | Sin tope; o 1 al día |
| Coste | Gratis | 1 ficha de esfuerzo por intercambio |
| No se envía | Huevos; el último Pokémon que puede combatir; quien lleve carta o megapiedra; especies con `cannotBeTraded`; legendarios y singulares; en Nuzlocke, nadie de la caja Caídos | Dejar enviar legendarios (recibirían uno corriente) |
| Objeto del enviado | Se va con él, y se avisa al confirmar (panel P2) | Devolverlo a la mochila |
| Nivel de lo recibido | **El del enviado**, y nunca más que `VAR_KURONIA_LEVEL_CAP` si no es 0 | — |
| Especie | Sorteo uniforme entre las que cumplen todo esto: no legendaria, singular, ultraente ni paradoja; no mega, Gigamax ni forma de combate; válida a ese nivel (una evolución por nivel no sale por debajo del nivel en que evoluciona; por piedra, intercambio o amistad, segunda etapa desde el 20 y tercera desde el 32; una especie sin evolucionar deja de salir 10 niveles después de cuando evolucionaría); suma de stats base ≤ **330 + 35 × medallas** (365 con una, 610 con ocho); distinta línea que el enviado | Sorteo libre sin tope de fuerza; o por tramos de rareza |
| Variocolor | **1 de 512** (lo normal aquí es 8 de 65536, 1 de 8192 [leído `SHINY_ODDS`]) | 1 de 1024 (Polished Crystal); 1 de 256 |
| Habilidad oculta | 20 % | 1/3 (Polished Crystal) |
| Genes | Al azar; 1 de cada 10 trae tres al máximo («criado») | Todo al azar |
| Movimiento huevo | 25 % trae uno, en lugar de su cuarto movimiento, si su línea tiene alguno | Ninguno |
| Objeto | 30 %: bayas según el nivel; dentro de eso, 2 de cada 100 algo raro (Caramelo Raro, Más PP, Cápsula Habilidad, Huevo Suerte) | Ninguno |
| Mote | 15 % llega con mote, de una lista | Nunca |
| Entrenador | Nombre de una lista de 40 (7 letras como mucho), sexo e ID al azar | — |
| Lugar | Ciudad y región de una lista de 24 (ver decisión 4). Solo se enseña en las pantallas P4 y P6: el Pokémon guarda «intercambio» como lugar de encuentro (`METLOC_IN_GAME_TRADE`), no la ciudad | Guardar la ciudad costaría un byte por Pokémon, que no hay |
| Premio | Cada cinco intercambios, un Saco de fichas S (en lugar de las Pokémillas) | Nada |

**Qué se guarda:** tres banderas diarias (`FLAG_UNUSED_0x923` a `0x925`) y una variable con el total de intercambios (`VAR_UNUSED_0x40FF`). Nada en `global.h`.

**Con los modos desafío** (`docs/desafios.md`, riesgo 7 y decisión 9, que ya recomendaban cerrar los intercambios):
- **Nuzlocke y Randomlocke: cerrado**, con un mensaje en la banda (el estado raro de P7). Un Pokémon al azar por cada captura rompe «solo el primero de cada zona», y lo recibido no admite mote (no es tuyo), que choca con el mote obligatorio. Modern Emerald hace lo mismo hasta pasarse el juego [web F5].
- Alternativa para más adelante: una regla más en la pantalla a2 de `desafio_boceto.png`, «Intercambio Prodigioso: No / Uno por otro», en la que lo recibido **hereda** el encuentro de la zona del enviado (no suma capturas), con cláusula de duplicados (se repite el sorteo si ya tienes la línea). Hay una variante conocida, el «Wonderlocke», en la que todo lo capturado se envía por prodigioso [de memoria]: sería un cuarto modo, no algo de esta pasada.
- **Tope de nivel:** lo recibido nunca lo supera (se recorta al fabricarlo). En modo Normal no hace falta nada más.

**Coste de hacerlo:** un archivo nuevo (`src/kuronia_wonder.c`: reglas, sorteo, listas de nombres y lugares, y la pantalla de los paneles P1 a P4 y P6), las seis líneas de `trade.c`, una opción en `random_mon_generator.h`, un personaje en cada Centro y unas cuarenta cadenas en español e inglés. La animación no cuesta: es la de INTERCAMBIO.

## 6. Regalo Misterioso: qué hay en el código

- **Está entero y apagado.** Los trece archivos de Esmeralda compilan (`src/mystery_gift*.c`, `mystery_event*.c`, `wonder_news.c`, `ereader*.c`) y sus datos ocupan sitio en la partida: `FREE_MYSTERY_GIFT FALSE` (876 bytes) y `FREE_MYSTERY_EVENT_BUFFERS FALSE` (1104 bytes), `include/config/save.h` [leído].
- **No se puede entrar.** Nuestro menú principal ofrece Continuar, Partida nueva y Opciones (`sHasSave ? 3 : 2` entradas en `CB2_KuroniaMainMenu`) y pasa la elección al menú original en `gKuroniaMenuChoice`, que solo conoce esas tres (`include/kuronia_main_menu.h`) [leído]. El menú original sí tiene `ACTION_MYSTERY_GIFT`, pero solo lo enseña si `IsMysteryGiftEnabled()`, es decir, con `FLAG_SYS_MYSTERY_GIFT_ENABLE` [leído].
- **Esa bandera no se puede activar en Hoenn.** Solo la pone el cuestionario (`data/scripts/questionnaire.inc`), y `EventScript_Questionnaire` ya solo cuelga de la tienda de Ciudad Verde de Rojo Fuego [buscado]; nuestros Centros con tienda no lo tienen.
- **Aunque se entrara, no hay de dónde recibir:** pide cable, adaptador inalámbrico o e-Reader, y el repartidor que entrega la tarjeta vive en el segundo piso de los Centros (`CableClub_EventScript_MysteryGiftMan`), que los nuestros no tienen [leído].
- **Lo que sí sirve, y ya está:**
  - **Códigos escritos.** La expansión trae `special EnterCode` y `special GetCodeFeedback` (`src/field_specials.c`): el primero abre el teclado con la plantilla `NAMING_SCREEN_CODE` y deja lo escrito en `gStringVar2`; el segundo lo compara (hoy solo con «SampleCode») [leído, F7]. Ningún guion los usa [buscado]. **Nuestro teclado ya atiende esa plantilla**: `src/kuronia_naming.c` la tiene con 11 letras (`CODE_NAME_LENGTH`), el texto «Escribe el código:» en `translations/es.txt` y el repartidor en el estandarte [leído].
  - **El repartidor** tiene figura de Blanco y Negro (`MYSTERY_GIFT_MAN` → «Repartidor» en `tools/kuronia/bw_people/bw_people.py`) [leído].
  - **Entregar:** `GiveScriptedMonToPlayer` (equipo o, si está lleno, PC), `ScriptGiveMon`, `AddBagItem`, `KuroniaTraining_GiveBag(kind)` (devuelve FALSE con 99 de ese saco) [leído].
  - **Fecha:** el reloj real (`RtcCalcLocalTime`, `gLocalTime`, `GetFullYear`, `GetDay` en `src/rtc.c`) [buscado].

## 7. Propuesta de Regalo Misterioso

**Una lista de regalos dentro de la ROM y un repartidor en cada Centro.** No se usa nada del sistema de Esmeralda (ni tarjetas ni noticias); solo se conserva el nombre.

- **Tabla** `sKuroniaGifts[]` en un archivo nuevo `src/kuronia_gift.c`: título, remitente, una línea de mensaje, qué da y de dónde sale.
- **Tres orígenes**, los tres que pedía el encargo:
  1. **Historia:** el regalo «llega» cuando está puesta una bandera que ya existe (medallas, `FLAG_SYS_GAME_CLEAR`, Pokédex).
  2. **Fecha:** llega si el reloj está entre dos días del año (Navidad, Año Nuevo, el aniversario que elija Noom).
  3. **Código:** llega al escribirlo en el teclado (hasta 11 letras; se compara sin distinguir mayúsculas).
- **Entrada (recomendada): el repartidor**, junto al mostrador (panel R1). Su menú: «Recoger regalos», «Escribir código», «Salir». Si hay regalos esperando, lo dice al saludar. Alternativa: cuarta entrada en el menú principal (panel R1b), como el original; cuesta más (el menú principal es un dibujo por estado: habría que rehacer su arte para cuatro entradas) y de todos modos el regalo se recogería luego dentro del juego.
- **Qué se regala:** objetos (`AddBagItem`), Pokémon (con su entrenador «Kuronia», marcados como encuentro fatídico con `MON_DATA_MODERN_FATEFUL_ENCOUNTER`, nivel recortado al tope), y **sacos de entreno y fichas** (`KuroniaTraining_GiveBag`). Un regalo puede llevar hasta tres cosas (panel R4).
- **Cómo no se repite:** un bit por regalo. Propongo 32 banderas seguidas y libres, `FLAG_UNUSED_0x030` a `0x04F` [buscado: nadie las nombra; las `0x020` a `0x025` sí están cogidas por DexNav, Repartir Exp., Dinamax y Teracristal]. Recogido = bandera puesta, para siempre: un código ya usado contesta «Ese código ya lo usaste» (panel R7) y un regalo de fecha se da una sola vez por partida. Los recogidos se quedan en la lista, apagados (panel R6).
- **Si no cabe:** mochila llena o 99 sacos de ese tipo → el regalo se queda esperando y se dice por qué. Equipo lleno → va al PC, y se pregunta el mote (panel R5).
- **Modos desafío:** un Pokémon de regalo sigue la regla «Pokémon de regalo: Permitidos / Cuentan como encuentro» que ya está en el panel a2 de los desafíos. Objetos y sacos, sin restricción.
- **Trampas con el reloj:** quien cambie la fecha de la consola recibe los regalos de fecha antes. Es un juego sin conexión: se acepta.

**Lista inicial (ejemplo para que Noom la edite):**

| # | Origen | Condición | Regalo |
|---|---|---|---|
| 1 | Historia | Recibir la Pokédex | 5 Poké Balls y un Saco PS S |
| 2 | Historia | Medalla 1 | 3 Sacos Ataque M, un Saco Relax y un Saco de fichas M (el de la hoja) |
| 3 | Historia | Medalla 3 | Un Eevee de nivel 15 con un movimiento huevo |
| 4 | Historia | Medalla 5 | Un Saco Reinicio y un Saco de fichas L |
| 5 | Historia | Medalla 8 | Un Pokémon con habilidad oculta |
| 6 | Historia | Pasarse la Liga | Un Beldum variocolor (guiño al regalo de lanzamiento de ROZA [de memoria]) |
| 7 | Fecha | 24 a 26 de diciembre | Un Delibird y 3 Caramelos Raros |
| 8 | Fecha | 1 de enero | Un Saco de fichas L |
| 9 | Fecha | Aniversario de Kuronia (día por decidir) | El Beldum de la hoja, o lo que Noom elija |
| 10 | Código | `KURONIA` | Un Caramelo Raro |
| 11 a 32 | — | Libres | — |

**Coste de hacerlo:** `src/kuronia_gift.c` (tabla, comprobaciones y la pantalla de los paneles R2, R4, R5 y R6), cambiar `GetCodeFeedback` para que consulte la tabla, un guion común para el repartidor y ponerlo en cada Centro, y unas treinta cadenas por idioma más las de cada regalo.
**Opcional y de otro dueño:** poner `FREE_MYSTERY_GIFT` y `FREE_MYSTERY_EVENT_BUFFERS` en `TRUE` libera 1980 bytes de la partida, pero cambia `global.h` (del agente DESAFIO) e invalida las partidas guardadas: decidirlo con él.

## 8. La hoja (`previews/menu/prodigioso_regalo_boceto.png`, a 2×)

| Panel | Qué enseña |
|---|---|
| P1 | Qué envías: el equipo en placas de dos en dos, con icono, nombre y nivel; quien no puede ir sale apagado y dice por qué. Abajo, la regla en dos líneas. Barra: «Hoy quedan 2», SELECT para las cajas |
| P2 | Confirmar: el lado de la Pokédex con el sprite, qué pasa con el objeto, y «Enviar / No enviar» con el botón de Blanco y Negro 2 |
| P3 | Buscando compañero: tu Pokémon, una línea de puntos con una bola de luz, y «???» |
| P4 | Compañero encontrado: nombre, ciudad y región. No dice aún qué llega |
| P5 | Dónde va la escena de INTERCAMBIO: una captura de la sala de evolución con el texto cambiado |
| P6 | Lo recibido: sprite, número, nombre, tipos, y seis filas (nivel, entrenador, origen, objeto, habilidad, naturaleza) más el aviso de movimiento huevo. A abre el resumen |
| P7 | Sin intercambios hoy: la pantalla apagada y el mensaje en la banda. El aviso de modo desafío usaría la misma banda |
| R1 | Entrada recomendada: el repartidor en nuestro Centro, con la banda y el menú de tres botones |
| R1b | La otra entrada: cuarta opción en el menú principal |
| R2 | Regalos que esperan: icono, título y origen (Historia, Fecha, Código); abajo, qué trae el elegido |
| R3 | Escribir un código en nuestro teclado, con el repartidor en el estandarte y once huecos |
| R4 | Tarjeta de un regalo de sacos y fichas: título, tres cosas con su cantidad, remitente, mensaje y dónde se guardó |
| R5 | Tarjeta de un Pokémon: sprite y datos, aviso de equipo lleno y la pregunta del mote |
| R6 | Ya no quedan regalos: los recogidos apagados y cómo llegan más |
| R7 | Código ya usado o desconocido: mensaje del repartidor en la banda |

**Medidas.** P1: seis placas de 100×23 con marco de 32×23; el nombre tiene 74 px (doce letras estrechas caben justas [sin comprobar con el nombre más largo]). P6 y R5: siete filas de 14 px a la derecha del arco; el valor más largo probado es «Ciudad Azulona». R4: tres sacos a tamaño real (17×50) en columnas de 74 px; con cuatro cosas no cabría. R2: cuatro regalos visibles como mucho (27 px por fila) antes de tener que desplazar.
**Capturas reales pintadas encima:** R1 y R7 (`previews/mapa/centro_con_tienda_real.png`, con el repartidor añadido y la banda y los botones dibujados), R1b (`previews/menu_principal/menu_bw2_preview.png`, que es un boceto antiguo en inglés: el botón nuevo es el de Opciones copiado), R3 (`previews/menu/nombre_real_letras.png`, con la cabecera reescrita) y P5 (`previews/menu/evolucion_real.png`).
**Dibujado sin referencia:** todo P3 y P4 (no tengo capturas del prodigioso de ROZA), la disposición de P1, P2 y P6, y las tarjetas R2 a R6, que no se parecen a las tarjetas de Esmeralda a propósito. La posición del repartidor en el Centro es de ejemplo.
**Lo que falta en la letra del juego:** las comillas « ». La hoja no las usa.
**No se hizo:** añadir las pantallas a `ui_mocks2.py` ni a `docs/inventario_ui.md` (no son míos). Fila que habría que poner en el inventario: `prodigioso_regalo` · elegir, confirmar, buscar, ficha de lo recibido; repartidor, lista, código, tarjeta · `src/kuronia_wonder.c`, `src/kuronia_gift.c` (nuevos), `trade.c`, `field_specials.c`.

## 9. Riesgos

1. **Emuladores sin reloj.** Si el reloj no avanza, el día no cambia y las banderas diarias no se limpian: tres intercambios y nunca más, y los regalos de fecha no llegan. Salida: que el tope cuente también pasos o combates [sin decidir].
2. **Granja de variocolores y objetos.** Tres al día a 1 de 512 es poco; sin tope diario sería una granja (se captura cualquier cosa y se envía).
3. **Especies que el juego no tiene preparadas.** El sorteo sobre todas las especies activas puede dar alguna sin datos en español o sin icono correcto [sin comprobar]; la lista de prohibidas del generador sirve para quitarlas.
4. **Validez por nivel.** La regla de etapas pide recorrer las tablas de evolución en el momento; coste sin medir (el Randomlocke tiene el mismo problema).
5. **Evolución por intercambio de lo recibido.** Un Kadabra que llega evoluciona al llegar, como en un intercambio real: es correcto, pero salta la regla de etapas. Se puede dejar o dar Piedra Eterna.
6. **Dos dueños.** `trade.c` es de INTERCAMBIO y el modo de juego es de DESAFIO: el prodigioso no puede cerrarse en Nuzlocke hasta que exista la función que diga el modo.
7. **Banderas libres.** Las 32 propuestas están libres en la copia principal de hoy; otro agente de esta oleada puede coger alguna. El integrador debe mirarlo al unir.

## 10. Decisiones que necesita Noom

1. **¿Dónde se abre el prodigioso?** Recomendación: un mostrador en cada Centro Pokémon (sin icono nuevo, sin reglas de dónde se puede). Alternativa: carta en el menú de pausa.
2. **¿Cuántos al día y desde cuándo?** Recomendación: 3 al día, gratis, desde la primera medalla.
3. **¿Qué puede salir?** Recomendación: mismo nivel que el enviado, sin legendarios, válido a ese nivel y con tope de fuerza por medallas (330 + 35 por medalla). Alternativa: sorteo libre.
4. **¿De dónde «vienen» los compañeros?** Recomendación: ciudades de las regiones Pokémon (Kanto, Johto, Sinnoh, Teselia, Kalos…), que encajan en la ficción. Alternativa: países reales, como el original.
5. **Extras de lo recibido** (variocolor 1 de 512, 20 % habilidad oculta, 25 % movimiento huevo, 30 % objeto, premio de fichas cada cinco): ¿así, más generoso o más seco? Recomendación: así.
6. **En Nuzlocke y Randomlocke, ¿cerrado?** Recomendación: cerrado en esta versión; la regla «uno por otro» queda para después.
7. **¿Dónde se entra al regalo?** Recomendación: el repartidor del Centro, con «Recoger regalos» y «Escribir código». Alternativa: cuarta entrada en el menú principal (hay que rehacer su arte).
8. **La lista de regalos** (tabla de la sección 7): ¿vale como punto de partida, y qué día es el aniversario de Kuronia? Recomendación: aprobar los tres orígenes y dejar que Noom rellene la tabla.
