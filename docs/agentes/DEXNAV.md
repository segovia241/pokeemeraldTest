# DEXNAV · El DexNav de Tessera/Kuronia en la ROM (fases A y B)

Noom (28 dic 2026): «a otro agente que vaya revisando la dexnav de tessera/kuronia y la implemente».

**Objetivo.** Que el DexNav del juego (zona y búsqueda) se vea y se comporte como el de Tessera/Kuronia.

**Dónde mirar.**
- Tessera: `/home/claude/segovia241/tessera` (solo lectura). Busca `dexnav` en `addons/tessera_pokebw2` (escenas `.tscn`, guiones `.gd`) y su arte en `art/bw2/ui/`. No hace falta ejecutarla.
- La nuestra: `src/dexnav.c`, `include/dexnav.h`, `include/config/dexnav.h` (qué está activado), su entrada en el menú de pausa (`src/start_menu.c`, `src/kuronia_pause.c`) y el boceto viejo `previews/menu/dexnav_boceto.png` (anterior a la paleta de BW2).
- Piezas ya hechas que debes reusar y no copiar: `src/kuronia_gfx.c` (barra, teclas), y como ejemplo de pantalla rehecha con ventana completa dibujada por código, `src/kuronia_dex_pages.c`.

**Fase A (primero).** `docs/agentes/informes/DEXNAV.md` con una tabla pieza por pieza (qué muestra Tessera, qué muestra hoy el juego, qué cambia), y `tools/title_mock/dexnav_tessera_mock.py` → `previews/menu/dexnav_tessera_boceto.png` (hoja a 2×: la pantalla de zona con tierra, agua y ocultos; especie vista, capturada y no vista; el registro de un Pokémon; y la búsqueda sobre el mapa con su indicador). Commit de la fase A en tu rama antes de seguir.

**Fase B (después, en tu copia).** Arte (`tools/kuronia/dexnav_screen.py` → `graphics/kuronia/dexnav/`), código (reviste `src/dexnav.c` conservando su lógica, o `src/kuronia_dexnav.c` si la pantalla es nueva), textos en español e inglés, hoja real `previews/menu/dexnav_real.png` con una función propia añadida a `tools/kuronia/eventos/ui_fotos.py`. Idéntico al boceto. Prueba: abrir desde la pausa, mover el cursor por todas las casillas, registrar con R, buscar, salir con B, español e inglés, zona sin Pokémon.
