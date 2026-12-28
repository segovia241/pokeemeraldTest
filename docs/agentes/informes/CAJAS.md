Tarea: CAJAS (fallos de las cajas del PC; el aspecto «grafito» no cambia)
Rama y último commit: `ag/cajas` (copia `/home/claude/ag-cajas`), ver `git log -1`; sin push.
Mirar: `previews/menu/cajas_fallos_real.png` (antes y después, 12 pares), `previews/menu/cajas_real.png` (recorrido de hoy, `ui_fotos.py cajas`).
Hecho (todo en `src/pokemon_storage_system.c` salvo donde se dice):
 1. ARREGLADO. Al coger a uno del equipo, los demás volaban a las coordenadas de Esmeralda y quedaban encima de la caja, con la bandeja vacía.
 2. ARREGLADO. Llevando un Pokémon por la bandeja, la celda encendida se quedaba en la primera.
 3. ARREGLADO. Selección múltiple (SELECT y A mantenido): el grupo se dibujaba y se movía con columnas de 24 px; las cajas las tienen de 28.
 4. ARREGLADO. Quinta fila de la caja cortada por abajo (5 px): las filas suben 4 px; la flecha de la caja se queda donde estaba.
 5. ARREGLADO. Modo objetos: el icono del objeto salía hasta 30 px a la derecha de su Pokémon, y el de uno del equipo, sobre la caja.
 6. ARREGLADO. «Ver» un objeto: el cuadro tapaba media barra de abajo; ahora acaba donde empieza la barra.
 7. ARREGLADO. Panel: naturaleza en inglés (ahora `KuroniaNatureName()`, de `kuronia_summary.c`); habilidad larga cortada por el borde (ahora acaba en «…»).
 8. ARREGLADO. Las marcas no se veían en las cajas: van a la derecha del nivel, solo si tiene alguna.
 9. ARREGLADO. Menú del PC (Mover/Dejar/Sacar/Objetos) y sus avisos, en inglés: cadenas `gKBoxPc_*` con su español. Las cajas de una partida nueva se llaman «CAJA n» en español (`gKBoxText_Box`).
10. ARREGLADO. En los modos Sacar y Dejar la barra anunciaba «[START] Equipo», que ahí no abre nada.
11. NO ES FALLO. «Panel vacío al volver del teclado»: la flecha vuelve al nombre de la caja, donde no hay Pokémon; al bajar se llena (prueba `cajas nombre`).
Probado: `probar.py cajas` (21 de 21, con las ocho nuevas: mover, equipo, ultimo del equipo, soltar, grupo, objetos, nombre, desde el PC) y `resumen`. A la vista: bordes y vueltas del cursor, cambio de caja, Guardar/Sacar con equipo lleno y caja llena, soltar (también con Surf), marcas, fondo, «Ir a», mochila desde objetos, inglés.
Sin probar: que las pruebas nuevas fallen con la ROM anterior (solo se comparó con capturas); correo, fusiones, huevos en el grupo, elegir Pokémon para un guion (`OPTION_SELECT_MON`), L/R con Opciones en «LR», partida nueva con «CAJA n». La hoja de antes y después se armó con un guion suelto (`/tmp/cj`), no con `ui_fotos.py`.
Archivos compartidos tocados: `translations/es.txt` (13 entradas juntas al final), `src/kuronia_summary.c` e `include/kuronia_summary.h` (una función nueva), `probar.py`, `ui_fotos.py`; nuevo `tools/kuronia/eventos/cajas.py`. Sin variables ni banderas. `tables.inc` sin commitear.
Fila para `CLAUDE.md` («Cajas del PC»): «grafito, fallos corregidos el 28 dic (lista en `docs/agentes/informes/CAJAS.md`); probado liberar, selección múltiple y modo objetos; pruebas `probar.py cajas`, capturas `ui_fotos.py cajas`; el rediseño sigue pendiente». Quitar el «fallo conocido» del teclado.
Decisiones que necesita Noom:
 1. El Centro Pokémon rehecho no tiene PC: Sacar, Dejar y «Mover objetos» solo existen en los Centros antiguos. Recomiendo llevar «objetos» al atajo de la pausa (otra posición de SELECT) antes que poner un PC.
 2. El menú de marcas (recuadro blanco, flecha, «OK/CANCEL») y el recuadro amarillo de elegir caja siguen siendo los de Esmeralda. Recomiendo rehacerlos con el botón de BW2, con boceto.
 3. L/R solo cambian de caja con Opciones > Botones en «LR». Recomiendo que cambien siempre.
 4. Con la bandeja abierta no se ve el objeto del Pokémon; la flecha tapa la esquina del icono de arriba. Lo dejaría para el rediseño.
