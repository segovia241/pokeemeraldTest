# Plan de despliegue con varios agentes

Borrador para que lo revise Noom (28 dic 2026). **Nada de esto está en marcha**: no se lanza ningún agente hasta que lo apruebe.
Amplía `COORDINACION.md` (que sigue valiendo) de dos agentes a un equipo con un integrador y un agente de QA.

## 1. Qué se busca

- Avanzar varias interfaces a la vez sin que dos agentes toquen el mismo archivo.
- Gastar los tokens en producir, no en releer: cada agente arranca en frío y solo lee lo que su encargo le señala.
- Que nada llegue a `expansion-test` sin que un agente de QA, que no escribió ese código, lo haya validado.

## 2. Papeles

| Papel | Quién | Qué hace | Qué no hace |
|---|---|---|---|
| Integrador | este agente (Agente 1) | Escribe los encargos, reparte, junta los bocetos para tu aprobación, une ramas, regenera lo compartido, mantiene `CLAUDE.md` e inventario | No rehace el trabajo de un paquete: lo devuelve a su dueño |
| Agente de paquete (varios) | uno por paquete de la tabla 3 | Boceto → (tu aprobación) → arte, código, capturas reales, notas | No toca archivos de otro paquete ni los compartidos de la tabla 5 |
| Agente de QA | uno, aparte | Compila la rama integrada, pasa las pruebas, recorre cada pantalla, compara con el boceto, revisa los dos idiomas | No corrige: abre un informe por fallo, con captura, para el dueño |
| Mapas | uno solo, como hoy | Lo de siempre (`PASOS_MAPA_NUEVO.md`) | Los mapas no se reparten |

## 3. Paquetes y reparto

Salen de `docs/inventario_ui.md` (lo que está «en boceto»). Cada paquete es dueño exclusivo de sus archivos.

| Id | Paquete | Archivos de los que es dueño | Depende de |
|---|---|---|---|
| P1 | Pokédex: cierre | `pokedex*.c`, `kuronia_pokedex.c`, `kuronia_dex_pages.c`, `kuronia_dex.c`, `dexnav.c`, `tools/kuronia/dex_*.py` | Tablas de especies de PokeAPI (tu permiso para descargarlas) |
| P2 | Evolución, huevo, guardería, recordar movimiento, subir de nivel | `evolution_scene.c`, `egg_hatch.c`, `daycare.c`, `move_relearner.c`, la parte de subir de nivel de `battle_script_commands.c` | — |
| P3 | Ventanas del mapa, cartel de zona, vender, PC del jugador | `money.c`, `coins.c`, `field_name_box.c`, `map_name_popup.c`, `menu_specialized.c`, `player_pc.c` | Que elijas número en `cartel_zona` |
| P4 | Ficha de entrenador, Hall de la Fama, pantallas de sistema | `trainer_card.c`, `hall_of_fame.c`, `clear_save_data_screen.c`, `save_failed_screen.c`, `reset_rtc_screen.c`, `diploma.c`, `credits.c` | — |
| P5 | Cajas del PC | `pokemon_storage_system.c`, `tools/kuronia/box_screen.py` | Que elijas forma (está en pausa) |
| P6 | Paleta de BW2 en las pantallas ya hechas | los `kuronia_*.c` existentes (pausa, mochila, equipo, resumen, opciones, nombres, tienda, reloj, inicial) y sus `*_screen.py` | Que P1 a P4 estén unidos: toca el aspecto común |
| P7 | PokéNav, correo y frases, intercambio | `pokenav*.c`, `match_call.c`, `mail.c`, `easy_chat.c`, `trade.c` | — |
| P8 | Bayas, Pokécubos, concursos, base secreta, casino, Frente, conexión, minijuegos | los de sus filas del inventario | Baja prioridad: no hacen avanzar la historia |

**Oleadas.** 1: P1, P2, P3, P4 a la vez, más QA. 2: P6 (cuando la 1 esté unida) y P5 (cuando elijas forma). 3: P7 y P8.

**Cuántos a la vez.** El espacio de trabajo tiene dos núcleos: compilar tarda de 1 a 3 minutos y las pruebas, 3. Con más de tres agentes
compilando a la vez se pisan y cada uno espera. Propuesta: **tres de paquete más el de QA**; el cuarto paquete entra cuando uno termina.

## 4. Cómo se ahorran tokens

Cada agente nuevo no sabe nada de esta conversación. Lo caro es que vuelva a leerlo todo. Reglas:

1. **Un encargo por agente** en `docs/agentes/<id>.md`, de una página: objetivo, archivos propios, funciones que debe leer (con nombre, no
   «lee el archivo»), boceto que debe igualar, lista de aceptación y a quién avisa. Es lo único que lee entero.
2. **Reglas mínimas** en `docs/agentes/REGLAS.md` (media página, sacada de `CLAUDE.md`): Noom, español, boceto antes de ROM, idéntico al
   boceto, push solo con orden, persistencia de estilo, textos por idioma. `CLAUDE.md` entero no se lee: se busca en él.
3. **Buscar, no leer.** Archivos de miles de líneas (`pokedex.c`, `party_menu.c`…) se consultan con búsquedas y tramos, nunca enteros.
4. **Piezas comunes, no copias.** Placas, marcos de seis lados, barra, teclas, pestañas y texto ajustado salen de `kuronia_gfx.c`.
   Antes de la oleada 1 el integrador pasa ahí las que hoy viven en `kuronia_dex_pages.c`, para que nadie las reescriba.
5. **Capturas con medida.** Una hoja por pantalla terminada con `ui_fotos.py`; nada de capturar cada intento. Las imágenes son lo más caro de leer.
6. **Aprobaciones en lote.** Los agentes no te escriben: entregan bocetos al integrador, que te manda una sola hoja numerada por oleada.
7. **Informe corto al terminar**: qué archivo mirar, qué se probó, qué no, hash. Sin relatar pasos.

## 5. Ramas y archivos compartidos

- Cada agente trabaja en su copia y en su rama `ag/<id>` (por ejemplo `ag/p2`). Solo commitea ahí. Sin `push --force` ni `rebase`.
- El integrador une en `integracion`; el agente de QA valida esa rama; solo lo validado pasa a `expansion-test`. `master` sigue moviéndose solo cuando tú lo pidas.

| Archivo compartido | Regla |
|---|---|
| `translations/es.txt` | Cada paquete añade al final un bloque propio entre `# --- <id>` y `# --- fin <id>`. No se reordena |
| `data/translations/tables.inc` | Solo lo regenera el integrador al unir |
| `src/kuronia_gfx.c`, `include/kuronia_gfx.h` | Solo el integrador. Un agente que necesite una pieza nueva la pide en su informe |
| `CLAUDE.md`, `docs/inventario_ui.md`, `COORDINACION.md` | Solo el integrador, con las notas de cada informe |
| `include/global.h`, flags, variables, `include/config/*.h` | Nadie sin avisarte antes |
| `previews/menu/` | Cada paquete, solo archivos con el nombre de sus hojas |

## 6. Flujo de un paquete

1. Lee su encargo y las reglas mínimas. Busca la pantalla en el juego y en Tessera.
2. Boceto en `previews/menu/<hoja>_boceto.png` con la paleta de BW2 → al integrador → **tu aprobación** (regla 2 de `CLAUDE.md`).
3. Arte (`tools/kuronia/<pantalla>_screen.py`), código (`src/kuronia_<pantalla>.c` o revestir el original), textos en los dos idiomas.
4. Compila, pasa `probar.py`, saca la hoja real y **revisa cada captura parte por parte**: colores, cuadres de texto y posiciones.
5. Commit en su rama e informe. El integrador une; QA valida.

## 7. Qué valida el agente de QA

Por cada pantalla unida, contra su boceto aprobado:

- [ ] Compila sin avisos y `probar.py` da 244 de 244.
- [ ] Se entra y se sale por todos los caminos (A, B, START, SELECT, cruceta, L y R) sin pantallas negras ni sprites que queden colgados.
- [ ] La captura real coincide con el boceto: posiciones, colores, placas, texto sin cortar ni montarse.
- [ ] Estados raros: vacío, lleno, no visto, nombre largo, texto más largo en español.
- [ ] Español e inglés, según el idioma de Opciones.
- [ ] Barra común, B a la derecha, menús con el botón hexagonal (lista de `CLAUDE.md`).
- [ ] Las pantallas vecinas siguen bien: entrar desde ella y volver a ella.
- [ ] Sin archivos fuera de la zona del paquete en el commit.

Entrega `docs/agentes/qa/<fecha>.md`: una fila por pantalla (bien, o fallo con captura y pasos). Un fallo vuelve a su dueño; QA no lo arregla.
La primera pasada de QA sería sobre lo de hoy: la Pokédex completa.

## 8. Riesgos que veo

- **Estilo que se separa.** Varios agentes dibujando a la vez tienden a divergir. Lo frenan las piezas comunes (punto 4.4) y la revisión de QA contra el boceto.
- **Aprobaciones.** Con tres paquetes en boceto a la vez recibirás hojas más seguido. Van en lote, pero el ritmo lo marcas tú.
- **Memoria de vídeo y paletas.** Cada pantalla reparte paletas y tiles a su manera; un agente nuevo puede pisar una capa. El encargo de cada paquete dirá qué capas y paletas usa la pantalla original.
- **Pruebas lentas.** Tres minutos por pasada: los agentes las corren una vez al terminar, no tras cada cambio.

## 9. Lo que necesito que decidas

1. ¿Tres agentes de paquete más QA, o otro número?
2. ¿La oleada 1 es P1, P2, P3 y P4, o cambias el orden?
3. ¿Permiso para descargar de PokeAPI las tablas de especies (categoría y descripción en español)? Sin ellas la ficha sigue con esos dos textos en inglés.
4. ¿Las aprobaciones de bocetos en una hoja por oleada, o paquete por paquete?
