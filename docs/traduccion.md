# Sistema de traducción

El juego está escrito en inglés. Cualquier otro idioma es una **tabla de traducciones**: una lista de pares
«texto en inglés → texto traducido». Cuando el juego va a mostrar un texto, mira si tiene traducción en el idioma
elegido; si la tiene, muestra la traducción, y si no, muestra el inglés. Por eso se puede traducir poco a poco:
lo que aún no esté traducido sale en inglés y nada se rompe.

Idiomas ahora mismo: inglés y español.

## Cómo se elige el idioma

- Al arrancar, después de la pantalla de copyright y antes de la intro, sale la pantalla **Language · Idioma**
  si todavía no hay idioma elegido (primera vez, o partida guardada antes de existir este sistema).
- Arriba y abajo mueven, A o START confirman.
- El idioma se guarda dentro de la partida (`gSaveBlock2Ptr->kuroniaLanguage`) la próxima vez que se guarda.
  Con una partida que ya lo tiene, la pantalla no vuelve a salir.
- **Para cambiarlo:** mantén pulsado SELECT mientras arranca el juego y la pantalla vuelve a salir.

## Cómo añadir o cambiar una traducción

Los textos de los mapas rehechos se escriben en `tools/kuronia/textos_pueblos_es.txt` y `python3 tools/kuronia/textos.py` los corta en líneas que caben
y los pone en `translations/es.txt`. `textos.py revisar` dice cuáles faltan: pasarlo con cada mapa nuevo (añadirlo a `MAPS`).

Todo el español está en un solo archivo de texto: `translations/es.txt`. Cada entrada es la etiqueta del texto
en inglés entre corchetes y, debajo, la traducción:

```
# Esto es un comentario.
[gText_ConfirmSave]
¿Quieres guardar la partida?

[LittlerootTown_Text_TownSign]
PUEBLO RAÍZ CHICA\n
“Un pueblo que no se tiñe de ningún color.”
```

Pasos:

1. Busca el texto en inglés en el código y copia su etiqueta (ver «Dónde están las etiquetas»).
2. Añade la entrada en `translations/es.txt`.
3. Compila con `make`. La compilación regenera las tablas sola; no hay que ejecutar nada más.

Reglas del texto traducido:

- Se escribe igual que los textos del juego: `\n` salto de línea, `\l` línea que hace scroll, `\p` página nueva,
  y `{PLAYER}`, `{STR_VAR_1}`, `{COLOR RED}` y demás tal cual aparezcan en el original.
- Las líneas del archivo se pegan una tras otra sin añadir nada, así que un texto largo se puede escribir con una
  línea de archivo por línea de pantalla (como en el ejemplo de arriba, donde cada línea acaba en `\n`).
- El `$` final lo pone la herramienta; no lo escribas.
- No uses comillas rectas `"`; usa `“` y `”`.
- Caracteres españoles disponibles: `á é í ó ú ñ Ñ ¿ ¡ Á É Í Ó Ú ü`.
- Una etiqueta solo puede aparecer una vez. Si una etiqueta no existe, la compilación falla con
  «undefined reference» y dice cuál es.

### Cuidado con el largo

El juego no ajusta el texto solo. La traducción tiene que caber donde cabía el inglés:

- **Diálogos:** unos 36–38 caracteres por línea; parte la frase con `\n`, `\l` y `\p`.
- **Menús y etiquetas:** el ancho del hueco del original. «Opciones» cabe donde iba «Options»; una palabra mucho
  más larga se saldrá o se cortará.
- **Textos que se copian a un búfer** (nombres, sufijos como « en equipo»): el búfer tiene el tamaño pensado para
  el inglés. No los alargues mucho.

Después de traducir algo, míralo en el juego.

## Dónde están las etiquetas

| Tipo de texto | Dónde está | Cómo es la etiqueta |
|---|---|---|
| Diálogos, carteles y textos de mapas | `data/maps/<Mapa>/scripts.inc`, `data/text/*.inc`, `data/scripts/*.inc` | La palabra antes de `:` encima del `.string`, p. ej. `LittlerootTown_Text_TownSign` |
| Textos generales de menús | `src/strings.c` | El nombre de la variable, p. ej. `gText_Yes` |
| Textos propios de Kuronia | `src/kuronia_pause.c` y otros `src/kuronia_*.c` | `gKPauseText_Bag`, etc. |

Un texto de C solo se puede traducir si es **global**. Muchos están declarados `static const u8 sText_...[]`
dentro de un archivo (por ejemplo las frases de combate en `src/battle_message.c` o el menú de opciones en
`src/option_menu.c`). Para traducir uno de esos, quítale el `static` y dale un nombre que no se repita en otro
archivo; después ya se puede poner en `es.txt`. Los textos de los `.inc` no necesitan ningún cambio.

## Qué se traduce solo y qué no

La búsqueda de traducción está puesta en los puntos por donde pasa casi todo el texto:

- `AddTextPrinter` (todo lo que se imprime en una ventana) y `GetStringWidth` (para que el centrado use el ancho
  del texto traducido).
- `StringCopy`, `StringAppend` y `StringExpandPlaceholders` (textos que se copian o montan antes de imprimirse:
  cajas de diálogo, carteles, mensajes de guardado).
- `BattleStringExpandPlaceholders` (mensajes de combate).

No se traducen solos:

- Textos dibujados como **imagen** (el logo, los botones de combate de Kuronia, la pantalla de título).
- Nombres de especies, movimientos, objetos y habilidades, y sus descripciones: no son textos con etiqueta
  propia, sino campos dentro de tablas de datos (`src/data/...`), así que no se pueden poner en `es.txt`.
  Necesitarán su propio mecanismo (una tabla de datos por idioma). Es el trabajo grande que queda y no está hecho.
- Textos que el código arma letra a letra en memoria.

Dentro del código, si alguna vez hace falta la traducción a mano: `Tr(texto)` devuelve el texto en el idioma
elegido (`include/kuronia_lang.h`).

## Cómo añadir otro idioma

1. Crea `translations/<código>.txt` (por ejemplo `pt.txt`) con el mismo formato.
2. En `tools/kuronia/translations.py`, añade el código a `LANGUAGES`, en el mismo orden que el enum.
3. En `include/kuronia_lang.h`, añade el idioma a `enum KuroniaLanguage` antes de `KLANG_COUNT`.
4. En `src/kuronia_lang.c`, añade su nombre a `sNames` (la lista de la pantalla de elección). Con más de tres
   idiomas habrá que bajar el alto de las casillas, que ahora están pensadas para dos.
5. El campo de la partida tiene 2 bits: caben inglés y dos idiomas más. Para más, hay que agrandar
   `kuroniaLanguage` en `include/global.h` (quedan 2 bits libres al lado).

## Cómo funciona por dentro

- `tools/kuronia/translations.py` lee `translations/*.txt` y escribe `data/translations/tables.inc`: por cada
  idioma, una tabla de pares (dirección del texto en inglés, dirección de la traducción) y los textos traducidos.
  Ese archivo es generado; no se edita a mano.
- `tables.inc` se incluye al final de `data/event_scripts.s`, que es donde viven las etiquetas de los diálogos,
  así puede nombrarlas aunque no sean globales.
- Tras enlazar la ROM, `tools/kuronia/sort_translations.py` ordena cada tabla por dirección dentro del `.gba`
  (las localiza por las marcas `KTRTABLE` y `KTRTBEND`). El `Makefile` lo ejecuta solo.
- En el juego, `Tr()` (`src/kuronia_lang.c`) busca el texto en la tabla ordenada por mitades. Con 10 000
  traducciones son unas 14 comparaciones por texto, así que no se nota.
- Los textos que no están en la ROM (los que se arman en memoria) se devuelven tal cual sin buscar.

## Probado y no probado

Probado en el emulador:

- La pantalla de idioma al arrancar, elegir español y elegir inglés.
- Menú de pausa en español (opciones, «6 en equipo», Nv, DEB).
- Guardar en español: pregunta, aviso de sobrescribir, «guardó la partida», JUGADOR / MEDALLAS / TIEMPO, SÍ / NO.
- El idioma se guarda con la partida y el siguiente arranque ya no pregunta.
- SELECT mantenido al arrancar vuelve a preguntar.

No visto en pantalla:

- Los carteles y diálogos de Pueblo Raíz Chica que están traducidos. Comprobado solo sobre la ROM: sus
  direcciones están en la tabla y usan el mismo camino que los mensajes de guardado.
- Mensajes de combate (no hay ninguno traducido todavía).
- Partida nueva desde cero eligiendo idioma.
