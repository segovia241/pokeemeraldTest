Tarea: GENERO — fallos de la elección de chico o chica al elegir y volver atrás
Rama y último commit: `ag/genero` (hash en la respuesta al integrador; sin push)
Mirar: `previews/menu/genero_volver_real.png` (fila ANTES / fila AHORA; las de antes están en inglés solo porque se tomaron sin fijar idioma)
Hecho (cuatro fallos reproducidos y corregidos):
1. «No» en la confirmación: la línea de tiempo iba a la pose neutra y volvía, así que el otro personaje se encendía y crecía un momento
   (un destello de ~10 cuadros). Ahora va directa a la pose de quien está delante (`Answer()` en `src/kuronia_gender.c`).
2. «No» tras elegir chica: se quedaba delante el chico. Ahora sigue delante quien se había elegido.
3. Elegir chica, seguir al nombre, contestar «No» al nombre: la pantalla se abría otra vez con el chico delante. Ahora abre con el género
   guardado (`KGender_Open`); la charla lo pone en chico antes de la primera vez (`src/main_menu.c`, una línea).
4. Científico de pruebas de Villa Raíz: tras elegir, en el mapa seguía caminando el personaje anterior aunque el género guardado ya era el
   otro, y la pantalla entraba de golpe sin fundido. Ahora se actualiza el personaje (`KuroniaTest_ChooseGenderDone`) y el guion funde a negro.
Sin fallo (comprobado): género guardado, nombre propuesto según género, figura de la charla y del teclado, personaje al llegar al mapa en
   partida nueva, solo 16 sprites en pantalla, imagen idéntica píxel a píxel a la primera vez, misma música, 4000 pulsaciones al azar sin colgarse.
Probado: `probar.py genero` (4 pruebas nuevas: `genero volver chico/chica primero`, `genero mapa chico/chica`; fallan las 4 con la ROM anterior
   y pasan con esta); `probar.py` entero, 250 de 250; `ui_fotos.py genero_volver` rehace la hoja (fila ANTES guardada en `tools/kuronia/eventos/genero_antes.png`).
Sin probar: el sonido (solo que la canción en memoria no cambia); el rival y demás personajes que dependen del género tras cambiarlo con el
   científico (solo se actualiza el jugador; en bici o surf no se probó); partida nueva empezada sobre una partida guardada de chica.
Archivos compartidos tocados: `src/overworld.c` (un bloque al final, `KuroniaTest_ChooseGender*`), `src/main_menu.c` (una línea),
   `data/scripts/kuronia_test.inc` (un `fadescreen`), `tools/kuronia/eventos/probar.py` y `ui_fotos.py` (un bloque cada uno). Sin banderas ni variables nuevas.
Para el integrador: en `CLAUDE.md`, fila «Elección de género»: «tras un No, o al volver desde el nombre, sigue delante quien se eligió; prueba `probar.py genero`».
Decisiones que necesita Noom:
1. Tessera, al contestar «No», vuelve por la pose neutra y pone delante al primero (chico); aquí lo cambié porque en la GBA se ve como un
   fallo. Recomiendo dejarlo como queda ahora (y, si le gusta, llevar el mismo cambio a Tessera).
2. En el teclado del nombre B borra y no hay forma de volver al género sin escribir y contestar «No». Recomiendo dejarlo así (es como Esmeralda).
