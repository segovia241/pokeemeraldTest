# Dos agentes en el mismo repositorio

Reglas para que no choquen. Se leen **antes de tocar nada**, y no sustituyen a `CLAUDE.md`: sus reglas siguen valiendo para los dos.

## Quién hace qué

| Agente | Rama | Zona | Tarea actual |
|---|---|---|---|
| Agente 1 (el que ya venía trabajando) | `expansion-test` | Mapas (confirmado por Noom, 24 dic 2026) | Pueblo Escaso sin tienda. A petición directa de Noom (28 dic): PS y gritos en `party_menu.c`, combate (fondos, Poké Balls, botón R, habilidad, cajas y cartas de objetivo de dobles en `battle_interface.c`, `battle_controller_player.c`, `battle_gfx_sfx_util.c`, `battle_main.c`, `kuronia_battle_targets.c`) y cuadro de diálogo: ya en la ROM. Mapa de región nuevo (`kuronia_region_map.c`, ganchos en `region_map.c`, `field_region_map.c` y `pokedex_area_screen.c`). Lista de la Pokédex nueva (`kuronia_pokedex.c`, ganchos en `pokedex.c` y `pokedex_plus_hgss.c`). Agente 2: unir `expansion-test` antes de tocar esos archivos Páginas de la ficha, búsqueda y registro nuevo de la Pokédex (`kuronia_dex_pages.c`; ganchos en `pokedex.c`, `pokedex_plus_hgss.c`, `pokedex_cry_screen.c`, `pokedex_area_screen.c`): en la ROM. |
| Agente 2 | `agente-2` | Interfaces y combate | Interfaces de la historia: siguen evolución y Pokédex |

Las zonas las reparte Noom. Mientras un agente no tenga zona, no toca la ROM. Cada uno edita **solo su fila**.

## Zonas

**Mapas**: `data/maps/`, `data/layouts/`, `data/tilesets/`, `src/data/tilesets/`, `src/tileset_anims.c`, `include/tilesets.h`,
`include/tileset_anims.h`, `src/data/*_doors.h`, `src/data/object_events/`, `src/data/heal_locations.json`,
`tools/kuronia/tilesets/`, `tools/kuronia/eventos/`, `tools/kuronia/textos.py`, `tools/kuronia/textos_pueblos_es.txt`,
`previews/mapa/`, `GUIA_MAPEO.md`, `PASOS_MAPA_NUEVO.md`.

**Interfaces y combate**: `src/kuronia_*.c` y sus cabeceras, `src/data/kuronia_*.h`, `graphics/kuronia/`, los archivos originales
de cada pantalla (`party_menu.c`, `pokemon_storage_system.c`, `start_menu.c`, `menu.c`, `text_window.c`, `battle_interface.c`,
`battle_bg.c`, `battle_controller_player.c`…), `tools/kuronia/*_screen.py`, `battle_ui.py`, `dialog_box.py`, `type_chips.py`,
`tools/title_mock/`, `previews/menu/`, `previews/batalla/`, `translations/dex_es.tsv`.

**Los mapas no se reparten entre dos.** Los mapas vecinos comparten paletas, tiles y metatiles en archivos binarios, y los guiones
`*_write.py` reescriben también al vecino: git no puede unir eso y se perdería el trabajo de uno.

Lo que no está en ninguna zona se pregunta a Noom antes de tocarlo.

## Archivos compartidos

| Archivo | Regla |
|---|---|
| `translations/es.txt` | Mapas escribe solo entre las marcas de `textos.py`; Interfaces, solo fuera de ellas. No reordenar ni reformatear |
| `data/translations/tables.inc` | Se genera. Nunca se une a mano: tras unir `es.txt`, `python3 tools/kuronia/translations.py` |
| `src/overworld.c`, `src/new_game.c`, `src/field_specials.c`, `data/scripts/kuronia_test.inc` | Cambios pequeños, en un commit aparte que solo toque eso |
| `include/global.h` (partida guardada), flags, variables y specials | Avisar a Noom antes: dos cambios a la vez pueden romper las partidas aunque git los una bien |
| `include/config/*.h` | Los interruptores de prueba (`KURONIA_BATTLE_TEST`) no se commitean activados |
| `CLAUDE.md` | Cada uno cambia solo lo de su zona. Las reglas de Noom, solo si él lo pide |
| Partidas de prueba (`*.sav`) | No se sobrescriben: se añade otra con nombre nuevo |

## Si hace falta algo de la zona del otro

No editarlo. Decírselo a Noom con el archivo, la función y el cambio exacto, para que se lo pase al otro agente.

## Ramas

1. Cada agente commitea y pushea **solo en su rama**. Nunca en la del otro, ni en `master`.
   - **`master` se actualiza solo cuando Noom lo pide** (lo pidió el 28 dic 2026: «actualiza main también»), y solo como avance directo de la rama ya pusheada
     (`git push origin <commit>:master`, sin forzar). El repositorio no tiene rama `main`: la principal es `master`. Después, el otro agente une `master` en su rama.
2. Push solo cuando Noom lo pide (regla 4 de `CLAUDE.md`). Lo que no está pusheado, el otro no lo ve.
3. Prohibido `push --force`, y también `rebase` o `commit --amend` sobre commits ya pusheados.
4. Cada agente trabaja en su propio clon. Si comparten máquina, también con carpetas propias en `/tmp`.
5. `git add` con rutas concretas, no `git add -A`.

## Ponerse al día y unir

- Al empezar cada tarea y antes de cada push: `git fetch origin` y unir la rama del otro con `git merge` (sin rebase).
- Si el clon es superficial, antes de unir: `git fetch --unshallow origin`.
- Conflicto en la zona del otro: vale **su** versión. En la propia, la propia. En un compartido se conservan los dos cambios.
- Conflicto en un binario (`.bin`, `.png`): no elegir a ciegas. Parar y decírselo a Noom.
- Tras unir: regenerar `tables.inc`, `make -j3` y las pruebas de `probar.py`. No se pushea una unión que no compila.
- `agente-2` entra en `expansion-test` solo cuando Noom lo pide, y lo hace un solo agente, el que él diga.
