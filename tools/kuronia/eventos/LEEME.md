# Posiciones de eventos y pruebas rápidas

El juego **no lee** esta carpeta: es la referencia de quien edita los mapas.

- `LittlerootTown.json`, `Route101.json`, `OldaleTown.json`: dónde está cada persona, puerta, letrero, disparador y escena (casillas de `map.json`).
- `eventos.py revisar`: ¿coincide con el juego?, ¿se puede pisar?, ¿se puede pasar de largo sin activar la escena?
- `eventos.py aplicar`: escribe el `.json` en `map.json` y `scripts.inc`. Los pasos de mamá en las zapatillas se calculan solos.
- `probar.py [palabras]`: juega las escenas sin ventana, unos 45 s para las 36 de Villa Raíz y la Ruta 101. `probar.py ruta` o `probar.py zapatillas` solo esas; `--fotos` guarda capturas en `/tmp/ref`.

**Para mover algo:** cambiar el `.json` → `python3 eventos.py aplicar` → `make -j3` → `python3 probar.py <escena>`. Unos 30 s en total.
Si se rehace el mapa, `*_write.py` escribe `map.json`: poner después las mismas casillas en el `.json` y pasar `revisar`.

No lo cubre: camión, `new_game.c` y `heal_locations.json` están apuntados pero se cambian a mano. Pueblo Escaso tiene posiciones, pero aún no pruebas.
