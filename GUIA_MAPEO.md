# Guía de mapeo

El manual para cada mapa nuevo. Se lee entero antes de empezar y se comprueba con la lista del final. De dónde sale cada regla, los casos
y las fuentes: `GUIA_MAPEO_HISTORIAL.md`. El proceso (permisos, bocetos, paso a la ROM): `PASOS_MAPA_NUEVO.md`.

![Las reglas en imágenes](previews/mapa/guia_reglas.png)

## 1. Las ocho ideas

1. **La piedra y el agua mandan; lo demás obedece.** Se dibujan primero y el bosque, el camino y la hierba se acomodan a ellas.
2. **Todo tiene un porqué que se ve.** El agua cae porque ahí hay una pared; el lago no se heló porque cae la cascada; hay leña porque hay casa.
3. **Irregular alrededor, ordenado en un solo sitio.** El único lugar simétrico del mapa es su hito, y destaca justo por eso.
4. **El camino se insinúa.** Se ve por dónde ir sin una cinta que lo una todo.
5. **Subir cuesta, bajar es rápido.** La hierba obliga y el salto recompensa.
6. **Un color domina y otro contrasta.** El acento es poco y está contado.
7. **Cerrado, no abierto.** El bosque y la roca llenan; lo que se pisa es lo que queda entre ellos, no al revés.
8. **La vida la ponen las piezas**, no los personajes: huerto, leña, banco que mira al agua, cerca, farol, ruina.

## 2. Antes de dibujar: cinco respuestas

- ¿Qué lugar es, en una frase? («Un arroyo baja a saltos por una colina y junto a él alguien cuida cerezos».)
- ¿Cuál es el hito? Uno solo, visible desde lejos, cerca del centro o al final de la subida.
- ¿Cuál es el eje? Un río, un lago o una ladera que cruce el mapa en **diagonal**, no paralelo al borde.
- ¿Por dónde se entra y se sale, y qué premio hay fuera de la ruta?
- ¿Qué lo hace distinto del mapa anterior? No repetir composición: valle con río, lago con isla, arroyo en saltos…

**Pueblo o ruta.** Lo que sigue es para rutas y zonas naturales. En un pueblo cambia esto: sin hierba alta ni matas parecidas; el camino sí es continuo y
une puertas; casas desalineadas 1-2 casillas, con bosque o cerca a la espalda; una altura es una pared de roca, no un salto; tamaño del original.
Pasar `revisar(globals(), pueblo=True)`. Además: **el mapa mide lo que piden sus casas**: tres edificios caben en 32 × 28; si sobra sitio se recorta el mapa, no se rellena con adornos ni con casas de más; **una plaza de camino une las casas**, no un río que las separe (Noom lo quitó: «quita río y puentes»); el agua, si hay, es un estanque con el hito dentro, cada casa cuenta quién vive ahí (leña, huerto,
muestras de hierba cercadas) y el camino da una vuelta completa. Puertas, salidas y activadores del mapa original se fijan primero y todo se dibuja alrededor.
El camino no pisa las esquinas de una orilla: rompe la pieza.

**El camino de un pueblo es suelo pisado, no una tubería** (Noom: «nuestros caminos son muy poco naturales»):

- El ancho cambia sin parar: 2 casillas en la entrada, 5 o más donde se cruza gente. Nunca un pasillo de ancho fijo.
- Cambia de dirección en diagonal, con escalones de 1-2 casillas en los dos bordes a la vez. Nada de esquinas en L.
- No se cierra en anillo alrededor de algo. Empieza en la entrada y termina en una puerta.
- Se ensancha delante de cada puerta y el césped lo muerde entre una y otra.
- Lo empuja el agua: si el estanque baja en diagonal, el camino baja con él.
- Borde oscuro y camino claro. El bosque va mucho más oscuro que el césped (cerca de 110 frente a 180, de 0 a 255): mirar siempre en grises.

## 3. Medidas

Las mide `revisar()` (`tools/kuronia/valle/map_rules_check.py`) y dice «bien» o «MAL». Son para mapas de unas 55 × 54 casillas.

| | Debe estar | Otoño 4 | Invierno 2 | Primavera 1 (rechazada) | Primavera 2 |
|---|---|---|---|---|---|
| Copas de árbol | 32-40 % (meta 35-37) | **30,5** | 33,9 | **30,2** | 35,3 |
| Agua o hielo | 10-20 % | 18,5 | 15,4 | 11,4 | 19,8 |
| Pantallas de 15 × 10 con roca u orilla | 80 % o más | **77** | 85 | **62** | 92 |
| Pared recta más larga (casillas) | 14 o menos | 11 | 13 | **16** | 12 |
| Suelo liso, de lo que se pisa | 35 % o menos | 18 | 33 | 26 | 19 |
| Hierba alta | 5-9 % | 8,9 | 6,2 | 8,6 | 7 |
| Mancha de camino más grande (casillas) | 30 o menos | **46** | 12 | 28 | 23 |
| Borde recto más largo del camino | 7 o menos | 7 | 5 | 6 | 5 |

También mide el mayor cuadrado vacío (5 × 5 o menos), las alturas (2-5), cuántas manchas de camino hay (8-20) y si la hierba toca pared, árbol o camino.
En **negrita**, lo que falla. La primavera 1 pasaba el revisor antiguo y no gustó: de ahí salieron las filas de pantallas y pared recta.

El porcentaje de hierba es sobre el mapa entero; sobre el suelo que se pisa, equivale al 18-19 % de las rutas de Adventures y Esmeralda.
**Los números encuentran fallos, no aprueban mapas.** Después se mira.

## 4. El orden de trabajo

1. **Agua.** 2. **Alturas.** 3. **Escaleras y puentes.** 4. **Hierba y saltos**, probando que cierran. 5. **Camino** en los huecos que quedan.
6. **Bosque.** 7. **Hito y objetos.** 8. **Flores, hojas, piedritas.** 9. `revisar()`, recorrido y mirar.

No se decora nada hasta que las pruebas de recorrido pasan: mover una pared después obliga a rehacer el resto.

## 5. Agua

- Ancho siempre cambiante: un río de 8-14 casillas o un arroyo de 4, con remansos de 10-14. La orilla entra o sale 1-3 casillas cada 2-4 filas.
- Escalón mínimo de orilla: **2 filas**. Con 1 no hay pieza y la pared se rompe.
- **La cascada va en las mismas filas que la cara de la pared** que tiene al lado. Es lo que más vende la altura. Mide 4 filas: borde, dos de caída y espuma.
- **Escalera de agua:** el arroyo cae una vez en cada terraza y se corre de lado en cada caída. El agua y la subida cuentan lo mismo.
- El puente nunca va encima de la caída: al menos 2 filas de agua entre los dos.
- Recorrido completo: nace, cae, se remansa, cae otra vez y sale del mapa.
- **El agua rodea algo.** Un río que abraza una loma da hito, eje y dos orillas de una vez; un estanque suelto no da nada.
- 1 o 2 islas de 3 × 4 o más; una puede llevar un árbol solo. Rocas al pie de la cascada y donde el cauce se ensancha, en pareja grande y pequeña.
- Puente donde el cauce es más estrecho y recto. Los pilares apoyan en la orilla y el empedrado sale 2-3 casillas por cada lado, deshilachado.

## 6. Alturas

- Cada altura es una máscara dentro de la anterior. La cara de roca ocupa sus dos últimas filas; el borde del fondo, un filo.
- **Diagonal cerrada:** el borde avanza 1 columna cada 1-2 filas durante 6-10 pasos. Se endereza solo donde hay escalera.
- Dos usos, y hay que elegir: **ladera** (paredes a 1-3 casillas, no se pisa entre ellas) o **terrazas** (pasillo de 3 o más, se camina). El de 2 no sirve.
- **El relieve está en casi todas las pantallas**, no en una esquina: ninguna zona de 15 × 10 toda llana salvo una o dos a propósito.
- El hito, arriba: 2 o 3 anillos de roca, escaleras en línea y el árbol o la torre en el último.
- Los contornos se siguen unos a otros, como curvas de nivel, y se aprietan hacia la cima.
- Las escaleras se alternan de lado: subir es ir y volver. Arriba siempre hay algo: cueva, fuente, vista.
- Al pie de una escalera, 2 filas de suelo o más. Junto al agua hay que contar además las 2 de la cara de roca.
- La escalera cae directo a hierba o camino, mejor encajonada entre dos paredes.
- Ni camino ni hierba se pintan sobre las esquinas cóncavas de la roca.

## 7. Hierba y saltos

- La hierba va **en el paso, de pared a pared**. Si se puede rodear, no sirve. Nunca de adorno en un claro al que no se va.
- Manchas de 3-8 casillas de lado con contorno en escalones de 1. **Un rectángulo de hierba se nota enseguida:** `rizo()` muerde el borde. Toca la roca y los troncos sin dejar hueco.
- **Salto = 3-5 casillas que tapan justo lo que la hierba deja libre.** Hierba + salto + pared (o cerca, o bosque) = todo el ancho.
- La arena pasa por debajo del salto: es la pista de que por ahí se baja.
- Prueba de cada salto: se baja sin hierba (sí), se sube sin hierba (**no**), se sube con hierba (sí). Los guiones la imprimen.
- El hueco traidor es el corredor lateral: si sale por debajo del salto, lo rodea. Que salga por encima.
- El tono debe distinguirse del suelo de un vistazo: pajizo en la nieve, verde más oscuro y apagado sobre el césped.

## 8. Camino

- Cada charco tiene su propia forma. La misma «S» repetida por el mapa parece una calcomanía; `rizo()` también sirve aquí.
- **Charcos** de 3-5 casillas de ancho, contorno en escalones de 1 y puntas redondas, con 1-3 casillas de suelo entre uno y otro.
- Un charco termina donde empieza otra cosa: hierba, escalera, empedrado, puerta. Y sigue al otro lado.
- 1 casilla de suelo entre la tierra y la roca.
- Cada fila de charcos lleva a algún lado: salida, puerta, escalera, banco. Un arco sin destino es decorado.
- La excepción es el hito: ahí un anillo o una plaza entera está bien.

## 9. Bosque

- Interior en dos filas alternas: árboles cada 2 casillas y la fila siguiente corrida 1. Se mezclan 2-3 tamaños de la misma especie.
- El borde entra y sale; en la fila de delante alternan grande y pequeño. Ningún borde recto de más de 8.
- Fuera de la masa, **racimos de 3 a 6** y algún árbol fino suelto. Los racimos siguen la pared y la orilla y las tapan en parte.
- **La especie significa algo:** la de color sigue el agua o rodea el hito; la oscura marca la roca; la nevada, la altura. Repartidas al azar o a
  cuadros, se ven como manchas.
- El cambio entre especies es gradual: 1 distinta de cada 7 antes de cambiar del todo.
- Las copas miden 3-4 filas: un bosque tapa lo que tenga 3 filas por encima de su pie. Dejar ese aire delante de puertas, escaleras y cercas.

## 10. Hito y objetos

- Un hito grande (torre, árbol viejo, puente) con **sitio alrededor** y lo único simétrico del mapa: anillo, faroles en pareja, flores en las esquinas.
- **Repetir una pieza grande para marcar un recorrido:** un torii por cada escalera dice «sigue subiendo» sin camino pintado. Tres o cuatro, a distancias
  distintas, y el último el más grande.
- Uno o dos lugares menores, lejos del hito y entre sí: ruina, huerto, fuente seca, mirador.
- Los objetos cuentan una costumbre: leña y barril junto a la casa, brotes en unas camas y tierra en otras, banco de cara al agua, faroles donde el camino dobla.
- Un objeto puede trabajar: la cerca del huerto también cierra el lado del salto.
- Las rocas van en las juntas: pie de la pared, esquina, orilla. Nunca en medio de la arena.
- Flores en familias diagonales de 2-4 del mismo color, a 5 casillas de la siguiente familia. Pétalos u hojas solo bajo su árbol.

## 11. Color y estación

La estructura no cambia con la estación; cambia la piel.

| | Domina | Contrasta | Acento contado | Cuidado con |
|---|---|---|---|---|
| Otoño | naranja y rojo de las copas | agua verde azulada | pinos grises junto a la roca | suelo y camino se parecen: el borde del charco lo salva |
| Invierno | blanco del suelo | roca y tierra oscuras | torii y dos o tres árboles rojos | la tierra grita: charcos de 6-12 casillas |
| Primavera | rosados, en dos tonos y uno mezclado | césped cálido y agua celeste | pinos grises y verdes solo en la roca alta | el verde y la hierba, si son vivos, gritan más que las flores |

- **Cambiar de ambiente es cambiar el suelo.** Es lo que más superficie ocupa: con césped, un bosque de cerezos sigue siendo «primavera verde»; con suelo de
  pétalos, es sakura. Se recolorean a la vez suelo, borde de la roca, borde del camino, sombra de los árboles y hierba; si uno queda verde, canta.
- La hierba alta no puede parecerse al camino: en suelo rosado, el pajizo se leía como tierra. Malva apagado, un punto más oscuro que el suelo.
- **La estación manda en el bosque entero.** Un árbol de color aquí y otro allá sobre un bosque verde no es primavera: es verano con adornos.
- El bosque necesita dos tonos del mismo color y uno mezclado, alternados. Con uno solo queda plano.
- **Comprobar en grises:** bosque oscuro, suelo medio, camino claro. Contraste de luz entre 0,11 y 0,15; en la nieve sube a 0,22.
- Un árbol de otro color suelto en una masa parece un error, no un detalle.
- Hielo en tres capas: rayado en la orilla (1 casilla como mínimo), celeste y agua abierta.

**Sakura** (cerezos sin verde): domina el rosado en dos tonos y uno mezclado sobre suelo rosa empolvado; contrasta el agua azul; el acento contado es el
rojo de los torii (cuatro); la piedra gris descansa la vista. Pétalos caídos en cuatro tiles: muchos bajo la copa, ninguno a 4 casillas. En el agua se juntan en la orilla.

- **Una familia de colores por mapa.** Antes de pintar se eligen cinco: piedra, suelo, bosque, agua y acento, y todos se acercan entre sí. En la isla del faro:
  crema, salvia, verde azulado, turquesa y rosa. Los colores de fábrica de la hoja, juntos y sin tocar, se ven chillones.

## 12. Costa

- **Tres bandas:** acantilado, arena y mar. La arena sigue la pared y cambia de ancho entre 3 y 9 casillas; en algún tramo desaparece y la roca cae al agua.
- **El fondo se ve:** dos escalones sumergidos, a unas 2 y 5 casillas de la costa, que copian su contorno. Es lo que da profundidad; sin ellos el mar es una mancha lisa.
- Una bahía grande con entrante, un cabo con el hito y una cala pequeña al otro lado. El muelle nace en la arena y apunta al centro.
- El mar ocupa 24-45 %. Árboles y hierba se cuentan sobre la tierra; la arena libre no cuenta como vacío, pero lleva una escena cada 10 casillas.
- Bosque de dos tonos alternados de un mismo color. Tres verdes salpicados al azar hacen ruido (caleta del faro, rechazada).
- **El hito manda desde el agua:** faro en una isla de dos o tres anillos, un puente a cada orilla y el muelle enfrente. Tierra firme, solo un marco.

**La arena (se viste en este orden):**

1. Arena mojada: franja más oscura de una casilla que sigue la orilla, sin ruido, para que los tiles se repitan.
2. Ondas del viento en grupos de dos a cuatro casillas, nunca sueltas ni por toda la playa.
3. Línea de marea a dos casillas del agua: algas, conchas y piedritas.
4. Matas de duna donde la arena toca la roca.
5. Huellas que van de la entrada a lo que hay que ver.
6. Dos o tres escenas pequeñas (sombrilla y toalla, poza, castillo), con arena libre entre ellas.

En el agua: matas en grupos de dos a cuatro y pocas; muchas y en fila parecen una rejilla. Los restos (postes, maderos, columnas) cuentan qué hubo ahí.
Tras añadir detalle, volver a pasar `llega()`: una roca o una estatuilla puede cerrar el único paso.

## 13. Límites de la GBA

- La pantalla son 15 × 10 casillas: cada una debe tener algo que ver, y se juzga a ese tamaño.
- 1.024 tiles de 8 × 8 por mapa (512 + 512) y 13 paletas de 16 colores. Los bocetos se pasan (el de otoño, cerca de 1.300 contando suelo y objetos por separado).
- Ahorra: bosque con patrón que se repite cada 4 casillas, todo sobre la cuadrícula de 16, formas que dependan solo de las ocho casillas vecinas.
- Al pasar a la ROM: puertas, escenas y disparadores (historial §11).

## 14. Lista final

- [ ] `revisar()` sin ningún «MAL», o el motivo escrito.
- [ ] Se llega a pie a cada zona y cada salto pasa sus tres pruebas.
- [ ] `MAL` puesto vacío: ningún objeto sobre roca, hierba, camino u otro objeto.
- [ ] Tres recortes de 15 × 10 al azar: ¿se entiende qué pasa en cada uno?
- [ ] Hito visible, con aire, y nada que lo tape.
- [ ] Ninguna puerta, escalera, cerca ni camino tapado por copas.
- [ ] Ninguna cascada sin su pared, ningún camino sin destino, ningún objeto sin motivo.
- [ ] Ninguna pieza cortada: orilla, esquina de roca, copa en el borde.
- [ ] Contraste en grises correcto.
- [ ] Mirado al lado de la referencia y del mapa anterior: ¿es distinto?, ¿qué hace mejor el otro?
- [ ] Lo nuevo que se aprendió, escrito aquí en su sección, y el caso en el historial.

**No se entrega con nada en rojo.** Si falla el bosque o el relieve, no es un detalle: es el césped abierto otra vez. Se rehace el plano antes de enseñarlo.

## 15. Cuando un mapa no convence

Así se pasó del arroyo rechazado a la isla del cerezo (aprobada: «me gustó»). No se parcha: se diagnostica y se vuelve a empezar por el plano.

1. **Ponerlo al lado de la referencia, en pequeño.** A ese tamaño no se ven los detalles, solo las masas: cuánto bosque, cuánto vacío, dónde cae el ojo.
2. **Decir en una frase qué falla.** «Es un césped con cosas encima». Si la frase habla de un objeto, no es la causa; si habla de masas, sí.
3. **Decidir si se arregla o se rehace.** Color, bordes y adornos se arreglan. Composición, relieve y proporción de bosque se rehacen.
4. **Elegir un solo protagonista** y un plano que lo enmarque. En la isla, el río rodea la loma y todo mira al árbol.
5. **Cambiar las masas en este orden:** cerrar con bosque → dar relieve a casi todas las pantallas → quitar rectas → colores.
6. **Bajar el volumen de lo que no importa.** Lo vivo se reserva para el protagonista: el césped, la hierba y la roca se apagan un punto.
7. **Pasar las pruebas** y mirar cada fallo de recorrido antes de decorar.
8. **Enseñarle al revisor lo que no vio.** Si el rechazado pasaba, falta una medida: se busca un número que lo separe del aprobado.
9. Apuntar en el historial la tabla «qué fallaba → qué se hizo».

## 16. Lo que premian los concursos

De los jurados y votantes de Whack a Hack, PokéCommunity y Eevee Expo (enlaces en el historial §22).

- Esto se suma **después** de la composición, nunca en su lugar: una alfombra tendida no salva un mapa vacío.
- **Una situación por pantalla.** Al recortar cualquier trozo de 15 × 10 debe entenderse qué pasa ahí: alguien colgó una alfombra, la carga espera al barco.
- **Se nota por dónde se pisa y por dónde no.** Dos aguas o dos suelos parecidos con distinto uso es la queja más repetida.
- **Nada sin función:** un lago que no se usa, una cascada que no lleva a nada o un rincón sin premio restan. Pocos focos: uno grande y dos menores.
- **Tamaño justo.** A muchos les pidieron recortar el mapa. Entradas largas y vacías, fuera.
- Restan: mapa vacío o monótono, trazado cuadrado o simétrico, tiles sin tocar, piezas de otro estilo, luz incoherente, adornos de relleno.
- Suman: idea propia, armonía de paletas, tiles editados, hierba con forma natural, desnivel bien usado, y enseñar algo al jugador sin decírselo.

## 17. Lo que aún no sabemos hacer bien

- Las orillas del hielo, que salen rectas.
- Noche, cueva y ciudad: sin estudiar.
- Premios fuera de la ruta: hay desvíos, pero todavía no decidimos qué se encuentra en cada uno.
- Pasar uno de estos mapas a la ROM dentro del límite de tiles.

## Mirar desde el jugador (28 dic 2026)

Noom: «si bien de lejos el mapa puede parecer bien, lo que importa más es lo que ve el player». Un mapa se juzga desde cada casilla que se
pisa, con lo que cabe en pantalla (15 × 10 casillas), no desde la vista entera.

- `python3 tools/kuronia/valle/world/pov.py [mapa]` se para en cada casilla a pie, mira la pantalla desde ahí y cuenta el suelo pelado
  (césped o camino sin nada encima ni nadie). Deja `previews/mapa/pov_<mapa>.png`: el mapa coloreado de verde a rojo y las seis vistas más
  peladas tal como salen en pantalla, con el suelo pelado marcado en rojo.
- Ninguna vista pasa del 45 % pelado. Las más peladas se arreglan primero, y de cada una se dice qué se le pone: algo que tape (árbol, roca,
  valla), algo que se use (banco, cartel, baya, objeto) o alguien.
- Se hace con el boceto antes de pedir la aprobación y otra vez con el mapa en la ROM.

## Pueblos: cotejo (28 dic 2026)

El boceto 4 del primer pueblo se enseñó con fallos que esta guía ya describía, y Noom lo devolvió: «falta arreglar demasiado el mapa… deberías
estar siempre cotejando tu guía de mapeo». Qué falló y qué regla lo decía:

| Qué se veía | Regla que ya lo decía | Cómo se mide ahora |
|---|---|---|
| El camino era una sola masa beige | §2: suelo pisado, ancho que cambia, no una cinta | camino en la vista que más tiene: 45 % o menos |
| Casas en dos filas | §2: casas desalineadas | ninguna pareja de puertas en la misma fila ni columna |
| Estanque de esquinas rectas | §5: la orilla entra o sale cada 2-4 filas | orilla recta más larga: 8 o menos |
| Pared de la terraza recta | §3 y §6: diagonal cerrada | pared recta más larga: 14 o menos |
| Bosque como muro parejo | §9: racimos fuera de la masa | pinos y árboles sueltos entre las casas (a ojo) |
| Adornos que «no cupieron» | §14: `MAL` puesto vacío | adornos sin sitio: 0; cada pieza busca el hueco libre más cercano |
| Flores de una en una | §10: familias diagonales de 2-4 | se colocan por familias (`FAMILIAS`) |

**Regla nueva:** el guion de cada pueblo lleva su `coteja()` (plantilla: `tools/kuronia/valle/first_town_sketch_5.py`) y se ejecuta en cada
pasada junto a `revisar()`. Un boceto no se envía con ningún «MAL» en ninguno de los dos, ni con una lista de «fallos conocidos» de
composición: eso se arregla antes. Lo que no se pudo poner se dice, pero no se cuenta como adorno puesto.

- Un brazo de camino tiene **dos filas o dos columnas** de fondo; con una sola no se dibuja y la puerta queda sin camino.
- La casilla de la puerta es la fila más baja de la casa: la imagen se ancla en `(y + 1) × 16`.
- Antes de colocar adornos se construye el mapa sin ellos y se mira qué casillas quedan libres (`coloca()`); no se colocan a ciegas.
- El clima es una paleta propia, color por color (`frio()`, `cold_palette.json`), no un filtro sobre la imagen.

## Pueblos: lo que marcó Noom (28 dic 2026)

Sobre el boceto 5 del primer pueblo, que pasaba `revisar()` y `coteja()`, Noom marcó diez sitios («corrige y documenta para que no vuelva a
ocurrir nunca más»). Pasar las medidas no bastó: faltaban estas, y faltaba **mirar la hoja ampliada, vista por vista, antes de enviarla**.

| Qué marcó | Por qué pasó | Regla | Medida en `coteja()` |
|---|---|---|---|
| Trozos de pared sueltos entre árboles; un árbol encima de la pared | El bosque se sembró sin mirar la pared | Nada crece sobre la cara de una pared: ni árboles cuya copa la tape desde abajo (hasta 5 filas), ni encima a menos de 3 | árboles sobre la cara de la pared: 0 |
| La pared se acaba junto a la escalera | La escalera estaba en la punta de la pared | La escalera va **dentro** de la pared, con roca a los dos lados; una terraza es una sola pared de borde a borde del mapa | (a ojo) |
| La punta de la pared, cortada contra el bosque | Lo mismo | Donde la pared llega al borde, una roca grande la remata; no un árbol encima | (a ojo) |
| Caminos rectos como tubos y esquinas en L | El camino se escribió por filas, a mano | El camino se **genera caminando** de puerta a puerta (`camino()`): dos casillas de ancho, tres a ratos, con desvíos de una casilla | borde recto del camino: 7 o menos |
| Un trozo de camino que no lleva a nada | Brazos de una fila, que no se dibujan y dejan trozos sueltos | Todo el camino es una sola pieza (la terraza aparte) y todo tiene dos casillas de fondo | trozos de camino: 2 o menos; casillas sin dos de fondo: 0 |
| El camino pasa bajo la casa y no llega a la puerta | La casa se ancló una fila mal | Delante de cada puerta, una losa de camino de 3 × 2 centrada en la puerta | puertas sin camino delante: 0 |
| Una casa sin camino | Lo mismo | Lo mismo | Lo mismo |
| Césped vacío con una flor suelta | Se dejó «terreno» que nadie usa | Lo que no es camino, terreno de una casa u orilla, es bosque; las flores van en familias | (a ojo, con `pov.py` en la ROM) |
| Casas de otro estilo | Se buscaron modelos distintos en vez de coherentes | En un pueblo, todas las casas son de la misma familia de modelos (las de Villa Raíz y Pueblo Escaso) | casas de otro estilo: 0 |

**Antes de enviar un boceto de pueblo:**

1. `revisar()` y `coteja()` sin «MAL».
2. Abrir la hoja **final** ampliada y recorrer cada vista buscando justo lo de esta tabla. Si la hoja cambió después de mirarla, se mira otra vez.
3. Si algo sigue fallando, se dice cuál y no se pide aprobación: se pide criterio.
