# Mecánicas de combate: qué las enciende y cómo apagarlas durante la historia

Decisión de Noom (28 dic 2026): **todas activas** (Megaevolución, Movimiento Z, Ultraexplosión, Dinamax/Gigamax, Teracristalización),
con un solo botón sobre las placas de movimientos (`previews/menu/combate_mecanicas_boceto.png`).
Todo lo de este documento sale de **leer el código**; nada se ejecutó. Lo que no se confirmó dice «sin comprobar».

## Cómo decide el motor

- `AssignUsableGimmicks()` (`src/battle_gimmick.c`) da a cada Pokémon **una** mecánica por turno, la primera que pueda en este
  orden: Mega, Ultraexplosión, Movimiento Z, Dinamax, Tera. Cada una se usa una vez por combate y entrenador (`HasTrainerUsedGimmick`).
- Para el jugador, las cuatro llaves pasan por una sola función: `HasPlayerUnlockedGimmick()` (`src/battle_gimmick.c`), que solo mira
  si el objeto clave está en la mochila (`CheckBagHasItem`). **No hay ninguna bandera** para Mega, Z ni Ultraexplosión.
- No existe en `include/config/battle.h` un interruptor que quite una mecánica entera: solo las banderas de Dinamax y del Orbe.
- Hoy **ningún guion de `data/` entrega** Mega-Aro, Pulsera Z, Maximuñequera ni Orbe Teracristal: solo se consiguen por el menú de depuración.

## Cada mecánica

| Mecánica | Jugador: qué la hace disponible | Dónde se comprueba | Entrenadores rivales |
|---|---|---|---|
| Megaevolución | `ITEM_MEGA_RING` en la mochila + megapiedra equipada (o el movimiento de la megaevolución «por deseo», Rayquaza); sin cristal Z equipado | `CanMegaEvolve()`, `src/battle_util.c` | no se les pide el aro: basta que su Pokémon lleve la megapiedra en `src/data/trainers.party`. Cuándo la usa la IA: sin comprobar |
| Ultraexplosión | `ITEM_Z_POWER_RING` + Necrozma fusionado con su cristal Z | `CanUltraBurst()`, `src/battle_util.c` | igual: el objeto equipado. Sin comprobar la IA |
| Movimiento Z | `ITEM_Z_POWER_RING` + cristal Z equipado + un movimiento del tipo del cristal (o el exclusivo). Nunca en Zona Safari ni en el tutorial de captura | `CanUseZMove()`, `IsViableZMove()`, `src/battle_z_move.c` | el cristal equipado; la IA decide con `ShouldUseZMove()` (`src/battle_ai_util.c`) |
| Dinamax / Gigamax | `ITEM_DYNAMAX_BAND` + **bandera `B_FLAG_DYNAMAX_BATTLE` puesta** (`FLAG_UNUSED_0x024`) + sin megapiedra ni cristal Z + especie no vetada (`isDynamaxBanned`). Gigamax: lo mismo y factor Gigamax en el Pokémon | `CanDynamax()`, `IsGigantamaxed()`, `src/battle_dynamax.c` | solo en combates contra entrenador y solo los Pokémon con `Dynamax Level` o `Gigantamax` en `trainers.party` (`shouldUseDynamax`, `src/trainer_util.c`). **A ellos no se les mira la bandera** |
| Teracristalización | `ITEM_TERA_ORB` + orbe cargado: bandera `B_FLAG_TERA_ORB_CHARGED` (`FLAG_UNUSED_0x025`), o `B_TERA_ORB_ALWAYS_CHARGED`, o la bandera `B_FLAG_TERA_ORB_NO_COST` (hoy 0) + sin megapiedra ni cristal Z | `CanTerastallize()`, `IsTeraOrbCharged()`, `src/battle_terastal.c` | solo los Pokémon con `Tera Type` en `trainers.party` (`ShouldTrainerBattlerUseGimmick`). No gastan el orbe |
| Regresión primigenia | Groudon con Prisma Rojo, Kyogre con Prisma Azul: automática al entrar, sin llave ni botón | `src/battle_util.c:4831` | igual |

El orbe se **carga** al curar el equipo si el jugador lo tiene (`HealPlayerParty`, `src/script_pokemon_util.c:49`) y se **gasta** al
teracristalizar (`ActivateTera`). Los Pokémon del jugador tienen teratipo siempre (dato `MON_DATA_TERA_TYPE`); cómo se asigna al crearlos: sin comprobar.

## Por qué Dinamax es inalcanzable hoy, y qué cambiar para «todas activas»

1. La bandera `FLAG_UNUSED_0x024` no la pone ningún guion ni ningún `.c` (búsqueda en `src/`, `data/`, `include/`).
2. Además se **borra al perder** un combate: `Overworld_ResetBattleFlagsAndVars()` (`src/overworld.c:466`), porque `B_RESET_FLAGS_VARS_AFTER_WHITEOUT` es `TRUE`.
   El motor la piensa como permiso por zona o por combate (estadios), no como desbloqueo permanente.
3. Nadie entrega la Maximuñequera.

Para que quede activa siempre hay dos caminos (fase B, toca `src/` o `include/`):
- **Recomendado:** que el guion que entrega la Maximuñequera haga `setflag FLAG_UNUSED_0x024` y quitar la línea 466 de `overworld.c`
  (o poner `B_RESET_FLAGS_VARS_AFTER_WHITEOUT` a `FALSE`, que también deja de reiniciar las demás banderas y variables de combate de esa función). Así la bandera sigue sirviendo para apagarla por tramos.
- Alternativa: quitar la comprobación de la bandera en `CanDynamax()`; se pierde el interruptor.

## Apagar y encender por tramos de la historia

Con el motor como está, lo único que un guion puede tocar es el objeto clave (y las dos banderas que ya existen):

| Para prohibir… | Hoy, sin tocar el motor | Con el cambio propuesto abajo |
|---|---|---|
| Megaevolución | `removeitem ITEM_MEGA_RING` / devolverlo con `additem ITEM_MEGA_RING` | `setflag FLAG_KURONIA_NO_MEGA` / `clearflag` |
| Movimiento Z **y** Ultraexplosión (comparten llave) | `removeitem ITEM_Z_POWER_RING` / `additem ITEM_Z_POWER_RING` | `setflag FLAG_KURONIA_NO_Z` / `clearflag` |
| Dinamax y Gigamax | `clearflag FLAG_UNUSED_0x024` / `setflag FLAG_UNUSED_0x024` (ya funciona así) | lo mismo, o `FLAG_KURONIA_NO_DYNAMAX` |
| Teracristalización | `clearflag FLAG_UNUSED_0x025` (descarga el orbe), pero **vuelve a cargarse en cuanto el jugador cura al equipo**; fiable solo `removeitem ITEM_TERA_ORB` | `setflag FLAG_KURONIA_NO_TERA` / `clearflag` |
| Todas a la vez | las cuatro líneas de arriba | `setflag FLAG_KURONIA_NO_GIMMICKS` |

Órdenes de guion (existen en `asm/macros/event.inc`): `setflag`, `clearflag`, `additem ITEM, 1`, `removeitem ITEM, 1`, `checkitem ITEM`.

**Cambio propuesto (fase B, barato):** un `switch` más en `HasPlayerUnlockedGimmick()` que devuelva `FALSE` si la bandera de esa
mecánica está puesta. Es una función y cubre al jugador en las cinco, porque `CanMegaEvolve`, `CanUltraBurst`, `CanUseZMove`, `CanDynamax` y
`CanTerastallize` ya la llaman. Hacen falta banderas con nombre en `include/constants/flags.h`; están **libres** (solo aparecen en su
propia definición) `FLAG_UNUSED_0x026` a `FLAG_UNUSED_0x02B`. Ocupadas: 0x020 a 0x022 (DexNav), 0x023 (Repartir Exp.), 0x024 (Dinamax), 0x025 (orbe).
Ventaja frente a quitar el objeto: el jugador no ve desaparecer un objeto clave de la mochila, y no hay que recordar devolverlo.

**Qué pasa con un Pokémon que ya lleva el objeto** (megapiedra, cristal Z) cuando la mecánica está apagada:
- No pasa nada al objeto: se queda equipado y el Pokémon combate normal; simplemente `usableGimmick` queda en ninguna y START no hace nada.
- Pero la megapiedra o el cristal Z **siguen bloqueando Dinamax y Tera** en ese Pokémon (`CanDynamax` y `CanTerastallize` miran el objeto equipado,
  no si la mecánica está permitida). Un Pokémon con megapiedra en un tramo «sin megas» tampoco podrá teracristalizar.
- Un cristal Z equipado sigue impidiendo megaevolucionar (`CanMegaEvolve`).
- Si se apaga a mitad de combate: sin comprobar (el motor recalcula `usableGimmick` con `AssignUsableGimmicks`; no miré en qué momentos).

**Los rivales no se apagan con nada de esto.** Sus mecánicas vienen de `src/data/trainers.party` (objeto equipado, `Dynamax Level`,
`Gigantamax`, `Tera Type`): en un tramo sin megas, los entrenadores de ese tramo no deben llevarlas en su ficha.
Combates múltiples con compañero: el compañero no pasa por la comprobación de la mochila (`BATTLE_TYPE_MULTI`, posición derecha); sin comprobar más.

## Plan de la fase B: un botón para todas

1. **`src/kuronia_battle_mega.c` → el botón de cualquier mecánica.** `KuroniaMega_Set(shown, on, stone)` pasa a recibir la mecánica
   (`enum Gimmick`) y el objeto del icono. Cambian: `gKBattle_MegaEvolve` (una cadena global por mecánica, con su texto en `translations/es.txt`:
   Megaevolucionar, Ultraexplosión, Movimiento Z, Dinamax, «Tera» + nombre del tipo), `LoadColors()` (tinte por mecánica, los de Tessera:
   Mega y Ultra (0.5, 1, 1), Z (0.75, 1, 0.5), Dinamax (1, 0.5, 0.5), Tera (0.8, 0.65, 1); también el color de las ondas `C_RING`) y `Draw()`
   (ancho del icono: megapiedra 14 px, cristal Z 24 px; `sMegaStoneShape` solo vale para megapiedras, hace falta la silueta de cada icono para las ondas).
   Riesgo: el icono es un sprite de objeto de 32×32 dibujado desde (5, 5); Maximuñequera y Orbe miden unos 21 px y **no caben** en la barra de 14:
   piden un dibujo nuevo de 14×14. `MAX_RING_PIXELS` (1200) puede quedarse corto con iconos más anchos: medirlo.
2. **`KuroniaMegaSync()` (`src/battle_controller_player.c`)**: en vez de `usableGimmick == GIMMICK_MEGA`, cualquier mecánica usable y no gastada;
   para Movimiento Z, además `gBattleStruct->zmove.viable` (solo cuando el movimiento bajo el cursor tiene versión Z, como hace START). Icono: el objeto
   equipado para Mega, Z y Ultra; `ITEM_DYNAMAX_BAND` y `ITEM_TERA_ORB` para las otras dos. Tera: el tipo sale de `GetBattlerTeraType()`.
   Riesgo: el botón aparecerá y desaparecerá al mover el cursor en Z; comprobar que no parpadea (hoy `KuroniaMega_Set` no redibuja si nada cambia).
3. **Vista Z en nuestras placas.** Hoy la pinta el motor (`MoveSelectionDisplayZMove`, `src/battle_z_move.c`) con `BattlePutTextOnWindow` sobre
   las ventanas de las placas y queda mal. Sustituirla por una función nuestra en `battle_controller_player.c`: la placa elegida, encendida, con el
   nombre del movimiento Z (`PrintKuroniaMoveName`, ajuste a 78 px) y «PP 1/1»; las otras tres apagadas y sin texto; en la banda, potencia Z
   (`GetZMovePower`) o el efecto Z de un movimiento de estado, con cadenas traducibles en lugar de «TYPE/» y «Power:». Hay que tocar también
   `ReloadMoveNames()` y `KuroniaMoves_Redraw()` (que hoy no repone la vista Z).
   Riesgo: los nombres Z largos (exclusivos) en 78 px; los textos de efecto Z están como `static` en `battle_z_move.c` y hay que hacerlos globales para traducirlos.
4. **Color de placa con Dinamax y Tera.** `sKuroniaPlateType[]` se llena con el tipo del movimiento base en `MoveSelectionDisplayMoveNames()`:
   usar el tipo del Movimiento Dinamax (Maxibarrera es Normal) y el teratipo en Teraexplosión, igual que ya hace la banda (`MoveSelectionDisplayMoveType`).
5. **Esconder el disparador viejo.** `CreateGimmickTriggerSprite()` se sigue llamando (final de `battle_controller_player.c` y `TryChangeZTrigger`).
   Lo más seguro: dejar de crearlo y conservar `triggerSpriteId = 0xFF`; `HideGimmickTriggerSprite` y `DestroyGimmickTriggerSprite` ya comprueban ese valor,
   pero `ChangeGimmickTriggerSprite(gBattleStruct->gimmick.triggerSpriteId, …)` se llama **sin comprobarlo** en START y en B (`HandleInputChooseMove`):
   con 0xFF escribiría fuera de `gSprites`. Hay que proteger esas dos llamadas.
6. **Marcas en la caja de vida** (Mega, Dinamax, teratipo, α/ω): `sIndicatorPositions` (`battle_gimmick.c`) son las del motor sobre nuestra placa;
   `KuroniaDrawNameStrip` ya deja el hueco de «Lv.». Capturar las cinco y recolocar. Dinamax además multiplica los PS: mirar la barra y los números.
7. **Banderas de historia**: el `switch` en `HasPlayerUnlockedGimmick()` y los nombres en `flags.h` (apartado anterior); quitar el borrado de la bandera de Dinamax.
8. **Pruebas** (añadir a `probar.py`, no a mano): un combate por mecánica en individuales y uno en dobles con dos Pokémon que puedan (solo uno por turno),
   elegir objetivo y volver con B con el botón encendido, panel de datos (R) con un Pokémon dinamaxizado y otro teracristalizado.

Riesgos generales: paleta de fondo 10 compartida con el menú de estado (hoy no coinciden en pantalla); en inglés «Mega Evolve» y «Ultra Burst» caben,
el resto sin medir; nada de lo anterior se ha visto en el emulador.
