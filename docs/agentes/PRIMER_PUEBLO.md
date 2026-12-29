# Encargo: el primer pueblo de la región nueva, solo con GS Chronicles e Ikarus

Noom (28 dic 2026): «ahora mismo estamos combinando muchos tiles, usa GS e Ikarus». Confirmó que el aspecto es el de
`previews/mapa/villa_raiz_remasterizada.png`. Es un **mapa aparte** (no sustituye a Villa Raíz) y solo **boceto** hasta que lo apruebe.

## Qué se dibuja

El plano del boceto 6 (`tools/kuronia/valle/first_town_sketch_6.py`, `previews/mapa/primer_pueblo_boceto_6.png`), que es nuestro, no el de
ningún juego: 40 × 32 casillas, seis casas con las puertas en filas y columnas distintas, una terraza de roca al noroeste con el círculo de
piedras (el indicio del mito: un reloj de sol antiguo), un estanque de orilla escalonada, una salida al norte fuera del centro y el camino
generado de puerta a puerta (`camino()`).

## Con qué

- Tileset `remaster_general` (naturaleza de GS Chronicles; edificios y mobiliario de Ikarus). Plantilla: `tools/kuronia/tilesets/mktown.py` con
  un plano como `tools/kuronia/tilesets/oldale.py`; fuentes en `/tmp/dl/{ikarus,pack}` (ver `tools/kuronia/tilesets/README.md`).
- Nada de Magiscarf, Luna Maddalena ni Pablus94 en este mapa. Si falta una pieza, se busca en GS o Ikarus y se enseña numerada antes de usarla.
- Vida: bancos, buzones, carteles, vallas, macizos de flores y arbustos de Ikarus; cada casa con algo distinto.
- Clima frío: una paleta propia sobre los colores de GS, color por color (como `frio()`), no un filtro.

## Lo que la plantilla no trae y hay que resolver

- El estanque: en `/tmp/kt/town3.py` el lago de Villa Raíz está escrito a mano (líneas 291-303); hay que generalizarlo.
- La pared de roca y su escalera: buscar las piezas de acantilado de GS Chronicles; una sola pared de borde a borde, con la escalera dentro.
- Casas: la plantilla tiene la casa de Villa Raíz, la cabaña verde y la de paja; hacen falta seis sin que se lea como cuadrícula.

## Reglas que no se saltan

`GUIA_MAPEO.md` entera, en especial «Mirar desde el jugador», «Pueblos: cotejo» y «Pueblos: lo que marcó Noom». Antes de enviar: `revisar()`
y `coteja()` sin «MAL», y la hoja final ampliada mirada vista por vista. Si algo sigue fallando, se dice y no se pide aprobación.

## Entrega

`previews/mapa/primer_pueblo_gs_boceto.png` (mapa y seis vistas desde el jugador), el guion del plano, commit local sin push, y la lista
franca de lo que no se pudo hacer.
