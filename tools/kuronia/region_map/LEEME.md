# Mapas de región con el estilo de HeartGold y SoulSilver

`hgss_map.py` arma el mapa de una región (240×160, la pantalla del juego) a partir de unos archivos pequeños, y con `--rom` deja lo que la pantalla
de mapa del juego (`src/kuronia_region_map.c`) necesita. Sirve para Hoenn y para cualquier región nueva.

## Hacer el mapa de una región nueva

1. `python3 tools/kuronia/region_map/hgss_map.py --new <nombre>` crea `regions/<nombre>/` con los tres archivos vacíos.
2. **`terrain.png`** (240×160): pintar el terreno con cuatro colores planos, sin bordes ni sombras. El guion añade la costa, los acantilados y los
   tonos de montaña.

   | Qué | Color |
   |---|---|
   | mar | 81, 186, 218 |
   | tierra | 98, 195, 146 |
   | tierra alta | 81, 178, 130 |
   | montaña | 220, 162, 114 |

3. **`grid.txt`**: la rejilla del juego, 15 filas de 28 signos. Cada signo es una casilla de 8×8 px; la primera está en el píxel (8, 16).

   | Signo | Qué es |
   |---|---|
   | `.` | nada |
   | `r` | ruta de tierra (camino blanco) |
   | `w` | ruta de mar (agua accesible, azul) |
   | `R`, `W` | la misma ruta con un punto verde encima: un lugar de interés que está en esa ruta (el punto no es la ruta) |
| `p` | lugar de interés fuera de los caminos: cueva, torre, isla (punto verde) |
   | `P` | lugar ancho: Zona Safari y parecidos (bloque verde) |
   | otra letra o número | una ciudad o pueblo; las casillas con el mismo signo que se tocan son una sola ciudad |

   Los caminos se unen solos: todas las casillas de ruta vecinas forman una sola figura con borde oscuro de 2 px y esquinas redondeadas, y llegan
   hasta el borde de la ciudad.
4. **`objects.txt`**: adornos, una línea cada uno: `pieza x y` (el centro, en píxeles). Piezas: `tree1 tree2 tree3 hill_small hill hill_big autumn1
   autumn2 autumn3 whirl well cave mountain mountain_big`.
5. `python3 tools/kuronia/region_map/hgss_map.py <nombre>` escribe `map.png` y `map_x3.png` (ampliado) y dice cuántos tiles y colores usa.
   Con `--fly A,B` deja en gris las ciudades de esos signos, como se verían en Vuelo sin haberlas visitado.

## Hoenn

`regions/hoenn/` se generó una vez con `hoenn_from_game.py` a partir del mapa del propio juego (silueta, zonas altas, rejilla). Desde ahí se edita a
mano; volver a correr ese guion pisa los cambios. Los adornos están puestos a ojo.

## En el juego

`python3 tools/kuronia/region_map/hgss_map.py <nombre> --rom` escribe `graphics/kuronia/region_map/<nombre>/` y `src/data/kuronia_region_map_<nombre>.h`:

- **El fondo**, la imagen completa (terreno y adornos) cortada en tiles de 256 colores: hasta 512 tiles y 96 colores.
- **Los caminos**, una capa aparte de tiles de 16 colores con las rutas y los lugares de interés (puntos y bloques verdes). Se arman igual para toda región.
- **Las ciudades**, una lista (casilla, forma, lugar y bandera de «visitado») que sale de `grid.txt` y `names.txt`; el juego las dibuja como sprites,
  rojas, o grises en Vuelo si aún no se visitaron. Formas: una casilla, dos a lo ancho o dos a lo alto.

`names.txt`: una línea por ciudad, `signo MAPSEC BANDERA` (sin `MAPSEC_`).

La pantalla nueva sirve al mapa normal (mapas de pared, objeto Mapa) y al de Vuelo. Las pantallas originales (`region_map.c`, `field_region_map.c`)
siguen como estaban: llaman a la nueva solo si la región tiene mapa de este tipo (`KuroniaRegionMap_Has()`), y siguen sirviendo a las demás
regiones, al PokéNav y a la Pokédex. De `region_map.c` se usa la rejilla, el cursor y el icono del jugador.

**Para una región nueva en el juego** falta además: incluir su cabecera en `src/kuronia_region_map.c` y elegirla por región (hoy solo está Hoenn),
y su rejilla y nombres en `src/data/region_map/`.

## Créditos

Piezas: hoja de HeartGold y SoulSilver sacada por **Mastered Realm** (`hgss_world_map_sheet.png`). Forma de armar caminos y capas: guía sacada por
**Pocram** (`hgss_mapmaking_guide.png`). `hoenn_guide_240.png` y `hoenn_guide_large.png` son los mapas de Hoenn que Noom dio como guía.

## La Pokédex

`--rom` deja también `dex.png`, `dex.bin` y `dex.pal`: el mapa entero (fondo, caminos, lugares y pueblos) en una sola capa de 256 colores, porque la
página ÁREA de la Pokédex solo tiene una capa para el mapa. Límites: 448 tiles distintos y 48 colores (Hoenn: 333 y 31). La página oscurece todo menos
donde vive la especie; el código está al final de `src/kuronia_region_map.c` (`KuroniaRegionMap_Dex*`) y lo llama `src/pokedex_area_screen.c`.
