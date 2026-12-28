# Cómo se trabaja en este repositorio

Notas para cualquier asistente (o persona) que continúe el trabajo. Describen **cómo** se ha venido trabajando con
Noom, no solo qué hay hecho: síguelas tal cual para que el cambio de modelo no se note.

**Hay dos agentes trabajando a la vez.** Antes de tocar nada, leer `COORDINACION.md`: zonas, ramas y archivos compartidos.

## Qué es esto

`segovia241/pokeemeraldTest`, rama **`expansion-test`** (y `agente-2`, ver `COORDINACION.md`): pret/pokeemerald fusionado con pokeemerald-expansion, al que
se le va rehaciendo cada interfaz con el aspecto de los proyectos propios de Noom:

- **Tessera / «Kuronia»** (`segovia241/tessera`, módulo `addons/tessera_pokebw2`): es la referencia visual y de
  comportamiento. Antes de rediseñar una pantalla, **lee cómo es la de Tessera** (escenas `.tscn`, guiones `.gd`,
  arte en `art/bw2/ui/...`) y úsala de base, arte incluido.
- **NoomEngine** (`segovia241/NoomEngine`): referencia secundaria.

Remotos: `origin` = segovia241/pokeemeraldTest, `RHH` = expansion, `upstream` = pret.

## Reglas de Noom (no negociables)

0. **Llámalo siempre Noom** en este proyecto: respuestas, documentos, comentarios y commits. Nunca por su nombre real.
1. **Responde en español.** Mensajes de commit y comentarios de código, en inglés (así está todo el repositorio).
2. **«Primero haz las imágenes preview antes de pasarlas a ingame».** Toda interfaz empieza como boceto en
   `previews/menu/` generado por un guion de `tools/title_mock/`. Solo cuando lo aprueba se toca la ROM.
3. **«Regla, no detenerse hasta que quede idéntico, commitea cada avance que valga la pena».** Al pasar un boceto a
   la ROM, el resultado debe verse como el boceto. Commit local tras cada avance útil.
4. **Push solo cuando lo pide.** Lo dice con frases como «commitea y pushea». Sin esa orden, todo queda local y se
   le dice el hash.
5. Al implementar quiere **capturas reales del juego**, no solo el boceto, y la ROM enviada como archivo.
6. Cuando un boceto no le gusta lo dice corto («se ve feo», «más», «no»). Entonces: **más alternativas en una sola
   hoja**, numeradas, y preguntar cuál. Suele elegir por número («la segunda», «la fila 1»).
7. Le importa que las cosas **quepan de verdad**: mide (iconos de 32×32 con dibujo de hasta 32×27, sprite frontal
   64×64, línea de texto 11 px, pantalla 240×160) antes de proponer, y di lo que no cabe en vez de disimularlo.
8. Sé franco con lo que no se probó y con lo que se dibujó «de memoria» sin referencia.

9. **«Ya no vayas a usar tiles de Emerald y Rojo Fuego, solo los que apruebe yo y los que saques de GS y Ikarus».** Vale
   para todo mapa nuevo, bocetos incluidos. Lo permitido, y dónde se apunta cada pieza que aprueba: «Tiles permitidos» en
   `PASOS_MAPA_NUEVO.md`. Una pieza de otra fuente se enseña primero y no se usa hasta que la apruebe.

10. **«Deja como regla tener persistencia de estilo».** Lo que hace lo mismo se ve y se llama igual en todas las pantallas.
   Antes de dibujar un elemento, buscar si ya existe en otra interfaz nuestra y reusar la misma función, no copiarla.
   - **Botones:** solo con `KuroniaKey()` (`src/kuronia_gfx.c`): la tecla entre corchetes en gris y la acción en blanco con la letra
     normal. B siempre es «Atrás», SELECT se escribe entero, y solo se anuncian B y los atajos que no se adivinan.
   - **Barra de abajo:** la misma en todas (`KuroniaBar()` y las constantes `KBAR_` de `include/kuronia_gfx.h`): línea azul en y = 144, fondo casi
     negro hasta 159, sin adornos. Las acciones van a la **derecha**, con B la última; a la izquierda, solo lo que la pantalla informa.
   - **Tipos:** las etiquetas de `type_chips.png`. **Estado, vida y nivel:** los de la placa del equipo.
   - **Menús de acciones, Sí/No y confirmaciones:** el botón hexagonal de Blanco y Negro 2 («el de blanco y negro 2, verifica el resto de pantallas»).
     Sale solo en todo menú que empiece con `InitMenu*` o `CreateYesNoMenu` sobre una paleta de texto (`KuroniaButtons_*`, enganchado en `menu.c`); los de
     acciones van con `KuroniaButtonMenu()` abajo a la derecha y `KuroniaDim()` detrás. Nunca un recuadro con flecha. En combate, `BattleCreateYesNoCursorAt`.
   - Al terminar una interfaz: captura junto a las demás para comparar, como en `previews/menu/botones_en_rom.png`.

11. **«Debemos tener un estándar de naturaleza».** Césped, tierra, roca, agua, hierba alta, árboles, repisas y detalles son los mismos en todo mapa de Hoenn: `ESTANDAR_NATURALEZA.md`, pintado
    con `tools/kuronia/valle/nature_standard.py`. No inventar piezas ni tonos por mapa; un cambio al estándar se aprueba y se aplica a todos.

## Flujo de una interfaz, paso a paso

1. Leer la pantalla equivalente de Tessera (sus escenas, guiones y arte; **no hace falta ejecutarla**) y la del juego
   (`src/<pantalla>.c`): qué datos muestra, qué botones usa y qué estados tiene. El boceto no puede perder ninguno.
2. Boceto: `tools/title_mock/<algo>_mock.py` → `previews/menu/<algo>_boceto.png` (hoja a 2× con uno o varios
   estados). Para uno nuevo, partir de `ui_kit.py` (barra, teclas, botones, paneles, pestañas, iconos, mapa de Hoenn; avisa si un
   texto no cabe) y añadir la pantalla a `ui_mocks2.py` y a `docs/inventario_ui.md`. Los anteriores reutilizan ayudas de `box_mock.py`/`summary_mock.py` (`m.text`, `icon`, `dg.front`,
   `finish`). Con `ui_kit.py` la letra es la del juego, con Ñ y tildes; avisa de los
   signos que falten.
3. Enviar la hoja, explicar en pocas líneas qué cambia y qué cuesta, y **terminar con la pregunta de aprobación**.
4. Aprobado: guion de arte `tools/kuronia/<pantalla>_screen.py` que escribe en `graphics/kuronia/<pantalla>/`
   (PNG indexados, `.pal` JASC, mapas `.bin`) y, si hace falta, cabeceras en `src/data/`. El arte generado **se
   commitea**; los `.4bpp/.gbapal` los construye `make`.
5. Código: lo habitual es una pantalla nueva `src/kuronia_<pantalla>.c` + `include/kuronia_<pantalla>.h`, y que
   la función de entrada original la llame y retorne (ver `option_menu.c`, `pokemon_summary_screen.c`,
   `naming_screen.c`). Cuando la lógica original es enorme (cajas del PC, menú de equipo) se **reviste** el archivo
   original conservando su lógica.
6. Compilar, probar en el emulador, capturar, guardar las capturas en `previews/menu/<algo>_real*.png`.
7. Commit local. Enviar ROM + capturas. Decir qué se probó y qué no.

### Medidas y colores comunes

| Pieza | Valor |
|---|---|
| Pantalla útil | 240×144; de y = 144 a 159 va la barra |
| Barra | fondo `RGB(1,1,2)`, línea `RGB(7,18,28)`; teclas en y = 147, acaban en x = 234 |
| Tecla | corchetes y nombre en gris `RGB(17,19,22)`, acción en blanco |
| Botones de un menú | 20 px de alto hasta cinco opciones; con más, se reparten 112 px |

Los colores son de GBA, de 0 a 31 por canal. La fuente de verdad es `include/kuronia_gfx.h`.

### Antes de dar una interfaz por buena

- [ ] Barra de abajo común, con `[B] Atrás` la última a la derecha.
- [ ] Solo se anuncian B y los atajos que no se adivinan.
- [ ] Menús y Sí/No con el botón hexagonal, nunca un recuadro con flecha.
- [ ] Tipos, vida, estado y nivel con las piezas ya hechas.
- [ ] El texto más largo en español cabe (reglas en `docs/traduccion.md`).
- [ ] Están los estados raros: vacío, lleno, sin dinero, sin datos.
- [ ] Comparada con las demás pantallas en una misma hoja.

## Compilar

```
make -j3            # 1–3 min incremental; -Wall -Werror
```
ROM: `pokeemerald.gba`. Copia para enviar: `/tmp/out/pokeemerald-kuronia-test.gba`.
Commits: `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "..."` (mensaje en inglés, en
imperativo o descriptivo corto, p. ej. `Text entry: Tessera Kuronia's, for every text the game asks`).

## Mapas

Cada vez que pida un mapa nuevo, seguir `PASOS_MAPA_NUEVO.md` paso a paso (y actualizar su registro). Antes de tocar un mapa, leer entera `GUIA_MAPEO.md` (el manual; casos y fuentes en `GUIA_MAPEO_HISTORIAL.md`), pasar `revisar()` al boceto y `tools/kuronia/tilesets/README.md` (piezas).

## Mover y probar eventos (usar esto primero)

Noom: «no podemos seguir demorando tanto». Posiciones en `tools/kuronia/eventos/*.json` (referencia, el juego no las lee); ciclo
`eventos.py aplicar` → `make -j3` → `probar.py <escena>`, unos 30 s. Leer su `LEEME.md`. **No** probar escenas a mano en tiempo real: añadir una
prueba a `probar.py`. El emulador con ventana de abajo queda solo para lo que haya que mirar.
Para las interfaces, `ui_fotos.py [nombre]`: las abre en la ROM sin ventana y deja `previews/menu/<nombre>_real.png` en segundos.

## Probar en el emulador

Herramientas en `tools/kuronia/emu/` (mGBA bajo Xvfb, teclas con xdotool, capturas con ImageMagick):

```
mkdir -p /tmp/et/m4 && cd /tmp/et
cp <repo>/pokeemerald.gba exp.gba
cp <repo>/tools/kuronia/emu/littleroot.sav exp.sav      # siempre partir de la partida limpia
xvfb-run -a -s "-screen 0 720x480x24" python3 <repo>/tools/kuronia/emu/run.py '<teclas>' 10
python3 <repo>/tools/kuronia/emu/big.py 0 1 2 /tmp/hoja.png   # une las capturas m4/uNN.png
```

`tp.py ENTRADA.sav SALIDA.sav grupo mapa x y`: hace que "Continuar" empiece en ese punto del mapa (usa el
"continue warp" del propio juego), para no repetir el recorrido en cada prueba. Villa Raíz = `0 9`, coordenadas de mapa
(= boceto + (8,4)). Los guardados con el camión visible lo siguen teniendo hasta entrar y salir de una casa.

Teclas, separadas por comas: `U D L R` cruceta, `A`, `B`, `S` Start, `K` Return, `E` Select, `wN` esperar N s,
`!` captura (`m4/u00.png`, `u01`…). El segundo argumento son los segundos de espera al arrancar.

Recetas (los tiempos fallan a veces: si una secuencia se desvía, alargar las esperas):

- Arranque hasta el mapa: `K,w5,K,w4,A,w16,S,w3,B,w2`
- Ir al científico de pruebas de Villa Raíz y hablarle: `R,R,R,U,U,U,w3,D,D,D,w3,D,D,R,R,R,w1,A,w4,A,w3`
  (entra y sale de la casa para que el mapa recargue sus objetos).
- El científico pregunta, en orden: ¿equipo? → ¿cajas del PC? → ¿mote al primer Pokémon? → ¿cambiar tu nombre? →
  ¿elegir otra vez chico o chica?
  «No» es `D,A,w5`; «Sí» es `A`. El primer «No» necesita `D,A` tras el texto; los siguientes igual.
- Menú de pausa: carrusel; Opciones está una a la izquierda de Pokémon, la mochila una a la derecha.
- Partida nueva: `K,w5,K,w3,D,A` → charla del profesor, con género y nombre. Con `KURONIA_BATTLE_TEST`
  (`include/config/general.h`, desactivado) se salta la charla y empieza el combate de prueba contra Blissey.

`littleroot.sav` es una partida en Villa Raíz con equipo de seis; está en `.gitignore` por extensión y se añadió
con `git add -f`.

## Técnicas que ya están en uso (no reinventar)

- **Charla del profesor**: `KURONIA_BATTLE_TEST` se la salta; está comentado en `include/config/general.h`. Para el
  combate de prueba, activarlo, compilar y volver a comentarlo antes de commitear.
- **Figuras grandes con muchos colores**: en piezas de 64×64, cada una con su paleta (`gender_screen.py`).

- **Ventana a pantalla completa** de 30×20 en BG0 dibujada entera por código (opciones, resumen, nombre): se
  blitea arte con `BlitBitmapRectToWindow` y texto con `AddTextPrinterParameterized3`, y `CopyWindowToVram`.
- **Traducciones**: `translations/es.txt` (`[etiqueta]` y debajo el texto). Las cadenas deben ser **globales**
  (`const u8 gK...[] = _("...")`) para tener etiqueta. La traducción se aplica en la impresora de texto,
  `GetStringWidth` y **`StringCopy`**: si copias una cadena a un búfer, usa `StringCopy` (no `StringCopyN`) o se
  pierde. `data/translations/tables.inc` se genera y se commitea.
- `LoadSpriteSheet` devuelve 0 para la primera hoja: no comprobar `!= 0`.
- Paletas de BG/OBJ escasas: se reutilizan índices; cada guion de arte documenta su paleta en la cabecera.
- Menú de equipo: estado derivado cada cuadro (`KRefresh`), campo diagonal por tiles (`x + 2y = t`).
- NPC de pruebas: `data/scripts/kuronia_test.inc` + funciones `KuroniaTest_*` al final de `src/overworld.c`.

## Estado de cada interfaz

| Interfaz | Estado | Dónde |
|---|---|---|
| Título, menú principal, idioma | hecho | `kuronia_main_menu.c`, `kuronia_lang.c` |
| Combate (barras, estados) | hecho; en dobles las cuatro cajas son las de individuales (`BoxLook()`, 28 dic 2026), con EXP y números de PS, y al elegir objetivo salen las cartas de Tessera donde estaban las placas (una por Pokémon, la elegida encendida, las que no se pueden elegir apagadas, cuánto le hace el movimiento; las cajas y sus pestañas de tipo se esconden y ceden sus paletas a los iconos). Sin probar: movimientos solo para uno mismo o el compañero. **Botones (Noom, 28 dic): L es la Poké Ball (pestaña a la izquierda) y R los datos de batalla** (pestaña arriba a la derecha, `KuroniaUpdateDataTab()`): R en las órdenes saca esas mismas cartas, todas elegibles y sin cambios de stats, A abre el panel de datos del elegido y B vuelve un paso. **Megaevolución (28 dic):** sobre las placas de movimientos, que bajaron una fila (8 px) junto con las cartas, va el botón de Tessera con «Megaevolucionar» y el icono de la megapiedra equipada; START lo enciende (cian, con ondas que salen de la barra). Pendiente: chispas magenta y manchas blancas de la animación, marca Mega de la caja | `kuronia_battle_status.c`, `kuronia_battle_targets.c`, `kuronia_battle_mega.c`, `tools/kuronia/battle_ui.py` |
| Combate: fondos, fila de Poké Balls, placa de habilidad y botón R | en la ROM (28 dic 2026): fondos de Diamante y Perla en tres horas, elegidos por `GetScene()`; Magma, Aqua, Liga, legendarios y fondo marino siguen con los de Emerald. La placa, en el sitio y tamaño de la original | `src/kuronia_battle_bg.c`, `tools/kuronia/battle_look/{backgrounds,windows}.py` |
| Menú de pausa (carrusel) | hecho; SELECT abre las cajas del PC (sin icono, así lo pidió) y B vuelve al menú. Reglas de las últimas generaciones: desde la Pokédex, cerrado en gimnasios, salas de la Liga y desafíos del Frente (`BoxesHere`), y guardar no cura | `kuronia_pause.c`, `OpenPokemonStorageFromPauseMenu` |
| Pausa: «Nivelar» (R) | en la ROM (28 dic 2026), como los paneles c1 a c3 de `desafio_boceto.png`; reales en `nivelar_real.png`. La historia fija un tope de nivel en `VAR_KURONIA_LEVEL_CAP` (0 = no hay; un guion lo sube con `setvar`). Con tope, y si alguien del equipo está a más de dos niveles por debajo, la barra del lugar anuncia «[R] Nivelar» en su esquina derecha: R muestra sobre cada icono la experiencia que gana (en azul), suena la fanfarria de nivel y el menú de equipo sube a cada uno hasta el tope menos 2 con los pasos del Caramelo Raro (stats, movimientos de cada nivel, cuál olvidar, evolución, que B detiene; si aún puede evolucionar se le ofrece una vez más), y vuelve a la pausa. Quien ya está en ese nivel o por encima no cambia. El tope aún **no impide** pasar de él por otros medios (eso es de los modos desafío, sin hacer), y ningún guion lo fija todavía. Prueba: `probar.py nivelar`; capturas: `ui_fotos.py nivelar`. **Sin probar:** huevos en el equipo, equipo de uno, evolución de dos etapas seguidas vista entera | `party_menu.c` (`CB2_KuroniaLevelUpParty`), `kuronia_pause.c` (`ShowGains`), `start_menu.c` |
| Mochila | hecho | `kuronia_bag.c` |
| Guardado | hecho | `kuronia_save.c` |
| Menú de equipo (diagonal) | hecho; placa y etiquetas como las del resumen, menú de Blanco y Negro 2 | `kuronia_party.c` + `party_menu.c` |
| Resumen (INFO / STATS / MOVS.) | hecho; etiquetas de tipo de Noom (`tools/kuronia/type_chips.py`, español e inglés). Sin atajos: la barra dice B y, en STATS y MOVS., la acción de esa pestaña | `kuronia_summary.c` |
| Opciones | hecho | `kuronia_options.c` |
| Entrada de texto (nombres) | hecho; falta página QWERTY | `kuronia_naming.c` |
| Elección de género | hecho | `kuronia_gender.c`, `tools/kuronia/gender_screen.py` |
| Cajas del PC | **en pausa, sin diseño aprobado** | ver abajo |
| Cuadros de diálogo | hecho en el mapa; revisar otras pantallas | `tools/kuronia/dialog_box.py`, `menu.c`, `text_window.c` |
| Tienda (comprar) | hecho: estantería, cinco cosas por balda; hasta cinco, una balda con toldo. Las decoraciones siguen en lista | `kuronia_shop.c`, `tools/kuronia/shop_screen.py`, boceto `shop_shelf_mock.py`; el menú sobre el mapa sigue en `shop.c` |
| Elección del inicial | hecho | `kuronia_starter.c`, `tools/kuronia/starter_screen.py` |
| Reloj de pared (ponerlo y verlo) | hecho | `kuronia_clock.c`, `tools/kuronia/clock_screen.py` |
| Todas las demás (30 hojas) | **boceto; a Noom le gustan y quedan guardadas para revisarlas luego.** Primero, las de la historia: orden en `docs/inventario_ui.md` | lista completa por archivo en `docs/inventario_ui.md`; `tools/title_mock/ui_mocks.py` y `ui_mocks2.py` |
| Tilesets Ikarus + GS Chronicles fusionados | Villa Raíz en la ROM, con animaciones; Ruta 101 también | `tools/kuronia/tilesets/README.md` |
| Villa Raíz compacta | en la ROM, tilesets propios, césped nivel 3, lago y flores animados | `tools/kuronia/tilesets/littleroot_{rom,tiles,write}.py` |
| Ruta 101 rehecha | en la ROM, tileset propio, rescate de Abedul probado | `tools/kuronia/tilesets/route101_{rom,tiles,write}.py` |
| Centro Pokémon con tienda | en la ROM para todos los pueblos hechos (`LAYOUT_KURONIA_POKEMON_CENTER_1F`, 20×9): tienda a la derecha con un solo vendedor, un solo tono gris azulado, sin escalera ni segundo piso | `center_mart_one_colour_sketch.py`, `valle/world/write_center.py` |
| Pueblo Escaso | en la ROM con sus interiores; sin edificio de Tienda (Noom, 28 dic 2026): un claro con banco en su sitio, y el empleado que regala la Poción está junto al Centro | `tools/kuronia/tilesets/mundo_write.py`, `oldale_interiors_rom.py` |
| Ruta 102 | en la ROM, unida sin corte a Pueblo Escaso y con fundido a Petalia; la lección de Blasco se da dentro de Petalia | `tools/kuronia/tilesets/ruta102_write.py` |
| Arranque y ajustes de partida | sin la pantalla PRET × RHH (`EXPANSION_INTRO`), se corre desde el inicio sin zapatillas (`field_player_avatar.c`), texto rápido por defecto (`new_game.c`) | `src/` |
| Ciudad Petalia | en la ROM, unida sin corte a la Ruta 102 y con fundido a la 104 | `tools/kuronia/valle/world/` |
| Ruta 104 | en la ROM: un mapa con dos layouts (lago y playa) que `ChooseMapLayoutPart()` elige según la fila; fundido con Férrica, Petalia y el bosque, por mar unida a la 105 | `tools/kuronia/valle/world/` |
| NPC del mapa | en la ROM: 63 tipos de la hoja de Blanco y Negro que envió Noom, asignados por papel en todos los mapas; protagonista, rival, mamá y Abedul no cambian | `tools/kuronia/bw_people/LEEME.md` |
| Movimientos, habilidades y objetos | nombres y textos en español, `translations/dex_es.tsv` (tablas de PokeAPI); quien muestra una descripción la parte con `KuroniaFitText()` | `kuronia_dex.c`, `tools/kuronia/dex_es.py` |
| Mapa de la región (normal y Vuelo) | en la ROM (28 dic 2026) con el estilo de HeartGold y SoulSilver: pantalla nueva; las originales siguen para otras regiones, el PokéNav y la Pokédex. El mapa de cada región se arma con `tools/kuronia/region_map/hgss_map.py` (leer su `LEEME.md`). Sin probar: volar con R desde el mapa normal, destinos de dos nombres. **Página ÁREA de la Pokédex (28 dic):** sobre el mismo mapa en una sola capa (`dex.png`), con el «foco» que eligió Noom: todo se oscurece menos las casillas donde vive, las cuevas son un disco encendido con anillo (sprite ventana), y abajo va la barra común con el icono y el nombre; sin hábitat, mapa encendido y «Zona desconocida». Funciones `KuroniaRegionMap_Dex*`, llamadas desde `pokedex_area_screen.c` | `kuronia_region_map.c`, `tools/kuronia/region_map/` |
| Pokédex: la lista (primera pantalla) | en la ROM (28 dic 2026), como `previews/menu/paleta_bw2_boceto.png`: rueda de cinco filas con el icono en su marco de seis lados (a tres cuartos de tamaño), la primera y la última desvanecidas; a la izquierda el sprite sobre el color de su tipo, número, nombre y tipos; franja de vistos y atrapados; barra común. **Paleta de BW2** (rojo, casi negro, dorado), que Noom fijó como la de todas las pantallas: falta pasarla a las demás. Las tareas de la Pokédex original siguen mandando (lista, búsqueda, páginas de la ficha, que aún tienen su aspecto anterior). Sin probar: Pokédex nacional, formas, nombres de más de diez letras | `kuronia_pokedex.c`, `tools/kuronia/dex_list_screen.py`, ganchos en `pokedex.c` y `pokedex_plus_hgss.c` **Al mover** (28 dic): las letras (capa 3, propia) y los iconos se deslizan a su sitio en cinco fotogramas siguiendo la curva (los marcos son del fondo y no se mueven; la fila que sale desaparece de golpe); doce fotogramas después de parar, el elegido da su grito y hace su animación de combate (no al abrir ni al volver de la ficha). |
| Pokédex: páginas de la ficha, búsqueda y registro nuevo | en la ROM (28 dic 2026), como `previews/menu/pokedex_ficha_boceto.png` y `pokedex_stats_bw2_boceto.png`; capturas reales en `pokedex_ficha_en_rom.png`, `pokedex_stats_en_rom.png` y `pokedex_ingles_en_rom.png`. Una ventana a pantalla completa dibujada por código sobre un fondo con el lado del color del tipo; las pestañas van en la capa 1 con las paletas 2 y 4. INFO, ÁREA (franja y barra nuevas), STATS (A recorre stats base, habilidades, crianza y movimientos), EVOL. y formas (filas de la lista; A abre otro miembro), GRITO (la onda del juego dentro de una placa, volumen en barras), TALLA y búsqueda (dos pestañas, lista vertical). Las tareas de la Pokédex siguen mandando; `KURONIA_DEX_PAGES` las desvía. Textos por idioma. Categoría y descripción de cada especie en español (`translations/dex_es.tsv`, filas `NATIONAL_DEX_*`, de PokeAPI; `KuroniaSpeciesText()`), captura en `pokedex_info_es_en_rom.png`. **Pendiente:** las otras formas de una especie (regionales, megas) conservan categoría y descripción en inglés; el nombre de cada forma es solo su región o «Forma». **Sin probar:** registro nuevo tras capturar, Pokédex nacional, megas, evoluciones por intercambio u objeto en pantalla | `kuronia_dex_pages.c`, `tools/kuronia/dex_pages_screen.py`, ganchos en `pokedex.c`, `pokedex_plus_hgss.c`, `pokedex_area_screen.c`, `pokedex_cry_screen.c` |
| Entreno base (sacos del Superentrenamiento de X/Y y ROZA) | en la ROM (28 dic 2026), como la pantalla inferior de la 3DS, que Noom pidió en vez de los colores de la Pokédex (`previews/menu/entreno_boceto.png`, reales en `entreno_real.png`): campo azul con rejilla, marco gris con la placa del nombre, hexágono con stats base (verde) y esfuerzo (amarillo), barra de esfuerzo total a la derecha, bandeja con el equipo. El Pokémon que entrena es su **icono al doble de tamaño**, no el sprite frontal (Noom, 28 dic). Se entra desde el menú de equipo, «Entrenar». A golpea (mantenido, sigue), izquierda/derecha o L/R cambian de Pokémon, START abre los sacos guardados: la bandeja de casillas que eligió Noom (`entreno_sacos_panel_boceto.png`, la 1b), doce casillas por página, **un tipo de saco por casilla con su cantidad** (se acumulan, hasta 99 de cada uno), la elegida encendida, y a la derecha nombre, efecto, golpes y Usar / Tirar / Atrás. Sacos de Noom: S +1 (10 golpes), M +4 (25), L +12 (50) por stat, Reinicio (100), Relax (+20 de amistad, 250). El saco vacío da un saco cada 10 golpes con un 60 % (S 40, M 25, L 10, Reinicio 5, Relax 10, fichas 10). **Fichas (28 dic):** tres sacos más, dibujados por `training_screen.py` con la construcción de los de Noom (Gimmighoul suelto, en su cofre y Gholdengo, que él eligió): S da 1 ficha, M 3 y L 8 (10, 25 y 50 golpes); salen del saco vacío 1 de cada 10 hallazgos (70 % S, 25 % M, 5 % L). El contador (`kuroniaTokens`, hasta 999) va en la placa gris de arriba a la izquierda. **Repartir esfuerzo (28 dic):** SELECT en el entreno abre la pantalla de `entreno_fichas_boceto.png` (hexágono a la izquierda con el contorno blanco de cómo estaba, seis filas con barra y número, «Libres» y «Cuesta»): arriba/abajo eligen stat, izquierda/derecha quitan o ponen de 4 en 4 (L/R de 1 en 1), 1 ficha por cada 4 puntos quitados, A solo acepta con «Libres» en 0 y fichas suficientes, B sale sin cambiar nada. Solo mueve lo ya ganado. La barra del entreno anuncia SELECT, START y B; el avance del saco va debajo de él. Falta: sacos ocultos en los mapas (`KuroniaTraining_GiveBag()` ya existe para los guiones). Se guardan en `gSaveBlock2Ptr->pokedex.kuroniaBagCount` (cantidad por tipo; 28 bytes del relleno con el saco colgado, sus golpes y las fichas). Prueba: `probar.py entreno`; capturas: `ui_fotos.py entreno`. **No hay:** el minijuego de balones, sacos de mejora del minijuego, descanso ni golpes solos con el tiempo. **Sin probar:** equipo de uno, huevos en el equipo, más de doce tipos de saco (segunda página), 99 de un tipo | `kuronia_training.c`, `tools/kuronia/training_screen.py`, boceto `tools/title_mock/training_designs.py`, entrada en `party_menu.c` |
| Escena de evolución | en la ROM (28 dic 2026), como `previews/menu/evolucion_roza_boceto.png`, hecho a partir de capturas de Rubí Omega y Zafiro Alfa (miniaturas de vídeos; reales nuestras en `evolucion_real.png`). **Sala:** verde azulada, con la luz alrededor del Pokémon y otra que baja de arriba, franjas verdes bajas (tramadas), rayo fino vertical, aristas de la cúpula, barras de luz, y la base redonda con una Poké Ball grabada y aro de puntos. Es un dibujo de 16 colores con tres paletas (sala, barras, base) y cuatro juegos de ellas entre los que se funde. Motas celestes que suben en dos capas que se desplazan (no sprites). **Animación** (`KuroniaEvo_Wrap` y `KuroniaEvo_Burst`, en lugar de los destellos y las dos siluetas turnándose de Esmeralda): suben estrellas y el Pokémon se vuelve de luz; un capullo de luz con forma de huevo crece desde la base (un sprite estirado y girado, con el aura latiendo, y rayas de luz cruzando); la luz llena la pantalla (la propia pantalla aclarada dentro de una ventana cuyos lados se fijan línea a línea) con tres aros girando; sale el evolucionado pálido y recupera el color, con rayas horizontales y estrellas. B la detiene mientras el capullo crece. Mensajes en la banda del mapa y en español. Los pasos y sonidos de alrededor siguen siendo los de `evolution_scene.c`. **Sin tocar:** la evolución por intercambio. **En inglés aún:** los textos de aprender movimiento dentro de la escena (son los del combate). **Sin referencia:** los tiempos y lo que ocurre entre captura y captura. **Sin probar:** Shedinja, especies con sprite muy grande delante del capullo | `kuronia_evolution.c`, `tools/kuronia/evolution_screen.py`, boceto `tools/title_mock/evolution_mock.py` |
| Ruta 103 | en la ROM, con la escena del rival y la cueva que se abre tras la Liga | `tools/kuronia/tilesets/ruta103_write.py` |

### Cajas del PC (en pausa)

En la ROM está activa la versión «grafito» (`pokemon_storage_system.c` revestido, `tools/kuronia/box_screen.py`):
panel izquierdo, bandeja del equipo 2×3, flecha 16×16 como la de BW2, 16 fondos de Kuronia de 21×18 tiles. Probado:
mover cursor, cambiar caja, abrir equipo, menús, coger. Mover del equipo a la caja y retirar también. **Sin probar:** liberar,
selección múltiple, modo objetos. Fallo conocido: al volver del teclado el panel sale vacío hasta mover el cursor.

Noom no quedó conforme: quiere **romper la estructura clásica**. Lo que dijo que le importa: ver bien la caja
llena, aprovechar el espacio, **el equipo no necesita sitio propio** (se superpone 2×3 como en X/Y y se oculta), y
solo datos del seleccionado (lo demás, solo iconos). Le gustó la variante 4 de `cajas_caja_primero.png` y las ideas
de `cajas_otras_formas.png`; el último boceto fue el panal a pantalla completa (`cajas_panal_boceto.png`). Todos
los bocetos están en `previews/menu/cajas_*.png` y en `tools/title_mock/box_mock.py` (`v1`…`v13`, `alt_*`,
`box_*`, `shape_*`).

### Cuadros de diálogo (hecho, a falta de revisión)

Eligió el **segundo** de `dialogo_bw2_boceto.png`: banda gris oscura de lado a lado con letras blancas, con la
letra de Esmeralda. Está en la ROM (`tools/kuronia/dialog_box.py` → `graphics/kuronia/dialog/`): `band.png`
sustituye a `message_box.png` (tiles y paleta 15 del mapa), `frame.png` es el marco único de las demás ventanas
(`LoadUserWindowBorderGfx`), y la fila inferior del marco se rellena en `WindowFunc_DrawDialogueFrame`. En Opciones,
la fila «Marco» pasó a ser **«Letra»** (Clásica / Estrecha / Pequeña → `gSaveBlock2Ptr->kuroniaDialogFont`,
`KuroniaDialogFont()` en `menu.c`). **Desde el 28 dic 2026** la banda es negra y deja ver un quinto del mapa, con dos líneas blancas
(tercer píxel de arriba y de abajo): `src/kuronia_dialog.c` cambia el mezclado solo en sus líneas, con una interrupción por línea, y así no
estorba a las nubes ni al clima. **Sin revisar:** cómo se ven los cuadros en pantallas no rehechas (tienda, PC, etc.), que usan su propia
paleta de texto y pueden quedar con interior blanco y marco nuevo.

## Cosas pendientes anotadas (no pedidas aún)

- Elección de género: Noom **descartó** cambiar las figuras por los sprites frontales de batalla ampliados
  (`genero_front_boceto.png`, «está feo»). Se queda con las figuras grandes de Tessera.
- Charla del profesor: sus textos siguen en inglés, y el personaje junto al profesor es el de Esmeralda (Bruno/Aura), no
  el de BW2. El Sí/No de esa charla lleva doble marco.

- Menú de equipo sin probar: revivir, curas de estado, Caramelo Raro, piedras, cartas, dobles, huevos, equipos de
  1/3/4/5, Confirmar (Frente).
- Resumen sin probar desde el PC, en combate, huevos, movimiento que no se puede olvidar. No se portó: página de
  concursos, recordador y renombrar desde el resumen, editor de marcas.
- Entrada de texto: solo se verificó guardar con el nombre de caja.
- `KURONIA_BATTLE_TEST` está desactivado: la partida nueva pide género y nombre.

## Estilo de las respuestas a Noom

- Lo primero, el resultado: qué archivo mirar y qué cambió. Sin relatar los pasos.
- Listas cortas; una tabla solo para medidas o comparaciones.
- Nombrar siempre el archivo de la hoja (`previews/menu/...png`) y enviarlo como archivo.
- Decir el hash del commit y si hubo push.
- Acabar con **una** pregunta concreta de qué sigue o qué aprueba.

### Mapas unidos sin fundido

**Desde el 24 dic 2026 los seis mapas (Villa Raíz, Rutas 101, 102 y 103, Pueblo Escaso y Ciudad Petalia) se escriben juntos con `tools/kuronia/valle/world/todo.sh`: leer su `LEEME.md`. Lo que sigue es historia.**

Villa Raíz, Ruta 101 y Pueblo Escaso van por conexión. Los tres se escriben juntos con `tools/kuronia/tilesets/mundo_write.py`
(reemplaza a `littleroot_write.py`, `route101_write.py` y `oldale2_write.py`): no regenerar uno solo, porque comparten
las primeras paletas, tiles y metatiles. La Ruta 103 se añadió después con
`ruta103_write.py`, que vuelve a escribir Pueblo Escaso (su norte cambió). Las Rutas 102 y 110 siguen siendo de Emerald y entran con fundido.
