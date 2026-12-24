# Los cinco mapas unidos, en la ROM

Escribe a la vez Villa Raíz, la Ruta 101, Pueblo Escaso y las Rutas 102 y 103. Sustituye a `tilesets/mundo_write.py`.

Los guiones trabajan en `/tmp/rz` con los bocetos de `/tmp/kt/mg` (`raiz9.py` = `littleroot_v3_sketch_9.py`, `ruta2.py` = `route101_v7_sketch_2.py`, con `VERDE=3`).

1. `saca.py raiz9`, `saca.py ruta2`: capas de cada boceto.
2. `viejos.py`: lee del repositorio los mapas ya hechos y les da los dos tonos a los árboles. **Partir de `c4bfd5ef81`**, antes del cambio.
3. `cuello.py`: salida sur de Pueblo Escaso.
4. `compila.py`: paletas, tiles y metatiles; `ver_c.py` los dibuja para compararlos con el boceto.
5. `escribe.py c4bfd5ef81`: vuelve los datos a ese commit y los escribe; después, `eventos.py aplicar` y `make`.
   Deshace lo que se haya cambiado luego en `data`, `src`, `include` y `graphics`: guardar antes un parche.

- Los guiones leen los mapas viejos de `/tmp/base` (`git archive c4bfd5ef81`). `SALTO=0…7` elige el salto de la Ruta 101 (hojas `ruta101_salto_opciones.png` y `ruta101_salto_estilos.png`).
- **Dos tonos con un solo juego de tiles:** la paleta 2 lleva 3 colores comunes, 6 del árbol claro y 6 del oscuro.
- **Pueblo Escaso va en cuatro partes** (`sOldaleParts` en `overworld.c`): norte, centro, sur y salida, con los mismos números de metatile. El juego cambia de una a otra al caminar, cuando
  lo que hay en pantalla está en las dos. Si se mueve algo, respetar las filas de `T_()` en `compila.py`.
- En una unión solo tienen que coincidir las casillas que caben en pantalla (5 o 6 filas, 8 columnas).

Salto de la Ruta 101: Noom eligió el **7** y la piedra **C** «más natural» (24 dic 2026). `PIEDRA=C1|C2|C3` son las tres versiones (`ruta101_piedra_natural.png`), pendiente de elegir; los tonos están en `PIEDRAS` de `magiscarf_painter.py`. Terreno alto escondido en el bosque junto al agua rompe la orilla: no dejarlo.
