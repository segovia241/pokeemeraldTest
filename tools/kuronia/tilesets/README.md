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
**Falta** (tras el visto bueno): escribir los ficheros del juego, el borde y `map.json`. Coordenadas del pueblo (sumar 8,5):
puertas (5,8) (22,8) (6,18); buzones (3,9) (20,9); cartel del pueblo (14,9); laboratorio (4,19). La casa derecha está 8
celdas más allá que en Esmeralda: hay que rehacer las posiciones y recorridos de `scripts.inc` (Aura/Bruno, mamá, Abedul).

### Cómo mapear (visto en los mapas que publicó Hoenn Adventures)

Se miraron las imágenes del hilo de su autor (whackahack.com, hilo 31310, página 3) y los mapas de la ROM que aportó el
usuario, solo para aprender. Su arte no está en este repo. **El trazado de Villa Raíz sí es el suyo**, a petición del usuario, dibujado con nuestros
tiles; conviene pedirles permiso antes de publicar. La versión de trazado propio está en el commit `ef3faeaea9`.

1. Compacto: los edificios casi se tocan con el bosque; nada de campos vacíos ni pasillos largos.
2. El camino cambia de ancho, se escalona una celda cada pocas y acaba en muñones ante las puertas.
3. El cruce es una plaza, con el cartel en una isla de césped.
4. El borde del bosque entra y sale; árboles sueltos pegados a casas y orillas.
5. El agua es irregular, en una esquina, y el bosque la cierra.
6. Sombra a la derecha de los edificios.
7. Las orillas bajan en escalera; el camino puede acompañarlas.
8. Hileras de setos o arbustos hacen de valla; la entrada del pueblo tiene algo a cada lado.
9. Un detalle pequeño (mata, piedra, flor) cada pocas celdas; en las rutas, claros de tierra sueltos y escalones de roca.
10. Flores, rocas y arbustos en grupos de 2 o 3, junto a algo; nunca repartidos por igual.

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
