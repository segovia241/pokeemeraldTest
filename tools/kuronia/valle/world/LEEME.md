# Los cinco mapas unidos, en la ROM

**Desde el estándar de naturaleza (24 dic 2026) se usa `todo.sh`** (unos 2 minutos): `saca3.py` → `compila2.py` → `ver_5.py` → `escribe2.py c4bfd5ef81` → `after_write_2.patch` → `eventos.py aplicar` → `make`.
Antes, una vez: `saca.py raiz9`, `saca.py ruta2` y `viejos.py` (de los mapas viejos solo se leen planta y comportamientos). `compila.py` y `escribe.py` son historia.
- **Todas las paletas de naturaleza son las mismas en los ocho tilesets:** 2 = árboles; 0, 1, 3, 4, 5, 10 y 11 = campo. Quedan 6, 7, 8, 9 y 12 para los edificios de cada pueblo o para lo propio de cada ruta.
- Agua animada en el tile 300 de R, L, A y B. Los tiles 498-511 de Pueblo Escaso siguen reservados para la animación de flores vieja, que ya no se ve.
- La cueva de la Ruta 103 va cerrada en el mapa; los metatiles 512 y 513 son la abierta y los pone el guion tras la Liga.
- `mundo5.py` (`five_maps.py`) une los cinco bocetos para mirar las costuras antes de compilar.

## Antes del estándar

Escribe a la vez Villa Raíz, la Ruta 101, Pueblo Escaso y las Rutas 102 y 103. Sustituye a `tilesets/mundo_write.py`.

Los guiones trabajan en `/tmp/rz` con los bocetos de `/tmp/kt/mg` (`raiz9.py` = `littleroot_v3_sketch_9.py`, `ruta2.py` = `route101_v7_sketch_2.py`, con `VERDE=3 SALTO=17 PIEDRA=C2`).

1. `saca.py raiz9`, `saca.py ruta2`: capas de cada boceto.
2. `viejos.py`: lee del repositorio los mapas ya hechos y les da los dos tonos a los árboles. **Partir de `c4bfd5ef81`**, antes del cambio.
3. `cuello.py`: salida sur de Pueblo Escaso.
4. `compila.py`: paletas, tiles y metatiles; `ver_c.py` los dibuja para compararlos con el boceto.
5. `escribe.py c4bfd5ef81`: vuelve los datos a ese commit y los escribe; después, `git apply after_write.patch`, `eventos.py aplicar` y `make`.
   Deshace lo que se haya cambiado luego en `data`, `src`, `include` y `graphics`: guardar antes un parche.

- Los guiones leen los mapas viejos de `/tmp/base` (`git archive c4bfd5ef81`). `SALTO=0…17` elige el salto de la Ruta 101 (hojas `ruta101_salto_opciones.png` y `ruta101_salto_estilos.png`).
- **Dos tonos con un solo juego de tiles:** la paleta 2 lleva 3 colores comunes, 6 del árbol claro y 6 del oscuro.
- **Pueblo Escaso va en cuatro partes** (`sOldaleParts` en `overworld.c`): norte, centro, sur y salida, con los mismos números de metatile. El juego cambia de una a otra al caminar, cuando
  lo que hay en pantalla está en las dos. Si se mueve algo, respetar las filas de `T_()` en `compila.py`.
- En una unión solo tienen que coincidir las casillas que caben en pantalla (5 o 6 filas, 8 columnas).

Salto de la Ruta 101: piedra **C2**, elegida (24 dic 2026). La terraza 7 le pareció «muy simétrica»: formas irregulares `SALTO=8|9|10` (`ruta101_terraza_formas.png`, `terrace_shapes.py`), y de la 9, «mejóralo»: `SALTO=11` (`ruta101_terraza_final.png`), rechazada: «sigue feo, coloca 2 arbolitos chicos en medio»: `SALTO=13|14|15` (`ruta101_salto_pinos.png`); eligió la A (13) «pero mejóralo»: `SALTO=16` (`ruta101_salto_pinos_2.png`); al final volvió a marcar la 4: «esa posición». `SALTO=4` (repisa de Ikarus) o `17` (roca del muro), `ruta101_salto_posicion_4.png`, **elegida la 17, en la ROM**. «Así está bien pero los bordes no quedan bien»: ningún extremo de una repisa queda suelto; nace del suelo poco a poco, se mete detrás de un árbol o muere en otra roca. Los codos de roca a la vista no le gustan: taparlos con pinos. Regla: una altura no lleva un lado recto y un frente recto de una pieza; que dé un escalón. Terreno alto escondido en el bosque junto al agua rompe la orilla: no dejarlo.

La rampita de la punta izquierda y el corte contra la charca le parecieron feos: «deberían terminar bien». `PUNTA=A|C|B` (`ruta101_salto_puntas.png`, `jump_ends.py`): redondas, levantadas o con una piedra; `V` es lo que hay en la ROM. Pendiente de elegir.
Marcó además el encuentro con los pinos (la roca cortada en recto detrás del tronco): `PUNTA=D|E|F` (`ruta101_salto_puntas_2.png`): cuatro puntas redondas, levantadas, o la roca que dobla por detrás. Pendiente de elegir.
El tramo corto de dos casillas le pareció feo («extiende»): `PUNTA=H|G` (`ruta101_salto_puntas_3.png`), levantadas o redondas, con el tramo de la charca de tres casillas hasta la orilla. Regla: un tramo de repisa no baja de tres casillas. **Eligió la B (`PUNTA=G`, la de por defecto): en la ROM.** Una repisa es una pieza entera, cerrada en curva a los dos lados; ni rampitas ni extremos cortados detrás de un tronco.

`captures_hours.py`: los mapas a cada hora del día (`emu_minute` pone el reloj). `tint_options.py`: compila y compara tintes de mañana, atardecer y noche.

## Ciudad Petalia (24 dic 2026)

- `petalburg_rom.py` extiende el plano B ocho columnas al oeste; `write_petalburg.py` (`escribe_p.py`, tras `escribe2.py`) pone declaraciones, puertas, eventos, la salida a la Ruta 104 (ensanchada a 48) y el vendedor del Centro.
- Las paletas de naturaleza se leen de `nat.pk` (el `compilado.pk` anterior) para que no cambien de tono al sumar mapas. Petalia usa la 10 para sus edificios: una paleta por edificio y una para banco, leña y flores.
- La casa verde se ve desde la Ruta 102: las paletas que la dibujan son también de la ruta (`DE_P`).
- Donde tejado y árbol comparten tile, dos capas (`dos`); en Petalia dos tiles que no se distinguen se juntan (`UM1`, `UM2`).
- En la unión, cada mapa dibuja también los primeros árboles del otro, el de la derecha encima.
- **Todo cambio a mano en `src`, `data` o las pruebas tiene que estar en `after_write_2.patch`** (`patch_files.txt` dice de qué archivos): `todo.sh` los devuelve al commit de partida. Hacerlo con `parche.sh` nada más tocarlos.

## Centro con tienda (24 dic 2026)

- `write_center.py` es el último paso de `todo.sh`: tileset, sala y eventos de los Centros de Pueblo Escaso y Petalia. Enfermera en (7,2), vendedores en (13,2) y (15,2), salidas (6,8) y (7,8). 12 paletas: la última es del menú de compra.
- Los segundos pisos siguen en la ROM, pero nada lleva a ellos (intercambio y combate por cable).
- Los sprites `_FRLG`, `OBJ_EVENT_GFX_CLERK` incluido, no existen en esta versión: apuntan a nada y reinician el juego al volver al mapa. La vendedora es `OBJ_EVENT_GFX_KURONIA_CLERK_F`.
- `src/new_game.c` no puede ir en el parche, porque `escribe2.py` también lo cambia: el texto rápido lo pone un `sed` de `todo.sh`.

## Con dos agentes (24 dic 2026)

- `escribe2.py` devuelve al commit de partida **solo** los archivos de `map_files.txt`; antes devolvía carpetas enteras y borraba el trabajo del otro agente. Un mapa nuevo añade ahí los archivos que escriba.
- Tras `todo.sh`, `git status` no debe mostrar nada fuera de la zona de mapas de `COORDINACION.md`.

## Ruta 104 (24 dic 2026)

- `r104.sh` (boceto → `route104_rom.py` → `compile_route104.py`) y después `todo.sh`, que llama a `write_route104.py` tras Petalia. Capturas: `captures_route104.py`.
- **Un mapa, dos layouts**, cada uno con sus tilesets: no cabía en 1008 tiles. `ChooseMapLayoutPart()` (`src/overworld.c`) elige el del norte por encima de la fila 42. Las mitades solo se unen por el bosque, así que el cambio nunca se ve.
- La Ruta 105 sigue unida por mar y es de Emerald: el tileset del sur guarda en los números de metatile que ella usa nuestros dibujos, y nuestras filas 80 en adelante van del 907 en adelante, añadidos también al tileset de Azuliza. El color del mar cambia al cruzar.
- Férrica creció de 60 a 68 filas (las de la Ruta 104 antigua) y pasa con fundido: (14-17,60) ↔ (14-17,6).
- Las bayas eligen paleta por posición en `sObjectEventSpritePalettes`: al poner gente nueva delante salían con colores ajenos. Ahora se busca la primera por su etiqueta.

## Revisar colisiones (28 dic 2026)

- `python3 tools/kuronia/valle/world/collisions.py [mapa]`: recorre el mapa como el jugador (a pie, repisas y Surf), lo compara casilla a casilla con el dibujo y deja `/tmp/m/col_<mapa>.png` (verde: a pie; azul: con Surf; amarillo: repisa; magenta: libre pero sin llegar; rojo: sólido). Mirarla siempre antes de dar un mapa por bueno.
- `probar.py colision`: la auditoría de todos los mapas (nadie rodea una salida, se llega a todos) y pasos sueltos en el emulador.
- Una salida lleva puerta en **todas** las filas del camino, césped incluido: la 104 tenía tres de cuatro y se rodeaba.
- `PLANAS` (estrella, conchas, toallas) se pintan en el suelo y se pisan; en `COPAS` (sombrillas) solo bloquea el palo.
- A propósito: los lagos de Villa Raíz y la Ruta 101 van cerrados (no tienen Pokémon de agua), y su orilla de abajo no se pisa.

## Verdes (28 dic 2026)

`nature_palette.py` es el último paso de `todo.sh` antes de `make`: pone los verdes de la paleta 13 en los `.pal` de los siete mapas y en la hierba que se mueve. Se puede repetir. Capturas: `captures_greens.py`.
