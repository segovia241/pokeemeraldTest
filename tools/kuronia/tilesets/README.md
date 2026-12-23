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
La hierba base de los dos paquetes es idéntica píxel a píxel. El mapa mantiene 36x41 y las coordenadas de puertas,
disparadores y salida. **Falta** (tras el visto bueno): escribir los ficheros del juego, el borde, y mover los carteles
de las casas a los buzones: (2,8)->(7,8) y (17,8)->(12,8) en coordenadas del pueblo (sumar 8,5).
Pendiente en el primario: el borde de río (GS 8-10, 104-106) tiene algún color aproximado.

## Créditos (obligatorios si se usan)

**Ikarus Lost Property v2.4**: Ikarus. Correcciones: LibertyTwins. Gráficos: Alucus, ChaoticCherryCake, Cilerba,
TheEnglishKiwi, Falsefate, Gallanty, Gigatom, Jesse [TB pro], Klnothincomin, Kyledove, Lightbulb15, Magicscarf,
Midnitez-REMIX, Newtiteuf, NickC, Prince Legendario, Rayquazadot, Scarex3wer, Spaceemotion, Speeddialga, Sylver1984,
Thunderdove, William GF, WesleyFG, Zetavares852, 674521, Heavy-Metal-Lover.

**GS Chronicles**: Ruki Studios, Gold, Dsaster, Pokemon-Diamond, The Red-Ex, WesleyFG, epicday, CnickC, Kyledove,
Scarex, Anonyboy, Chaos Rush, zetavares.

Hojas ya separadas de ambos: Elvie (Facets).
