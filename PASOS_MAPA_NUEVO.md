# Pasos para cada mapa nuevo

Qué hacer, en orden, cada vez que Joaquin pida un mapa («seguimos con Pueblo Escaso», «haz la Ruta 102»…).
Este documento es el **proceso**. Los criterios de composición están en `GUIA_MAPEO.md` y las piezas en
`tools/kuronia/tilesets/README.md`: se leen los dos antes de dibujar.

**Dos paradas obligatorias:** no se toca la ROM sin que apruebe el boceto, y no se hace push sin que lo pida.

| Fase | Termina cuando |
|---|---|
| 1. Estudiar | Está escrita la ficha del mapa |
| 2. Planear | Hay una idea, un punto de interés y un plano |
| 3. Boceto | Pasa las medidas y se envía la imagen → **esperar aprobación** |
| 4. Pasar a la ROM | Compila y todos los eventos están movidos |
| 5. Probar | Escenas, puertas y salidas jugadas en el emulador |
| 6. Entregar | Commit local, capturas y ROM enviadas → **push solo si lo pide** |

## 1. Estudiar

- [ ] Leer `data/maps/<Mapa>/map.json` y `scripts.inc`, y su entrada en `data/layouts/layouts.json`.
- [ ] Rellenar la **ficha**:
  - Tamaño y tilesets actuales.
  - Puertas y a qué interior llevan.
  - Salidas y mapas vecinos, y si cada unión es conexión o entrada (warp).
  - Personajes, carteles, objetos y bayas.
  - Disparadores de la historia, con su variable.
  - Movimientos fijos del guion: cuántos pasos y hacia dónde. Esas casillas tienen que quedar libres.
- [ ] Dibujar el mapa original y el de Hoenn Adventures (`tools/kuronia/tilesets/map_metrics.py` sabe leerlo).
  Adventures es **solo para estudiar ideas**: ni su arte ni su ROM entran en el repositorio.
- [ ] Mirar cómo acaban los mapas vecinos ya rehechos: ancho y posición del camino, tipo de bosque.
- [ ] Si es un sitio con algo particular (mar, cueva, ceniza), buscar qué piezas hay en Ikarus y GS Chronicles.

## 2. Planear

- [ ] Responder en una línea cada una: qué lugar es, por qué existe, cuál es su **único** punto de interés.
- [ ] Decidir qué lo diferencia de los mapas ya hechos (relieve, agua, edificios, tipo de borde).
- [ ] Partir del **tamaño original**. Crecer solo si algo no cabe, y decir por qué.
- [ ] Desnivel solo si aporta algo. Repisa = salto en rutas; altura = pared de roca.
- [ ] Elegir modelos de edificio que no repitan los de los pueblos vecinos.
- [ ] Reservar primero las casillas de las escenas; después terreno, edificios, camino, bosque, adornos y vida, en ese orden.
- [ ] Que la salida y la entrada de dos mapas vecinos coincidan en columnas y anchura.

## 3. Boceto

- [ ] Escribir el plano en `tools/kuronia/tilesets/<mapa>.py`. Plantillas: `remaster.py` para pueblos y `route101.py`
  con `mkroute.py` para rutas.
- [ ] El tileset **primario** `remaster_general` no cambia: lo comparten todos los mapas, y el guion lo comprueba. Lo
  propio del mapa va en un secundario (512 tiles, paletas 6 a 12).
- [ ] Pasar las medidas:
  - `map_rules.py`: ninguna casilla por debajo del 60 % de relleno y pocas esquinas vacías.
  - `map_metrics.py`: simetría por debajo de 40; en pueblos, 60 piezas o más por pantalla.
  - `route_metrics.py` en rutas: cantidad y forma de la hierba alta.
  - Alcance a pie: todas las puertas, carteles y salidas; en rutas, qué se puede evitar y qué no.
- [ ] Repasar la lista de `GUIA_MAPEO.md` §14 y mirar el mapa a 240 x 160 desde cada entrada y puerta.
- [ ] **Mirar desde el jugador** (`GUIA_MAPEO.md`, «Mirar desde el jugador»): pasar `pov.py`, enviar su hoja con el boceto y decir qué se puso en cada vista pelada.
- [ ] Buscar **césped sin uso**: por cada claro de 2 x 3 o más, decir para qué sirve; si no hay respuesta, cerrarlo.
- [ ] Dibujar personajes y Pokémon en su sitio, solo sobre casillas transitables. Sprites solo de Tessera, NoomEngine o la hoja de NPC de Noom (`tools/kuronia/bw_people/`).
- [ ] Guardar `previews/mapa/<mapa>_boceto.png` (y `.gif` si hay agua o flores en movimiento).
- [ ] Enviar la imagen, decir en pocas líneas la idea y los fallos conocidos, y **preguntar si lo aprueba**.

Si no convence, varias alternativas numeradas en una hoja y que elija.

## 4. Pasar a la ROM (solo con el boceto aprobado)

- [ ] Escribir mapa, borde y secundario con `--write`. Si el secundario es nuevo, declararlo en
  `src/data/tilesets/{graphics,metatiles,headers}.h` e `include/tilesets.h`.
- [ ] `layouts.json`: ancho, alto y tilesets.
- [ ] Mover en `map.json`: personajes, puertas, carteles, disparadores y conexiones.
- [ ] Mover en `scripts.inc`: `setobjectxyperm`, posiciones y recorridos. El guion mueve a la gente **sin mirar choques**.
- [ ] Buscar el mapa en todo el repositorio: entradas desde los mapas vecinos e interiores, `src/data/heal_locations.json`
  (punto de curación y vuelo), otros guiones que coloquen al jugador ahí.
- [ ] Puertas animadas: casilla con comportamiento de puerta, dibujos en `graphics/door_anims/` y entrada en
  `src/field_door.c`. Sin eso, la puerta no se abre a la vista.
- [ ] Unión sin corte entre mapas con tilesets propios (como Villa Raíz ↔ Ruta 101 ↔ Pueblo Escaso):
      los tres comparten las primeras 4 paletas, 147 tiles y 75 metatiles (`tools/kuronia/tilesets/mundo.py`), y las 6
      filas a cada lado de la unión usan solo esos. Los árboles siguen de un mapa a otro. El juego cambia el primario al
      cruzar (`LoadMapFromCameraTransition`) y redibuja la vista (`CameraUpdate`). Probar con `probar.py union vista`.
- [ ] Uniones: dos mapas con el mismo primario pueden ir por conexión, sin corte. Con un vecino sin rehacer, entrada (warp)
  con comportamiento de flecha (0x64 norte, 0x65 sur) hasta que le toque.
- [ ] Cada hueco nuevo junto a una salida puede dejar saltarse un disparador: comprobar que cierran todo el ancho.
- [ ] Encuentros salvajes: siguen en `src/data/wild_encounters.json`; comprobar que la hierba o el agua tienen el
  comportamiento correcto.
- [ ] `make -j3` sin errores.

## 5. Probar en el emulador

Primero apuntar las posiciones en `tools/kuronia/eventos/<Mapa>.json` y añadir sus escenas a `probar.py` (ver `LEEME.md` de esa carpeta): 28 escenas
en 25 s. Villa Raíz se probó al principio a mano y costó casi una hora; no repetirlo.

Con `tools/kuronia/emu/scene.py` se arranca en cualquier casilla y momento de la historia, sin jugar el principio.

- [ ] Centro Pokémon: siempre el de la tienda dentro (sin edificio de Tienda en el pueblo nuevo); añadir el pueblo a la lista de `world/write_center.py`, con el guion de su vendedor.
- [ ] Interiores: tileset y diseño propios por cuarto (`tools/kuronia/tilesets/oldale_interiors_rom.py`). La enfermera va en (7,2) y el jugador en (7,4): las
      bolas de la cura salen en un punto fijo de la pantalla. Las tiendas dejan libre la paleta 12. Los Centros rehechos no llevan PC. Curar y comprar hasta el final en cada uno.
- [ ] Entrar y salir por **todas** las puertas y todas las uniones, en los dos sentidos.
- [ ] Cada escena de la historia desde cada casilla que la puede activar, con chico y con chica.
- [ ] Hablar con cada personaje y leer cada cartel.
- [ ] Rincones: ningún sitio donde quedarse atrapado ni atajo que se salte una escena.
- [ ] Capas: pasar por detrás de árboles, tejados y carteles.
- [ ] Hierba alta, repisas y agua: encuentros, salto, reflejos.
- [ ] Mirarlo de día y de noche, y abrir el menú de pausa.
- [ ] Comparar la captura con el boceto: deben verse iguales.

## 6. Entregar

- [ ] Guardar `previews/mapa/<mapa>_en_rom.png`.
- [ ] Anotar lo aprendido en `GUIA_MAPEO.md` (en su sección) y el caso en `GUIA_MAPEO_HISTORIAL.md` (qué cumple y qué falta) y las piezas nuevas en el README de tilesets, con
  sus créditos.
- [ ] Commit local, mensaje en inglés.
- [ ] Enviar ROM y capturas. Decir el hash, qué se probó, **qué no**, y si las partidas guardadas allí pueden cargar en una
  casilla rara.
- [ ] Preguntar una sola cosa: si se sube o con qué mapa se sigue.

## Registro

| Mapa | Estado | Falta |
|---|---|---|
| Villa Raíz | En la ROM, rehecha (32×29, boceto 9), 982 tiles; captura `mundo_dos_tonos_en_rom.png` | — |
| Ruta 101 | En la ROM, rehecha (35×28, `ruta101_v7`), piedra C2 (también en Villa Raíz), salto en dos tramos con dos pinos (`ruta101_salto_en_rom.png`) | — |
| Pueblo Escaso | En la ROM; salida sur nueva y tilesets en cuatro partes (`tools/kuronia/valle/world/LEEME.md`) | Segundo piso del Centro |
| Ruta 103 | En la ROM (`ruta103_write.py`), 82×28, 889 tiles, 622 metatiles; captura `ruta103_en_rom.png` | La Ruta 110 sigue siendo de Emerald y entra con fundido |
| Ruta 102 | En la ROM (`ruta102_write.py`), 61×27, 660 tiles, 554 metatiles; `ruta102_en_rom.png`. Joaquin autorizó pasarla sin ver antes el boceto | Que la revise; Petalia sigue siendo de Emerald y entra con fundido |
| Ciudad Petalia | **En la ROM** (plano B de `petalburg_layouts.py`, `world/petalburg_rom.py` y `world/write_petalburg.py`), 38×30: 8 columnas más al oeste que el boceto; 966 tiles, 555 metatiles; `petalia_en_rom.png`. Gimnasio 2, Centro 40, casas 83, 75 y 131 del catálogo; sin Tienda, el vendedor está en el Centro | Interiores de las casas y del gimnasio, aún de Emerald; la Ruta 104 entra con fundido |
| Ruta 104 | **En la ROM** (`route104_sketch_2.py`, `world/route104_rom.py`, `compile_route104.py`, `write_route104.py`), 48×88, dos mitades que solo se unen por el Bosque Petalia: norte 677 tiles y 367 metatiles, sur 908 y 528; `ruta104_en_rom.png`, `ruta104_playa_en_rom.png`. Floristería: invernadero 30; casa del Sr. Arenque: 63 | Férrica, el Bosque Petalia y la Ruta 105, aún de Emerald: las dos primeras entran con fundido y en la 105 el mar cambia de color |

- **Villa Raíz compacta** (23 dic 2026): 39×35, 954 tiles, 375 metatiles. Truco: el suelo en la primera capa y todo lo que se apoya en él (matas, flores,
  árboles, casas) en la segunda, así una mata sirve sobre cualquier césped. El agua no puede ser de las que reflejan: el reflejo saldría sobre el césped.

- **Ruta 103** (23 dic 2026). Lo que las pruebas no vieron y sí las capturas:
  - En un borde con fundido, el mapa sigue 7 casillas más allá del paso: si no, se ve el borde (mar o árboles) cortando el camino. En la 103 se
    alargó el dibujo; en la 110 el paso se movió 7 casillas hacia dentro.
  - El agua se anima tile a tile, solo los de azul liso con ondas. Hacerlo por casillas dejaba dientes donde se juntan el agua clara y la honda.
  - Para rehacerla: `route103_all.sh`; volver los datos del juego a `4f86c943af` (antes de la 103) y pasar `ruta103_write.py`, que se usa una sola vez.
  - El agua va a la altura 1 y la tierra a la 3. Comprobarlo con el Surf de `probar.py`, que cruza de orilla a orilla.
  - Colisiones: añadir el mapa a `MAPAS` en `tools/kuronia/valle/world/collisions.py`, mirar su hoja y pasar `probar.py colision`.

- **Ruta 102** (24 dic 2026): estanque de nenúfares en medio, orilla norte con hierba a la ida y orilla sur sin ella a la vuelta, bajando dos repisas.
  - Unión de lado: las 8 columnas a cada lado usan solo piezas comunes (`route102_seam.py`), y el bosque sigue la misma cuadrícula que el del pueblo.
  - Petalia se alargó 8 columnas al este para que su borde no corte el camino. Su salida son las filas 16 a 18.
  - La lección de Blasco cruzaba a la ruta por la conexión: ahora se queda en Petalia, nueve pasos antes.

## Tiles permitidos

**La naturaleza de los mapas de Hoenn sale solo de `ESTANDAR_NATURALEZA.md`** (24 dic 2026). La tabla de abajo es el historial y vale para edificios y mapas de estaciones.

Regla de Joaquin (23 dic 2026): nada de Emerald ni de Rojo Fuego. Solo GS Chronicles, Ikarus y lo que él apruebe.

| Fuente | Piezas | Estado |
|---|---|---|
| GS Chronicles, Ikarus | todas | permitidas |
| Magiscarf, «Tileset ver.3» (`tools/kuronia/tilesets/magiscarf/`, CC BY-NC-SA 3.0, con crédito) | toda la hoja | la envió Noom (24 dic 2026) para los mapas de estaciones; en los de Hoenn, preguntar antes |
| Teselia, de NoomEngine | césped y camino de tierra | aprobadas (Pueblo Escaso) |
| Tileset que envió Joaquin (`1000292133.png`, autor sin confirmar, no está en el repo) | casa azul con chimenea y su jardín (tronco, letrero, flores, helechos), Centro Pokémon con jardineras, Tienda de techo gris | aprobadas: las marcó en rojo |
| El mismo tileset | casa roja con chimenea, arco con enredadera | aprobadas (la roca y el árbol ámbar ya no se usan) |
| Magiscarf | banco, leña, barril, cerca | aprobados con el plano B de Petalia (24 dic 2026) |
| Magiscarf | arena, cascada, puente de madera | aprobados con la Ruta 104 (24 dic 2026) |
| Magiscarf | poza de marea; escalón hundido en el mar (92 y 88) | **rechazados**: los marcó en rojo; en su lugar, rocas secas y agua clara junto a la playa |
| Dibujadas por Claude (`tools/kuronia/valle/beach_umbrellas.py`) | sombrilla inclinada, con palo y sombra | aprobada: «2» en `ruta104_playa_opciones.png`. La vista desde arriba queda **descartada** |
| Catálogo de edificios | invernadero de cristal (30) y casa de tejas azules con jardineras (63) | aprobados: los marcó en rojo en `ruta104_casas_opciones.png`; la casa de paja 79 y la cúpula 100, **descartadas** |
| Hoja grande, Luna Maddalena, Ikarus | gimnasio de cúpula, Centro rojo de ladrillo, casa azul, casa naranja, casa verde con jardineras | aprobados: los marcó en rojo o vienen en el plano B |
| El mismo tileset | casas grandes azul y roja (Villa Raíz) | aprobadas: las marcó en rojo |
| El mismo tileset | lago con orilla de roca, nenúfares, buzón rojo y su versión azul | aprobadas: «nos quedamos con el 3, aplica a la rom» |
| El mismo tileset | edificio marrón con máquinas como laboratorio | descartado: prefiere el laboratorio verde de Ikarus |
| El mismo tileset | muro de roca en anillo, el rojizo | aprobado |
| El mismo tileset | repisa baja (recoloreada como la orilla del lago), tronco claro y tocón | aprobados: «la 2 y aplica a rom» |
| El mismo tileset | acantilado marrón de dos filas, mar azul con zona profunda, tierra de bayas, rocas de mar en gris azulado | aprobados con el boceto de la Ruta 103 |
| El mismo tileset | rocas de mar rosadas; meseta grande de roca como mirador del rival | **rechazadas**: «eso queda mal» y «las rocas en el río no combinan bien». Las rocas se recolorean: ver `ruta103_rocas_boceto.png` |
| GS Chronicles | borde fino de roca (392, 379…) como muro | **rechazado**: «está fea la roca» |
| Dibujadas por Claude (`tools/kuronia/valle/seaside_pieces.py`) | sombrillas, toallas, bote, boya, castillo, cubo, cangrejo, conchas, estrella, ondas, huellas, algas, piedritas | aprobadas con el mapa: «perfecto» (24 dic 2026) |
| El mismo tileset | cabaña de tejado verde y casa rosa pequeña | **descartadas** en Villa Raíz («quita las 2 casas») |
| Calles de cemento para el primer pueblo (`primer_pueblo_cemento_opciones.png`: losas, ladrillo y adoquín) y piezas de vida de Magiscarf (`primer_pueblo_piezas_opciones.png`) | las tres y los 18 grupos | **descartadas** (28 dic 2026): «no, regresa, ahora mismo estamos combinando muchos tiles, usa GS e Ikarus». Para el pueblo nuevo, solo GS Chronicles e Ikarus |
| «Tiles de ciudad», Pablus94 y Luna Maddalena (`tools/kuronia/valle/houses/`) | casas de techo gris, laboratorio en L, Centro Pokémon rojo | las envió Noom (24 dic 2026); en uso en Villa Raíz v3, boceto 5; públicos con créditos |
| Luna Maddalena (`tools/kuronia/tilesets/lunamaddalena/`) | cabañas, laboratorio turquesa, buzón, Centros, mansión, andén | las envió Noom (24 dic 2026); en uso en Villa Raíz v3, boceto 7 |
| Pablus94 (`tools/kuronia/tilesets/pablus94/`) | ciudad, interiores, laboratorio por dentro, árboles, playa | las envió Noom (24 dic 2026); con créditos |
| Árboles de las Rutas 102 y 103 (`tools/kuronia/valle/trees/`) | árbol grande y pino fino, en dos tonos: claro y verde profundo (`trees_light/*_c` y `*_p`; «deben ser 2 tonos», «el 1») | **los de todo mapa de Hoenn**: los marcó en rojo (24 dic 2026). Los de Magiscarf, solo en los mapas de estaciones |
| Emerald, Rojo Fuego | cualquiera | **prohibidas** |

Cada vez que apruebe o rechace una pieza, actualizar esta tabla.
