# Segunda oleada (28 dic 2026): reglas para cada agente

Lee primero `docs/agentes/REGLAS.md` (puntos 1 a 8). Lo que cambia en esta oleada:

## Tu copia
1. Trabaja **solo** en una copia propia, nunca en `/home/claude/pokeemeraldTest`:
   `cp -a /home/claude/pokeemeraldTest /home/claude/ag-<id> && cd /home/claude/ag-<id> && git checkout -b ag/<id>`
   (la copia trae lo ya compilado: `make -j2` solo rehace lo que toques; no uses más de `-j2`, hay otros agentes compilando).
2. Commits **en tu rama**, a menudo, con `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "..."` (inglés) y
   `git add` con rutas concretas. **Nunca** `git push`, ni rebase, ni tocar otras ramas.
3. **No commitees** `data/translations/tables.inc` (se genera; lo rehace el integrador) ni `pokeemerald.gba`.

## Archivos con dueño (para que las ramas se puedan unir)
- `include/global.h` (datos guardados) y `src/new_game.c`: solo el agente **DESAFIO**. Si necesitas guardar algo, usa banderas y variables
  libres (`FLAG_UNUSED_*`, `VAR_UNUSED_*` de `include/constants/`) y apúntalas en tu informe.
- `src/evolution_scene.c`, `src/kuronia_evolution.c`, `src/trade.c`: solo **INTERCAMBIO**.
- `src/pokemon_storage_system.c`: solo **CAJAS**. `src/dexnav.c`: solo **DEXNAV**. `src/kuronia_gender.c`, `src/kuronia_lang.c`: **GENERO** e **IDIOMA**.
- `src/party_menu.c`, `src/start_menu.c`, `src/kuronia_pause.c`, `src/overworld.c`, `translations/es.txt`: compartidos. Cambios mínimos,
  agrupados en un bloque, y en `es.txt` añade tus entradas juntas al final con un comentario de una línea encima no hace falta: solo júntalas.
- `CLAUDE.md`, `PLAN_AGENTES.md`, `COORDINACION.md`, `docs/inventario_ui.md`: no los toques; di en tu informe qué fila habría que poner.

## Cómo se prueba (no a mano)
- `python3 tools/kuronia/eventos/probar.py [nombre]`: pruebas sin ventana (lee su `LEEME.md`). Añade una prueba para lo que hagas.
- `python3 tools/kuronia/eventos/ui_fotos.py <nombre>`: abre una pantalla en la ROM y deja `previews/menu/<nombre>_real.png`. Añade tu función.
- Teclas del emulador: A=1 B=2 SELECT=4 START=8 derecha=16 izquierda=32 arriba=64 abajo=128, gatillo R=256, gatillo L=512.
- **Mira cada captura parte por parte**: colores mal puestos, textos que no caben, cosas descuadradas. Corrige antes de entregar.
- El juego afirma (`assert`) si pides un sprite y no queda ninguno libre (64 en total): cuenta los tuyos.

## Boceto y ROM
- Arreglos de fallos: directo a la ROM.
- Interfaz nueva con boceto ya aprobado por Noom: a la ROM, idéntica al boceto.
- Interfaz nueva sin boceto aprobado: haz la hoja (`tools/title_mock/<algo>.py` → `previews/menu/<hoja>_boceto.png`, con `ui_kit.py`), commitea, y
  **solo sigue a la ROM si tu encargo lo dice**. Si no, para ahí.
- Fondo de pantallas nuevas de menú: el celeste que eligió Noom (`FONDO = 'celeste'` en `tools/title_mock/challenge_mock.py`), no el rojo de la Pokédex.
- Mensajes: la banda del mapa (`src/kuronia_dialog.c`; ejemplos en `party_menu.c` `PrintMessage` y `kuronia_evolution.c` `LoadBand`).

## Entrega
`docs/agentes/informes/<id>.md` en tu rama (máximo 25 líneas): `Tarea`, `Rama y último commit`, `Mirar` (hojas y capturas), `Hecho`,
`Probado` (con qué prueba), `Sin probar`, `Archivos compartidos tocados`, `Decisiones que necesita Noom` (numeradas, con tu recomendación).
Tu respuesta final al integrador: ese mismo informe, nada más.
