# Tilesets de Rojo Fuego: Ikarus V3.2 y GS Chronicles

Bocetos de Villa Raíz con cada uno: `previews/mapa/tilesets_villa_raiz.png`. Todavía no hay nada en la ROM.
Los paquetes originales no están en el repo. Los scripts esperan encontrarlos descomprimidos en `/tmp/dl/{ikarus,pack}`
y copiarse a `/tmp/kt` (`python3 -I /tmp/kt/town.py`).

- Ikarus: `Resources/TilesetN/` = hoja `.dib`, 13 paletas (`PalN.pal`, RGBA) y `.bvd` (4 bytes de cabecera,
  16 bytes por bloque, 4 de atributos por bloque, firma `FRLG`). Formato FRLG: layout con `layout_version: frlg`.
- GS Chronicles: solo tiles; sus bloques están en el `.ips` (`ips.py`). El Pueblo Paleta del paquete sale revuelto.
- Al cambiar un mapa hay que cambiar también los que conectan con él.

## Fusión (`remaster.py`)

Un solo par de tilesets en formato Esmeralda (512/512 tiles, 6+7 paletas), con las paletas de los propios paquetes:
`remaster_general` (primario, para cualquier mapa: naturaleza de GS; Centro, Tienda, Gimnasio y mobiliario de Ikarus)
y `remaster_littleroot` (secundario: casas, laboratorio). Bocetos: `previews/mapa/{villa_raiz_remasterizada,tileset_fusion}.png`.
La hierba base de los dos paquetes es idéntica píxel a píxel. El mapa mide 44x39: 28x28 de pueblo con 8 celdas de bosque a los lados, 5 arriba y 6 abajo.
**En la ROM** (`remaster.py OUT --write <repo>` escribe tilesets, mapa, borde, puertas y animaciones; luego `make`).
Coordenadas del mapa = pueblo + (8,5). El norte es un warp a la Ruta 101.

- Animaciones: `src/data/tilesets/remaster_anims.h` (generado) y `TilesetAnim_RemasterGeneral` en `src/tileset_anims.c`.
  Flores, matas, brillos del agua, espuma y nenúfares tienen tiles propios al principio del primario.
- Capas: el suelo va en la capa media; solo el agua va en la de abajo, donde se dibujan los reflejos.
- Puertas de una celda: `src/data/remaster_doors.h` (generado) y dos entradas en `src/field_door.c`.
- La casa de Aura está a 12 celdas del camino: en la escena de las zapatillas, mamá entra por el borde de la pantalla.
- Partidas guardadas antes de cambiar un mapa: `SavedMapViewIsOfAnotherMap` (`fieldmap.c`) descarta el trozo viejo.

Pendiente en el primario: el borde del mar (GS 104-106) tiene algún color aproximado.

### Cómo se montan los árboles

- **Grande** (GS): punta 19-20, copa 27-28, pie 35-36; 52-44 si hay otro árbol justo debajo. La copa sobresale 3 píxeles
  por lado: a la altura de 27-28 va el tile 12 en la celda izquierda y el 11 en la derecha, o se ve cortado.
- **Delgado** (Ikarus): tres celdas, punta 19, cuerpo 27, pie 35. Sin el 35 queda a medias.
- La punta ocupa la celda de encima: no poner ahí flores, rocas ni carteles.

### Pasar un mapa de Hoenn Adventures a nuestras piezas

Nada a ojo: leer los números de bloque de su mapa y colocar cada pieza en su celda.

- Árbol grande: si su copa empieza en la fila `y`, la punta del nuestro va en `y`, la copa en `y+1` y el pie en `y+2`.
- Arbolito: su mitad de arriba es nuestro cuerpo (27) y la de abajo nuestro pie (35), en las mismas celdas.
- Los solapamientos (setos con el pie tapado, piedras asomando tras un árbol) se conservan: son parte del aspecto.
- Bancos y nenúfares son dibujos nuestros; las flores azules y rojas, las de GS recoloreadas.

## Créditos (obligatorios si se usan)

**Ikarus Lost Property v2.4**: Ikarus. Correcciones: LibertyTwins. Gráficos: Alucus, ChaoticCherryCake, Cilerba,
TheEnglishKiwi, Falsefate, Gallanty, Gigatom, Jesse [TB pro], Klnothincomin, Kyledove, Lightbulb15, Magicscarf,
Midnitez-REMIX, Newtiteuf, NickC, Prince Legendario, Rayquazadot, Scarex3wer, Spaceemotion, Speeddialga, Sylver1984,
Thunderdove, William GF, WesleyFG, Zetavares852, 674521, Heavy-Metal-Lover.

**GS Chronicles**: Ruki Studios, Gold, Dsaster, Pokemon-Diamond, The Red-Ex, WesleyFG, epicday, CnickC, Kyledove,
Scarex, Anonyboy, Chaos Rush, zetavares.

**Trazado de Villa Raíz**: Pokémon Hoenn Adventures, mapas de Master Brock y Jack Johnson (Team Hoenn).

Hojas ya separadas de ambos: Elvie (Facets).

## Trazado asimétrico (en la ROM)

`remaster.py OUT` compone Villa Raíz con las mismas piezas. "Cuadrado", para el usuario, es **simétrico**;
probó un trazado de curvas y no gustó: se conservan los bordes nítidos por casillas.
- Nada en espejo ni repetido a la misma distancia: casas a distinta altura, setos en grupos de 1 a 5 y de fondo variable,
  bancos separados, lago con un solo lado escalonado.
- El camino cambia de ancho y se desplaza de a una casilla; dos filas seguidas deben compartir al menos 2 casillas.
- Bloques de árboles corridos una casilla solo entre grupos, nunca dentro de uno.
- Flores: `VAR` da seis variantes (par, sola, espejos) con los mismos tiles animados.
- Pokémon solo en casillas transitables y con sentido (los de agua en el lago). Tiles: 430 primarios, 215 secundarios.

### Reglas de mapeo (PokéCommunity y Whack a Hack)

Fuentes: pokecommunity.com/threads/170454 y /306292, /goto/post?id=3526769, daily.pokecommunity.com/2016/12/04/make-maps-stand;
whackahack.com/foro/threads/tutorial-de-mapping.47749 y pokemon-kanto-redemption…69092.
1. Simetría solo de forma leve al aire libre; edificios desalineados; nada de árboles en bloques cuadrados.
2. Mezclar tamaños de árbol: los grandes dan la forma, los pequeños deforman el borde. Un solo estilo (filas o disperso) por mapa.
3. Cortar la vista recta de la salida al borde. Caminos útiles, de 2 a 4 casillas y ancho parecido, unidos a los edificios.
4. Cerca del 60 % de la pantalla con algo que no sea suelo, y ninguna esquina de la pantalla vacía: `map_rules.py`
   lo mide desde cada casilla transitable (`remaster.py` guarda antes `/tmp/kt/o3.pkl`).
5. Algo detrás de cada casa. Charcos de formas distintas. Flores y rocas con moderación, junto a elementos naturales.
6. Un rasgo propio por mapa; desniveles para dar profundidad.

## Ruta 101 (en la ROM)

`mkroute.py` une `route101.py` (el plano) con las piezas de `remaster.py` y con `route_write.py` (lo que escribe en el
juego). Trazado propio; de Hoenn Adventures solo se tomaron ideas. Sirve de plantilla para las rutas siguientes.
- Secundario `remaster_woods`: rutas de bosque. Lleva la hierba alta en la paleta 10. El primario no puede cambiar
  (el guion lo comprueba): lo comparten todos los mapas.
- Hierba alta: la de Blanco 2 / Negro 2, elegida por Joaquin entre nueve (`previews/mapa/hierba_alta_*.png`), con las texturas de
  NoomEngine. Al pisarla se usa su propia animación (`gFieldEffectObjectTemplate_TallGrassBw2`) en todo mapa con el
  primario `RemasterGeneral`; los demás conservan la de Esmeralda.
- Subir obliga a cruzar la hierba; bajar se puede por la repisa. Una repisa sin sitio donde caer no se puede saltar.
- Escena de Birch: coordenadas originales + (12, 16) en el mapa. Los avisos «Don't leave me» cierran las filas 21 y 29.
- Salidas por entrada (warp) con comportamiento de flecha: 0x65 al sur, 0x64 al norte. Oldale tiene una pieza nueva
  (0x291, el camino con 0x65) hasta que se rehaga; entonces puede volver la conexión sin corte.
- Pruebas: `MAPA=16 scene.py …` con `v:96=0` (rescate) o `v:96=3 f:700=1 f:720=1 f:750=1` (paseo libre).

## Interiors (Littleroot)

`littleroot_interiors_v2.py` draws the rooms from two public sheets that the project's owner downloaded:

- "Public Indoor Tileset From Public Tiles", compiled by ChaoticCherryCake: Kyle-Dove, Newtiteuf, Thegreatblaid
  (deviantart.com/chaoticcherrycake/art/Public-Indoor-Tileset-From-Public-Tiles-483814875)
- "Nuevos tiles interiores (actualizables)", free use with credit: Pablus94, Newtiteuf (plant), Seiyouh (fridge and kitchen)
  (deviantart.com/pablus94/art/Nuevos-tiles-interiores-actualizables-Pokemon-845715260)

In the game: `littleroot_interiors_v7.py` draws the rooms and `littleroot_interiors_rom.py` turns them into the tilesets
`kuronia_house_blue`, `kuronia_house_pink` and `kuronia_lab` (one primary and one secondary each, 13 palettes chosen together) and
the six layouts. It needs the two sheets above at /tmp/dl/int/a.png and b.png (Pablus94's at half size as b1.png); they are not kept here.
The first 24 metatiles of both houses are fixed: moving boxes, book, computer and televisions, off and lit (METATILE_KuroniaHouse_*).

## Pueblo Escaso (boceto, no está en la ROM)

`mktown.py oldale.py 36x30 SALIDA.pkl GUION.py` une el plano con las piezas de `remaster.py`; `GUION.py DIR` lo dibuja y `oldale_people.py`
añade personajes. Sirve de plantilla para los pueblos siguientes. Edificios de Ikarus que no estaban en uso: la casa verde de la jardinera
(Tileset2), la ocre y el árbol viejo (Tileset8), el árbol de otoño (Tileset58). Pueblo de 20x20, como el original, en un mapa de 36x30. Medidas: simetría 30, 87 piezas por pantalla.
La dependienta sube por las columnas 4 y 5 (filas 6 a 11): deben quedar libres.
