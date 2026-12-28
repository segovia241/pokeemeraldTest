# Plan de despliegue con varios agentes

Segunda versión para que la revise Noom (28 dic 2026): añade las tareas concretas (sección 10), cuándo se da una por terminada y el formato del informe (sección 11). **Nada de esto está en marcha**: no se lanza ningún agente hasta que lo apruebe.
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
| P1 | Pokédex: cierre | `pokedex*.c`, `kuronia_pokedex.c`, `kuronia_dex_pages.c`, `kuronia_dex.c`, `dexnav.c`, `tools/kuronia/dex_*.py` | — (las tablas de especies de PokeAPI ya están: `translations/dex_es.tsv`) |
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
2. Boceto en `previews/menu/<hoja>_boceto.png` → al integrador → **tu aprobación** (regla 2 de `CLAUDE.md`). El aspecto por defecto es la paleta de BW2; cuando la pantalla viene de otro juego y tú pides su aspecto (el entreno base usa el de la 3DS), el encargo lo dice y el agente mira la referencia antes de dibujar.
3. Arte (`tools/kuronia/<pantalla>_screen.py`), código (`src/kuronia_<pantalla>.c` o revestir el original), textos en los dos idiomas.
4. Compila, pasa `probar.py`, saca la hoja real y **revisa cada captura parte por parte**: colores, cuadres de texto y posiciones.
5. Commit en su rama e informe. El integrador une; QA valida.

## 7. Qué valida el agente de QA

Por cada pantalla unida, contra su boceto aprobado:

- [ ] Compila sin avisos y `probar.py` da todas bien (hoy 245). Un fallo que no se repite al correr esa prueba sola se anota como inestable, no como fallo del paquete (pasa a veces con los combates, que tiran dados).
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
2. ¿La oleada 1 son las tareas marcadas «1» en la sección 10, o cambias algo?
3. ¿Las aprobaciones de bocetos en una hoja por oleada, o paquete por paquete?
4. ¿El agente de QA empieza ya con Q1 y Q2 (Pokédex y entreno base), antes de lanzar los paquetes?

(Resuelto: el permiso de PokeAPI lo diste el 28 dic; categoría y descripción de cada especie ya salen en español.)

## 10. Tareas que se reparten

Cada tarea tiene **dos fases que son dos encargos distintos**, porque entre ellas está tu aprobación: **A** = boceto (termina al entregar la hoja),
**B** = ROM (empieza cuando apruebas; termina con capturas reales e informe). Un agente de fase A no espera: entrega y acaba. Así no hay
agentes parados gastando.
Tamaño: **S** una sesión corta, **M** una sesión, **L** más de una (se parte si hace falta). «Boceto» dice si la hoja ya existe en `previews/menu/`.

### 10.0 Antes de lanzar a nadie (integrador)

| Id | Tarea | Tamaño |
|---|---|---|
| I1 | Pasar a `kuronia_gfx.c` las piezas que hoy viven en `kuronia_dex_pages.c`: placa inclinada, marco de seis lados, texto ajustado, barra, cabecera, arco; y la paleta de BW2 como tabla común | M |
| I2 | `docs/agentes/REGLAS.md` (media página) y un encargo por tarea de la oleada 1 en `docs/agentes/<id>.md` | M |
| I3 | Rama `integracion`, marcas de bloque en `translations/es.txt`, y que `ui_fotos.py` admita una función por paquete en archivo aparte (`tools/kuronia/eventos/fotos_<id>.py`) para que nadie edite el mismo | S |
| I4 | Receta de pruebas: partida con captura a un paso (para el registro nuevo, la evolución y el huevo) y con Pokédex nacional | S |
| I5 | Unir, regenerar `tables.inc`, actualizar `CLAUDE.md` e inventario tras cada paquete validado | S por paquete |

### 10.1 P1 · Pokédex: cierre (dueño de `pokedex*.c`, `kuronia_pokedex.c`, `kuronia_dex_pages.c`, `kuronia_dex.c`, `dexnav.c`)

| Id | Tarea | Boceto | Tamaño | Oleada |
|---|---|---|---|---|
| P1.1 | Registro nuevo tras capturar: probarlo de verdad con la receta I4 y corregir lo que salga | aprobado | S | 1 |
| P1.2 | Pokédex nacional: lista, búsqueda y fichas con más de 386; nombres de más de diez letras | aprobado | S | 1 |
| P1.3 | Otras formas (regionales, megas): nombre de la forma, categoría y descripción en español | aprobado | M | 1 |
| P1.4 | EVOL.: evoluciones por objeto, intercambio, hora y amistad, con su texto en la barra en los dos idiomas | aprobado | S | 1 |
| P1.5 | Lista: que las placas se muevan con las filas (hoy solo se mueven letras e iconos). **Necesita tu sí**: es un cambio que no pediste | — | M | 2 |
| P1.6 | DexNav: zona y búsqueda | existe (`dexnav`) | M | 2 |

### 10.2 P2 · Evolución, huevo, guardería, recordar movimiento, subir de nivel

| Id | Tarea | Boceto | Tamaño | Oleada |
|---|---|---|---|---|
| P2.1 | Escena de evolución (y la cancelación con B) | existe (`evolucion`) | M | 1 |
| P2.2 | Eclosión del huevo | existe (`huevo_guarderia`) | S | 1 |
| P2.3 | Ventanas de la guardería | existe (`huevo_guarderia`) | S | 1 |
| P2.4 | Recordar movimiento | existe (`recordar_mov`) | M | 1 |
| P2.5 | Subir de nivel en combate: ventana de stats y movimiento nuevo | existe (`combate_mas`) | M | 2 (toca combate: se coordina con lo ya hecho) |

### 10.3 P3 · Ventanas del mapa, cartel de zona, vender, PC del jugador

| Id | Tarea | Boceto | Tamaño | Oleada |
|---|---|---|---|---|
| P3.1 | Dinero, fichas y puntos | existe (`ventanas_mapa`) | S | 1 |
| P3.2 | Nombre de quien habla | existe (`ventanas_mapa`) | S | 1 |
| P3.3 | Cartel de zona. **Falta que elijas número** en `cartel_zona` | existe | S | 1, cuando elijas |
| P3.4 | Vender (hoy es la mochila) | existe (`tienda_mas`) | M | 1 |
| P3.5 | PC del jugador: objetos y correo | existe (`pc_jugador`) | M | 2 |
| P3.6 | Listas largas, Safari, Repelente, planta de bayas | existe (`ventanas_mapa`) | M | 2 |

### 10.4 P4 · Ficha de entrenador, Hall de la Fama, sistema

| Id | Tarea | Boceto | Tamaño | Oleada |
|---|---|---|---|---|
| P4.1 | Ficha de entrenador: anverso y reverso | existe (`ficha`) | M | 1 |
| P4.2 | Hall de la Fama | existe (`hall_fama`) | M | 1 |
| P4.3 | Borrar partida, fallo al guardar, poner el reloj | existe (`sistema`) | S | 2 |
| P4.4 | Diploma y créditos (con los créditos que faltan: Mastered Realm, Pocram, los sacos) | existe (`sistema`) | M | 2 |

### 10.5 Agente de QA (no escribe código de pantallas)

| Id | Tarea | Tamaño | Cuándo |
|---|---|---|---|
| Q1 | Guion de recorrido: un archivo `tools/kuronia/eventos/qa.py` que abre cada pantalla hecha en los dos idiomas y deja una hoja por pantalla | M | antes de la oleada 1 |
| Q2 | Primera pasada sobre lo de hoy: Pokédex completa y entreno base, contra sus bocetos y con la lista de la sección 7 | M | antes de la oleada 1 |
| Q3 | Validar cada paquete que el integrador une en `integracion` | S por paquete | durante cada oleada |
| Q4 | Regresión: volver a pasar Q1 entero tras cada unión y comparar las hojas con las anteriores (aviso si una pantalla ya dada por buena cambió) | S por unión | durante cada oleada |

### 10.6 Lo que no se reparte todavía

- **Entreno base** (hecho hoy, `kuronia_training.c`): queda fuera de los paquetes; lo que falte (minijuego de balones, sacos de mejora) solo si lo pides.
- **P5 cajas del PC**: en pausa hasta que elijas forma. **P6 paleta de BW2 en las pantallas hechas**: tras la oleada 1. **P7 y P8**: oleada 3.
- **Mapas**: un solo agente, como hoy.

### 10.7 Reparto propuesto de la oleada 1

| Agente | Fase A (bocetos que faltan o hay que rehacer con la paleta de BW2) | Fase B (ROM) |
|---|---|---|
| A · Pokédex | — (todo aprobado) | P1.1 → P1.2 → P1.4 → P1.3 |
| B · Evolución | repasar `evolucion`, `huevo_guarderia`, `recordar_mov` con la paleta de BW2 en una hoja | P2.1 → P2.2 → P2.3 → P2.4 |
| C · Mapa y ficha | repasar `ventanas_mapa`, `tienda_mas`, `ficha`, `hall_fama` en una hoja | P3.1 → P3.2 → P3.4 → P4.1 → P4.2 (P3.3 cuando elijas) |
| QA | — | Q1 → Q2, luego Q3 y Q4 según se una |

Los bocetos «existen» pero son anteriores a la paleta de BW2 y a las piezas de la Pokédex: por eso B y C empiezan con una fase A corta de repaso,
que te llega en **una sola hoja numerada** para aprobar o corregir.

## 11. Cuándo está terminada una tarea, y qué se informa

Terminada cuando: compila; `probar.py` todo bien; hoja real en `previews/menu/<hoja>_real.png` revisada parte por parte contra el boceto;
español e inglés; textos largos caben; commit en su rama solo con archivos propios; informe entregado.

Informe (como máximo quince líneas, en `docs/agentes/informes/<id>.md`):

```
Tarea: P2.1  ·  Rama: ag/p2  ·  Hash: xxxxxxxx
Mirar: previews/menu/evolucion_real.png
Probado: ...
Sin probar: ...
Distinto del boceto: ... (y por qué)
Pido al integrador: (pieza común, texto compartido, nada)
```

## 12. Tareas que pidió Noom el 28 dic (13:43) y a quién van

«Empieza a repartir tareas». Van primero que la oleada 1 de la sección 10. Los agentes trabajan en **fase A** (investigar y bocetar, sin tocar
la ROM ni commitear); la fase B de cada una empieza cuando apruebes su hoja. Reglas: `docs/agentes/REGLAS.md`; encargos: `docs/agentes/T*.md`.

| Id | Tarea | Quién | Estado |
|---|---|---|---|
| T1 | Sistema de sacos | integrador | en la ROM: sacos de stat, Reinicio, Relax y los tres de fichas. Una partida nueva los borra. Falta: sacos ocultos en los mapas |
| T2 | Teclado de motes fiel al de Tessera | agente A | fase A entregada; Noom: «tú elige» → se eligieron las recomendaciones del agente. fase B lanzada en su copia (`/home/claude/wt-t2`, rama `ag/t2`) y **detenida por Noom** a medias, sin commitear; no relanzada |
| T3 | Verificar las demás mecánicas en la pantalla de ataques (como la megaevolución) | agente B | hoja rehecha sobre la captura real (placas a la altura de la ROM). Noom: todas las mecánicas activas → `docs/mecanicas.md` dice cómo apagar cada una por tramos de historia y trae el plan de la fase B. Espera su aprobación de la hoja |
| T4 | Repartir esfuerzo con fichas | integrador | **en la ROM** (SELECT en el entreno; 1 ficha por 4 puntos, «Libres» a 0 para aceptar) |
| T5 | Nivel máximo en modo desafío | agente C | segunda versión con las correcciones de Noom: tres modos, tope por eventos de la historia, caja «Caídos», cuatro maneras de «Derrotado»/«Huyó» para elegir y la acción «Nivelar» de la pausa. Espera sus decisiones |
| T6 | Modos desafío: Nuzlocke y Randomlocke (investigar reglas) | agente C | igual |
| T7 | Pantalla de rutas: primer Pokémon de cada ruta capturado, derrotado o pendiente | agente C | igual |
| DEXNAV | DexNav de Tessera/Kuronia en la ROM | agente D, en su copia (`/home/claude/wt-dexnav`, rama `ag/dexnav`) | detenido por Noom antes de entregar; no relanzado |
| NIVELAR | Acción «Nivelar» de la pausa (aprobada por Noom) | integrador | **en la ROM**; el tope lo fija `VAR_KURONIA_LEVEL_CAP`. Fondos de las pantallas de desafío: un solo ajuste (`FONDO` en `challenge_mock.py`), hoja `desafio_fondos_boceto.png` para elegir |
| Q | QA de lo integrado (Pokédex y entreno) | agente de QA | se lanza cuando T4 esté en la ROM, para validar todo el entreno de una vez |
