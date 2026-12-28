# Mapas de región con el estilo de HeartGold y SoulSilver

`hgss_map.py` arma el mapa de una región (240×160, la pantalla del juego) a partir de tres archivos pequeños. Sirve para Hoenn y para cualquier
región nueva. Por ahora produce la imagen; llevarla a la ROM es un paso aparte (ver «Límites»).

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
   | `p` | lugar pequeño: cueva, torre, isla (punto verde) |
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

## Límites

- La capa del mapa en la ROM admite **256 tiles distintos** y Hoenn con este estilo da unos 330: para llevarlo al juego hay que pasar el mapa a una
  capa normal (hasta 1024 tiles) y rehacer o quitar el zoom del PokéNav. Los colores caben (unos 32 de 48).
- La rejilla es la del juego: si la región nueva también cambia la rejilla en la ROM, hay que escribir su `region_map_layout`.

## Créditos

Piezas: hoja de HeartGold y SoulSilver sacada por **Mastered Realm** (`hgss_world_map_sheet.png`). Forma de armar caminos y capas: guía sacada por
**Pocram** (`hgss_mapmaking_guide.png`). `hoenn_guide_240.png` y `hoenn_guide_large.png` son los mapas de Hoenn que Noom dio como guía.
