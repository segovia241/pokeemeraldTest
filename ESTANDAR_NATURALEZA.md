# Estándar de naturaleza de Hoenn

Noom (24 dic 2026): «debemos tener un estándar de naturaleza, asegurar que el resto de mapas siga ese estándar». Es lo que aprobó en la
Ruta 101 y Villa Raíz. **Todo mapa de Hoenn se pinta con `tools/kuronia/valle/nature_standard.py` (`Mundo`)**, no a mano ni con otras piezas.
Lámina: `previews/mapa/estandar_naturaleza.png`. Los mapas de estaciones (otoño, nieve, cerezos, costa) llevan su propia paleta y quedan fuera.

| Elemento | Cómo es | Reglas |
|---|---|---|
| Césped | Magiscarf, verde (142,204,120) | uno solo; sin manchas de otro verde |
| Tierra | arena clara con borde de césped | manchas de 2×2 o más, sin cuellos por una esquina; las migas de menos de 6 casillas se quitan |
| Hierba alta | verde azulado, borde ondulado | manchas unidas; nada de casillas sueltas ni adornos |
| Roca | tono **C2** (luz cálida, sombra fría) | muros de dos filas de cara; escalones del contorno de 2 filas o más; en el bosque el muro se mete detrás del primer árbol |
| Escalera | peldaños del tono de la roca | 3 o 4 casillas de ancho |
| Repisa de salto | roca del muro, pieza entera | puntas redondas a los dos lados, 3 casillas o más; ni rampitas, ni codos a la vista, ni extremos cortados tras un tronco |
| Agua | azul (70,166,208) con fondo visible | la orilla es la misma roca; de frente ocupa 2 filas sólidas, de lado y por detrás se puede pisar; rocas del mismo tono C2 |
| Bosque | árbol grande de las Rutas 102/103 | dos tonos por grupos; en cuadrícula de 2×2; sombra honda entre cuatro árboles, césped en el borde |
| Pino fino | mismos dos tonos | suelto o en grupos cortos, no más de dos en columna |
| Cosas | tronco, tocón, rocas, agujas, flor alta, cartel verde | nunca apiladas; una roca grande no toca a otra |
| Detalles | flores, matas, piedritas, setas | en familias de 2 a 4, lejos de puertas y personas |
| Bayas | tierra ovalada con borde de césped | — |

**Ya no se usan en Hoenn:** árbol ámbar, césped de Teselia, hierba alta de hojas, roca rojiza, meseta de tierra, agua azul intenso, rocas grises de mar, flores naranjas y azules, letrero de madera.
Las casas no son naturaleza: cada pueblo conserva las suyas.

## Estado

| Mapa | Estado |
|---|---|
| Villa Raíz, Ruta 101 | en la ROM con el estándar |
| Pueblo Escaso, Ruta 102, Ruta 103 | boceto con el estándar (`previews/mapa/estandar_{escaso,ruta102,ruta103}.png`), **pendiente de aprobar**. Misma planta: puertas, letreros, personas, repisas y salidas en su sitio |

Comprobar siempre con `nature_walk_test.py`: puertas, salidas y personas alcanzables, con hierba y sin ella. En el boceto de Pueblo Escaso el arco cerraba la entrada sur: bajo un arco se pasa, solo son sólidas las patas.
Al pasarlos a la ROM: la orilla lateral y trasera de la Ruta 103 tiene que poder pisarse para entrar y salir surfeando, y la cueva y el atajo siguen con sus condiciones.
