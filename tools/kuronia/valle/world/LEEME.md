# Los cinco mapas unidos, en la ROM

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
