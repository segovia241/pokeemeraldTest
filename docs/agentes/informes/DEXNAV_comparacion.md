# DexNav: Tessera frente al juego, pieza por pieza

Referencia: rama `maps-3d-followers` de `segovia241/tessera` (la rama `main` no tiene DexNav). Archivos leídos:
`addons/tessera_kuronia/screens/dexnav/kuronia_dexnav_{screen,section,row,hud}.tscn`,
`addons/tessera_pokebw2/screens/dexnav/t_bw2_dexnav_{screen,section,hud}.gd`,
`addons/tessera_pokebw2/dexnav/t_bw2_dexnav{,_search,_marker}.gd`, textos en `addons/tessera_pokebw2/i18n/pokebw2.csv`.
No se ejecutó Tessera: las medidas salen de las escenas (640×360).

Hoja: `previews/menu/dexnav_tessera_boceto.png` (`tools/title_mock/dexnav_tessera_mock.py`).

## Lo que se ve

| Pieza | Tessera | El juego hasta hoy (expansión) | Lo que queda |
|---|---|---|---|
| Fondo | el de su Pokédex | dibujo propio verde y azul | celeste con rejilla de las pantallas nuevas, placas casi negras de la Pokédex |
| Franja de arriba | «DexNav» y el lugar | especie registrada y lugar | «DexNav» y el lugar |
| Clases de encuentro | una pestaña por clase con especies (hierba, hierba oscura, hierba que se mueve, agua, agua agitada), con «vistos / total»; en cueva la hierba se llama «Cueva» | tres zonas fijas a la vez: agua (5 casillas), tierra (12), ocultos (3) | pestañas Hierba (o Cueva), Agua y Oculto, solo las que tienen especies, con «vistos/total» |
| Especies | lista de filas de la Pokédex, seis a la vista: capturada en color con Poké Ball, vista en silueta, no vista sin icono ni nombre | casillas con icono; no vista: «?»; hueco: una X | filas con el marco de seis lados de nuestra Pokédex, cinco a la vista (22 px cada una); no cabe el número |
| Sin entrar en una pestaña | panel con el nombre de la clase, «Vistos» y «Capturados» | no existe (marca «todo capturado» por zona) | ese panel, y debajo a quién busca R en el mapa |
| Especie elegida | sprite, nombre, nivel de búsqueda, cadena, y tres placas: habilidad oculta %, movimiento huevo %, IV perfectos (cantidad) | nombre, tipos, nivel de búsqueda, nombre de la habilidad oculta (si está capturada), cadena | sprite, nivel de búsqueda, cadena y un panel con las tres probabilidades y el nombre de la habilidad oculta; el nombre está en la fila; los tipos se quitan |
| Especie no vista | «?» y «Aún no lo has visto: encuéntralo primero.» | «--------» | como Tessera |
| Lugar sin Pokémon | «Aquí no hay Pokémon salvajes.» | el menú no deja abrirlo | como Tessera, por si se abre desde un guion |
| Botón Buscar | botón grande táctil y [A] en la barra | no se anuncia | solo en la barra (no hay táctil) |
| Barra | [A] Entrar / [A] Buscar, [B] Atrás, «◄► Zona» | sin barra | la común: [R] Registrar, [A] Buscar, [B] Atrás |
| En el mapa | placa pequeña arriba a la derecha con línea azul: icono en un hexágono (silueta y «???» si no está capturado), nombre, cadena en un hexágono azul, «Búsqueda Nv. N» y una pista («Buscando…» / «¡Está cerca! Camina despacio.») | ventana con marco de 28×3 casillas arriba o abajo: icono, nombre, nivel del Pokémon, flecha hacia él, cadena y, de cerca, movimiento, habilidad, objeto y estrellas | la ventana de la expansión con la placa de Tessera; ver la tabla de abajo |
| Marca en el mapa | hierba que tiembla a ráfagas o burbujas | hierba que tiembla, salpicadura en el agua, polvo en cueva | la de la expansión |

## Cómo se comporta

| | Expansión | Tessera | Lo que dejé |
|---|---|---|---|
| Niveles de la pantalla | uno: el cursor recorre todas las casillas | dos: izquierda y derecha eligen pestaña, A entra, arriba y abajo recorren, B vuelve a las pestañas | Tessera |
| Qué se puede buscar | especie vista | especie vista | igual |
| Registrar con R y buscar con R en el mapa | sí | no existe | expansión |
| Ocultos (modo detector) | sección propia y avisos al caminar | no existen («sin sección de pesca ni ocultos») | expansión; ningún mapa tiene ocultos hoy, así que la pestaña no sale |
| Pesca | no aparece | sus especies van en la pestaña Agua | expansión (buscar una especie de caña pediría cambiar el generador) |
| Nivel de búsqueda | por especie, hasta 255, sube al acabar el combate; **apagado en este juego** (`USE_DEXNAV_SEARCH_LEVELS FALSE`: siempre 0) | por especie, hasta 999, sube al acabar cualquier combate hallado con el DexNav | expansión, apagado: ver decisión 1 |
| Cadena | sube si se gana o se captura; se pierde al huir, al cambiar de mapa o al fallar una búsqueda; tope 100; da tiradas de variocolor | sube acabe como acabe el combate; se rompe al buscar otra especie, al asustarlo o al perderlo; da un IV perfecto cada 10 | expansión |
| Qué puede traer | tablas de Bulbapedia por tramos de nivel: movimiento huevo, habilidad oculta, objeto, 1 a 3 estrellas (IV perfectos) | pasos propios: habilidad oculta 0/5/10/15/20 %, movimiento huevo 20/35/50 %, IV perfectos 0 a 3 seguros | expansión; la pantalla enseña sus porcentajes (IV: probabilidad de al menos uno) |
| Dónde se esconde | hasta 12 casillas; en agua y cuevas se mueve hasta dos veces | de 4 a 6 casillas, a la vista; no se mueve | expansión |
| Acercarse | a 2 casillas hay que ir despacio (A mantenida); correr o ir en bici a 4 lo espanta | andar basta; correr a 3 casillas lo espanta | expansión; la pista dice «Mantén A» |
| Se pierde | a los 15 s o a más de 20 casillas | a los 120 s o a más de 13 casillas | expansión |
| Encuentros al azar durante la búsqueda | siguen | no hay | expansión |
| Lo que enseña al acercarse | movimiento (nivel > 1), habilidad y objeto (> 2), estrellas (> 4) | nada más que la pista | expansión, en la placa nueva |

## Lo que cambió respecto a la expansión al revestir (además del aspecto)

- El icono suelto de «lleva objeto» y la Poké Ball suelta de «capturado» en la búsqueda ya no son sprites: el objeto sale con su nombre y la Poké Ball va dibujada en la placa.
- La pantalla ya no espera a que acabe cada sonido para aceptar otra tecla.
- En un mapa sin Pokémon salvajes el menú de pausa abría nada; ahora abre el DexNav con su aviso (dos líneas quitadas en `src/start_menu.c`).
- Paleta de la búsqueda: la 13 del mapa (la expansión usaba la 14, que es la del cartel del lugar).
- Los cinco avisos de la búsqueda (`data/scripts/dexnav.inc`) tienen español y salen en la banda del mapa.
- Los dibujos viejos de `graphics/dexnav/` (fondo, cursor, «sin datos», marca de todo capturado, icono de capturado) quedan sin usar; no los borré.
