Tarea: PRODIGIOSO (Intercambio Prodigioso y Regalo Misterioso; investigar, proponer y bocetar, sin tocar la ROM)
Rama y último commit: `ag/prodigioso` en `/home/claude/ag-prodigioso` (el hash va en la respuesta al integrador). Sin push.
Mirar: `previews/menu/prodigioso_regalo_boceto.png` (15 paneles a 2×: P1–P7 prodigioso, R1–R7 regalo), `docs/prodigioso.md`, guion `tools/title_mock/wonder_mock.py`.
Hecho:
- Prodigioso: es un intercambio con personaje cuyo Pokémon se fabrica al momento; reutiliza `DoInGameTradeScene` y por tanto la animación de INTERCAMBIO. Propuesta con números: mostrador en el Centro, 3 al día (banderas diarias libres), desde la medalla 1, mismo nivel que el enviado y nunca sobre `VAR_KURONIA_LEVEL_CAP`, sin legendarios, válido a ese nivel, fuerza ≤ 330 + 35 × medallas, variocolor 1/512, compañero con nombre y ciudad de listas. Cerrado en Nuzlocke y Randomlocke.
- Regalo: el de Esmeralda está entero pero inalcanzable (nuestro menú principal solo pasa tres opciones; la bandera que lo activa solo la pone un cuestionario que ya no está en ningún mapa de Hoenn; el repartidor vivía en el 2.º piso, que no tenemos). Sí sirven `special EnterCode` / `GetCodeFeedback` de la expansión y nuestro teclado, que ya atiende la plantilla de código (11 letras, «Escribe el código:», repartidor en el estandarte). Propuesta: tabla de regalos en la ROM con tres orígenes (historia, fecha, código), repartidor en el Centro, un bit por regalo (32 banderas libres), y regala objetos, Pokémon, sacos y fichas (`KuroniaTraining_GiveBag`).
Probado: el guion corre sin avisos de texto que no cabe; hoja revisada panel a panel (corregidos textos solapados, banda sobre la barra, nombre en la captura del menú principal).
Sin probar: nada compilado ni en la ROM. Sin referencia: P3 y P4 (no hallé capturas del prodigioso de ROZA; Bulbapedia no describe pantallas ni animación, esa parte va «de memoria» y marcada). No hallé ninguna rama de pokeemerald-expansion con prodigioso hecho.
Archivos compartidos tocados: ninguno. Habría que: (a) INTERCAMBIO, unas seis líneas en `src/trade.c` para que con el índice 0xFF el nombre y el mote salgan de `gParties[B_TRAINER_OPPONENT_A][0]` y no de `sIngameTrades`; (b) DESAFIO, una función que diga el modo; (c) fila `prodigioso_regalo` en `docs/inventario_ui.md`.
Banderas y variables propuestas (no usadas aún): `FLAG_UNUSED_0x923`–`0x925` (diarias, tope), `VAR_UNUSED_0x40FF` (total de intercambios), `FLAG_UNUSED_0x030`–`0x04F` (regalos recogidos).
Decisiones que necesita Noom:
1. Dónde se abre el prodigioso. Recomiendo: mostrador en cada Centro (alternativa: carta en la pausa, pide icono nuevo).
2. Cuántos y desde cuándo. Recomiendo: 3 al día, gratis, desde la primera medalla.
3. Qué puede salir. Recomiendo: mismo nivel, sin legendarios, tope de fuerza por medallas (alternativa: sorteo libre).
4. De dónde «vienen» los compañeros. Recomiendo: ciudades de regiones Pokémon (alternativa: países reales).
5. Extras (variocolor 1/512, 20 % habilidad oculta, 25 % movimiento huevo, 30 % objeto, un saco de fichas cada cinco). Recomiendo: así.
6. Nuzlocke y Randomlocke. Recomiendo: cerrado ahora; «uno por otro» como regla futura.
7. Entrada del regalo. Recomiendo: repartidor del Centro con «Recoger regalos» y «Escribir código» (alternativa: cuarta entrada del menú principal, hay que rehacer su arte).
8. Lista de regalos (tabla de la sección 7 del documento) y día del aniversario de Kuronia. Recomiendo: aprobar los tres orígenes y que Noom rellene la tabla.
