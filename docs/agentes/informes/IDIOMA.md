Tarea: IDIOMA (rehacer el aspecto de la pantalla que pregunta el idioma). Fase de boceto; la ROM no se tocó.
Rama y último commit: `ag/idioma` en `/home/claude/ag-idioma` (hash al final de este informe en la respuesta al integrador).
Mirar: `previews/menu/idioma_boceto.png` (hoja a 2×: hoy + alternativas 1 a 4 + tres paneles de apoyo), `previews/menu/idioma_real.png` (captura real de hoy).
Hecho:
- `tools/title_mock/language_mock.py` → la hoja. Fondo celeste, franja y placas de `challenge_mock.py`, barra común con `[A] Elegir`.
- `ui_fotos.py idioma`: abre la pantalla real (hay que mantener SELECT, porque la partida de pruebas ya tiene idioma) y guarda además
  `previews/menu/idioma_fondo_titulo.png`, el cielo del título que usa la alternativa 4.
- Las cuatro alternativas (todas con el texto entero en el idioma bajo el cursor: título, muestra y la palabra de la tecla A):
  1. Dos placas grandes inclinadas con bandera (60×40). Caben 2 así; 3 estrechando a 72 px; 6 en rejilla 3×2 con bandera de 30×20.
  2. Lista de placas inclinadas (la de «Modo de juego») y a la derecha una frase de muestra. Caben 4 a 26 px; 6 a 20 px; más, con desplazamiento.
  3. Dos tarjetas lado a lado, cada una con saludo y nombres de menú en su idioma. Caben 2; con 3 la frase pasa a 4 líneas; más, no caben.
  4. Una sola línea («◀ Español ▶») en la banda de diálogo sobre el cielo del título, con puntos de página. Caben los que sean (unos 20 puntos).
- Textos reales: «Language / Idioma», «Choose / Elegir», «Hello! Welcome to the world of Pokémon! / ¡Hola! ¡Te doy la bienvenida al mundo de
  los Pokémon!», «Change it later in Options. / Cámbialo en Opciones.» (Opciones ya tiene la fila de idioma). Todos caben; la letra tiene todos los signos.
Probado: el guion corre sin avisos de ancho; hoja mirada por mitades. `ui_fotos.py idioma`: cursor arriba/abajo da la vuelta y A sigue a la intro.
Sin probar / sin referencia: Tessera no tiene pantalla de idioma (solo `i18n/pokebw2.csv`), así que no hay modelo suyo. Las banderas y el globo
  de la franja están dibujados por mí de memoria. En la 4, el borde del logo que ya entraba por la derecha está tapado con un degradado (se nota
  un poco); en la ROM habría que cargar el fondo del título antes de la intro, que es lo más caro de las cuatro. Français/Italiano son relleno.
Archivos compartidos tocados: `tools/kuronia/eventos/ui_fotos.py` (función `idioma`, añadida antes del `__main__`). Ninguno de `src/`.
Fila para `docs/inventario_ui.md`: Idioma al arrancar | boceto, cuatro alternativas | `language_mock.py`, `idioma_boceto.png`.
Decisiones que necesita Noom:
1. ¿Cuál de las cuatro? Recomiendo la **2**: es la misma pantalla que «Modo de juego», enseña cómo se lee el idioma y crece hasta 6 sin rehacer nada.
2. ¿Banderas sí o no? Recomiendo no usarlas como pieza principal (inglés y español no son de un solo país); en la 2 es un adorno que se puede quitar.
3. Sin `[B] Atrás`: al arrancar no hay nada detrás. Recomiendo dejarlo así, y que B no haga nada.
4. ¿La palabra de la barra sigue al cursor (Choose/Elegir)? Recomiendo que sí: quien no lee un idioma tampoco lee su barra.
