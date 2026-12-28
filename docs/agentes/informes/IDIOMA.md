Tarea: IDIOMA. Pantalla de idioma al arrancar, alternativa 3 («tarjetas») que eligió Noom, ya en la ROM.
Rama y último commit: `ag/idioma` en `/home/claude/ag-idioma` (hash en la respuesta al integrador). Sin push. Al día con `expansion-test`.
Mirar: `previews/menu/idioma_real.png` (capturas reales: cursor en cada tarjeta, la vuelta y la intro) junto a `previews/menu/idioma_boceto.png` (panel 3).
Hecho:
- `src/kuronia_lang.c`: una ventana a pantalla completa dibujada por código. Fondo celeste con rejilla, franja con globo y título, dos tarjetas
  (la del cursor casi negra con borde dorado doble; la otra apagada) con nombre, código EN / ES, saludo y nombres de menú, y la barra común
  con `[A] Choose / Elegir` (`KuroniaKeyRight`). Título y palabra de la barra, en el idioma bajo el cursor.
- Cada tarjeta habla siempre su idioma: son constantes locales, no pasan por la traducción y no añaden nada a `translations/es.txt`.
- Izquierda/derecha mueven el cursor y dan la vuelta; arriba/abajo también. A o START eligen. Sin `[B] Atrás` (hoy tampoco había; con SELECT igual).
- Lógica intacta: `CB2_KuroniaLanguageGate` decide cuándo sale, se guarda en `gKuroniaLanguage` y en la partida, y sigue `KuroniaStartIntro`.
- Sin arte nuevo: no hizo falta `tools/kuronia/lang_screen.py` ni `graphics/kuronia/lang/`. Una paleta de 15 colores, ningún sprite.
- `ui_fotos.py idioma` y siete pruebas nuevas en `probar.py` (`idioma ...`).
Probado: `probar.py idioma`, 7 de 7 bien: sin mover queda español; izquierda, derecha, arriba y abajo eligen inglés; ida y vuelta y dos veces
  al mismo lado vuelven a español; el idioma no cambia hasta pulsar A; después manda `MainCB2_Intro`. Comparación píxel a píxel con el
  boceto: marcos, colores y posiciones coinciden; solo difiere 1 px el espaciado de algunas letras (la letra real manda) y todo cabe.
Sin probar: el primer arranque sin partida guardada (cursor en English por defecto; la base de pruebas ya tiene idioma, así que se abrió con
  SELECT); que lo elegido quede en el archivo tras guardar (esa línea no se tocó); el resto de `probar.py` no se volvió a pasar.
Archivos compartidos tocados: `tools/kuronia/eventos/ui_fotos.py` (función `idioma`) y `tools/kuronia/eventos/probar.py` (función `idioma` y
  sus siete entradas, juntas antes de `colision auditoria`). Ninguno más; `tables.inc` y la ROM no se commitean.
Fila para `CLAUDE.md` / `docs/inventario_ui.md`: Idioma al arrancar | en la ROM (28 dic 2026), tarjetas lado a lado | `kuronia_lang.c`, boceto `language_mock.py`.
Decisiones que necesita Noom:
1. Un tercer idioma no cabe con este tamaño de tarjeta (caben 2). Recomiendo, cuando llegue, tarjetas de 76 px con el saludo en 4 líneas.
2. ¿B debe salir sin cambiar nada cuando se abre con SELECT? Hoy no hace nada. Recomiendo que sí, con `[B] Atrás` solo en ese caso.
3. El globo de la franja lo dibujé de memoria. Recomiendo dejarlo; quitarlo es una línea.
