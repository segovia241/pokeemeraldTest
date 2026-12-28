# Estándar de naturaleza de Hoenn

Noom (24 dic 2026): «debemos tener un estándar de naturaleza, asegurar que el resto de mapas siga ese estándar». Es lo que aprobó en la
Ruta 101 y Villa Raíz. **Todo mapa de Hoenn se pinta con `tools/kuronia/valle/nature_standard.py` (`Mundo`)**, no a mano ni con otras piezas.
Lámina: `previews/mapa/estandar_naturaleza.png`. Los mapas de estaciones (otoño, nieve, cerezos, costa) llevan su propia paleta y quedan fuera.

| Elemento | Cómo es | Reglas |
|---|---|---|
| Césped | Magiscarf, verde (142,204,120) | uno solo; sin manchas de otro verde |
| Tierra | arena clara con borde de césped | manchas de 2×2 o más, sin cuellos por una esquina; las migas de menos de 6 casillas se quitan |
| Hierba alta | verde azulado, borde ondulado | manchas unidas; nada de casillas sueltas ni adornos |
| Roca | tono **C2** (luz cálida, sombra fría) | muros de dos filas de cara; escalones del contorno de 2 filas o más; en el bosque el muro se mete detrás del primer árbol |
| Escalera | la de la hoja, píxel a píxel, con sus siete tonos y su borde de césped (`escalon()`, Noom 28 dic 2026: «fiel a como estaba originalmente»); ni sombras ni camino encima | 3 o 4 casillas de ancho |
| Repisa de salto | roca del muro, pieza entera | puntas redondas a los dos lados, 3 casillas o más; ni rampitas, ni codos a la vista, ni extremos cortados tras un tronco |
| Agua | azul (70,166,208) con fondo visible | la orilla es la misma roca; de frente ocupa 2 filas sólidas, de lado y por detrás se puede pisar; rocas del mismo tono C2 |
| Playa | arena clara de Magiscarf, orilla de espuma | agua más clara en las dos casillas junto a la arena, con borde ondulado (`MAR='claro'`), nunca un escalón hundido; las cosas de playa se ven de frente, como el resto del mapa; la roca que da a la arena es sólida, no se pisa el borde; la playa se cierra con orilla antes del límite del mapa |
| Cascada | entre dos muros de roca, espuma al pie | baja de una terraza a la de abajo; no se pisa |
| Puente | madera, 3 casillas de ancho | de orilla a orilla, nunca acaba en el agua (salvo un muelle) |
| Bosque | árbol grande de las Rutas 102/103 | dos tonos por grupos; en cuadrícula de 2×2; sombra honda entre cuatro árboles, césped en el borde |
| Pino fino | mismos dos tonos | suelto o en grupos cortos, no más de dos en columna |
| Cosas | tronco, tocón, rocas, agujas, flor alta, cartel verde | nunca apiladas; una roca grande no toca a otra |
| Detalles | flores, matas, piedritas, setas | en familias de 2 a 4, lejos de puertas y personas |
| Bayas | tierra ovalada con borde de césped | — |

**Ya no se usan en Hoenn:** árbol ámbar, césped de Teselia, hierba alta de hojas, roca rojiza, meseta de tierra, agua azul intenso, rocas grises de mar, flores naranjas y azules, letrero de madera.
Las casas no son naturaleza: cada pueblo conserva las suyas.

## Estado

| Mapa | Estado |
|---|---|
| Villa Raíz, Rutas 101, 102 y 103, Pueblo Escaso | en la ROM con el estándar (`previews/mapa/estandar_en_rom.png`), 24 dic 2026 |
| Ciudad Petalia, Ruta 104 | en la ROM con el estándar (`petalia_en_rom.png`, `ruta104_en_rom.png`), 24 dic 2026 |

## Paleta (28 dic 2026)

Noom eligió los **verdes de la 13** («me gusta el 13 pero solo lo verde»): césped, hierba alta, árboles y matas en oliva. Roca, arena, tierra, agua, flores y edificios, como estaban.
El pintor (`nature_standard.py`) sigue dibujando con los verdes de antes; `world/nature_palette.py` los cambia al final, color a color (`nature_palette.json`), solo en los `.pal`.
Para un boceto nuevo, pasar la imagen por `pinta`/`cambia` de `nature_palette_chosen.py` y añadir el mapa a la lista `M` de `nature_palette.py`. Se probaron 16: `paletas_*.png` y `paletas2_*.png`.
También vio los mapas al estilo de Essentials (`nivel_essentials_*.png`) y prefirió dejar la distribución y los árboles como están.

Comprobar siempre con `nature_walk_test.py`: puertas, salidas y personas alcanzables, con hierba y sin ella. En el boceto de Pueblo Escaso el arco cerraba la entrada sur: bajo un arco se pasa, solo son sólidas las patas.
La orilla lateral y trasera del agua se pisa (de ahí se sale y se entra surfeando); la de frente, no. El camino manda sobre la hierba alta cuando se tocan.

**Ruta 102 con alturas** (24 dic 2026, pedido tras el push): `route102_heights.py`, hoja `previews/mapa/ruta102_alturas.png`, cuatro planos; **eligió la 1, en la ROM** (`ruta102_alturas_en_rom.png`). Se cruza siempre pisando hierba, como antes; la orilla (36-40,17) es firme para que no haya atajo. Las dos repisas de salto las sustituyen las escaleras.
