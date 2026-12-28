# Inventario de interfaces

Sale de buscar en `src/` todo archivo que abre una pantalla (`SetMainCallback2`) o crea una ventana, no de memoria (24 dic 2026).
Los bocetos están en `previews/menu/<nombre>_boceto.png`; los dibujan `tools/title_mock/ui_mocks.py` y `ui_mocks2.py`.

**Estados:** *hecha* = ya rehecha en la ROM según `CLAUDE.md` · *boceto* = dibujada, sin aprobar · *hereda* = usa una pieza o pantalla ya
rehecha o bocetada · *no se usa* = está en el código, pero el juego no llega a ella · *sin interfaz* = solo escena, sin menús.

## Orden de trabajo: primero la historia

Noom (24 dic 2026): los bocetos le gustan y se guardan para revisarlos luego; antes van las que más se usan y hacen avanzar la historia.

1. Hechas: `reloj`, `inicial`, `tienda` (comprar).
   La tienda es la estantería que Noom eligió y aprobó (`tienda_estanteria_boceto.png`); en la ROM, `tienda_real.png` y `tienda_mas_real.png`.
2. Siguen: `evolucion`, `pokedex` (lista, ficha y registro nuevo), `mapa` y Volar, `cartel_zona` (falta que elija número),
   `cajas_inclinadas` (falta que elija forma), `ventanas_mapa` (dinero), `combate_mas` (subir de nivel), `ficha`, `hall_fama`.
3. Después, el resto.

## Hechas

| Interfaz | Archivos |
|---|---|
| Título, menú principal, idioma | `title_live.c`, `title_screen.c`, `kuronia_main_menu.c`, `main_menu.c`, `kuronia_lang.c` |
| Pausa y guardado | `start_menu.c`, `kuronia_pause.c`, `kuronia_save.c` |
| Mochila | `item_menu.c`, `kuronia_bag.c` |
| Equipo y resumen | `party_menu.c`, `kuronia_party.c`, `pokemon_summary_screen.c`, `kuronia_summary.c` |
| Opciones, nombres, género | `option_menu.c`, `kuronia_options.c`, `naming_screen.c`, `kuronia_naming.c`, `kuronia_gender.c` |
| Tienda (comprar), inicial, reloj | `shop.c`, `kuronia_shop.c`, `starter_choose.c`, `kuronia_starter.c`, `wallclock.c`, `kuronia_clock.c` |
| Combate | `battle_main.c`, `battle_bg.c`, `battle_interface.c`, `battle_controller_player.c`, `kuronia_battle_status.c`, `kuronia_battle_targets.c`, `reshow_battle_screen.c`, `recorded_battle.c`, `battle_setup.c`, `battle_transition.c` |
| Entreno base (sacos de X/Y) | `kuronia_training.c`; entra por «Entrenar» en `party_menu.c` |
| Diálogos, menús, Sí/No | `menu.c`, `list_menu.c`, `window.c`, `script_menu.c`, `scrcmd.c`, `kuronia_gfx.c`, `overworld.c` |

## En boceto

| Hoja | Interfaces | Archivos |
|---|---|---|
| `tienda_mas` | vender (hoy, la mochila) | `menu_specialized.c` |
| `ventanas_mapa` | dinero, fichas, puntos, nombre de quien habla, listas largas, planta, Safari, Repelente | `money.c`, `coins.c`, `field_name_box.c`, `field_specials.c`, `field_screen_effect.c`, `berry_powder.c` |
| `ficha` | anverso y reverso, también la de otro jugador | `trainer_card.c` |
| `pokedex_lista_en_rom` | **la lista ya está en la ROM** (rueda, paleta de BW2): `kuronia_pokedex.c` | `pokedex.c`, `pokedex_plus_hgss.c` |
| `pokedex_ficha`, `pokedex_stats_bw2` | **en la ROM** (28 dic 2026): INFO, ÁREA, STATS (cuatro estados), EVOL., formas, GRITO, TALLA, buscar y registro nuevo con el aspecto de la lista. Bocetos con `tools/title_mock/dex_pages_designs.py`; capturas reales `pokedex_ficha_en_rom`, `pokedex_stats_en_rom`, `pokedex_ingles_en_rom`: `kuronia_dex_pages.c` | `pokedex.c`, `pokedex_plus_hgss.c`, `pokedex_cry_screen.c`, `pokedex_area_screen.c` |
| `pokedex`, `pokedex_mas`, `pokedex_stats` | lista, ficha, área (ya en la ROM), stats en cuatro vistas (stats base, habilidades, crianza, movimientos), evoluciones en tarjetas y en lista, formas, grito, talla, buscar, menú, registro nuevo. Capturas de la de hoy: `previews/pokedex/pokedex_hoy_en_rom.png` | `pokedex.c`, `pokedex_plus_hgss.c`, `pokedex_area_screen.c` |
| `mapa` | región, de cerca, Volar, mapa de pared | `region_map.c`, `field_region_map.c`, `pokenav_region_map.c` |
| `cartel_zona` | nombre del lugar | `map_name_popup.c` |
| `pokenav`, `pokenav_mas` | menú, llamadas, datos, estado, búsqueda, cintas | `pokenav.c`, `pokenav_main_menu.c`, `pokenav_menu_handler_gfx.c`, `pokenav_list.c`, `pokenav_match_call_gfx.c`, `match_call.c`, `pokenav_conditions_gfx.c`, `pokenav_conditions_search_results.c`, `pokenav_ribbons_list.c`, `pokenav_ribbons_summary.c` |
| `dexnav` | zona y búsqueda | `dexnav.c` |
| `cajas_inclinadas` | cajas del PC | `pokemon_storage_system.c` |
| `pc_jugador` | objetos del PC | `player_pc.c` |
| `correo_frases` | cartas, buzón, frases y grupos | `mail.c`, `easy_chat.c` |
| `recordar_mov` | | `move_relearner.c` |
| `evolucion`, `huevo_guarderia` | | `evolution_scene.c`, `egg_hatch.c`, `daycare.c` |
| `intercambio` | equipos, confirmar, escena | `trade.c` |
| `bayas`, `pokecubos` | etiqueta, licuabayas, tubo, dar | `berry_tag_screen.c`, `berry_blender.c`, `pokeblock.c`, `use_pokeblock.c` |
| `concurso` | actuación, resultado, cuadro | `contest.c`, `contest_util.c`, `contest_painting.c` |
| `base_secreta` | decoración y registro | `decoration.c`, `secret_base.c`, `trader.c` |
| `casino` | tragaperras y ruleta | `slot_machine.c`, `roulette.c` |
| `frente`, `frente_mas` | pase, mapa, Fábrica, Cúpula, marcas, jueces | `frontier_pass.c`, `battle_factory_screen.c`, `battle_dome.c`, `frontier_util.c`, `battle_records.c`, `battle_script_commands.c` |
| `conexion`, `regalo` | Sala Unión, charla, conectados, resultados, tarjeta, noticias | `union_room.c`, `union_room_chat.c`, `wireless_communication_status_screen.c`, `cable_club.c`, `mystery_gift_menu.c`, `mystery_gift_view.c`, `mystery_event_menu.c` |
| `minijuegos` | Machacabayas, Dodrio, Salto, marcas | `berry_crush.c`, `dodrio_berry_picking.c`, `pokemon_jump.c` |
| `hall_fama` | | `hall_of_fame.c` |
| `sistema` | borrar, fallo al guardar, reloj, error de conexión, diploma, créditos | `clear_save_data_screen.c`, `save_failed_screen.c`, `reset_rtc_screen.c`, `link.c`, `diploma.c`, `credits.c` |
| `combate_mas` | subir de nivel, VS, Safari, grabar | `battle_script_commands.c`, `battle_main.c` |

## Heredan

| Archivo | De qué |
|---|---|
| `battle_pyramid_bag.c` | la mochila, sin bolsillos |
| `apprentice.c`, `mauville_old_man.c` | menús hexagonales y `correo_frases` |
| `pokeblock_feed.c` | escena con la banda de diálogo |
| `union_room_battle.c` | la barra común y el VS |

## Solo abren pantallas de otros

No tienen interfaz propia: `battle_controller_oak_old_man.c`, `battle_controller_opponent.c`, `battle_controller_safari.c`, `battle_frontier.c`,
`battle_special.c`, `berry.c`, `clock.c`, `ereader_screen.c`, `field_effect.c`, `hof_pc.c`, `item_use.c`, `main.c`, `pokemon.c`,
`post_battle_event_funcs.c`, `reload_save.c`, `script_pokemon_util.c`, `walda_phrase.c`

## Sin interfaz

`intro.c`, `expansion_intro.c`, `rayquaza_scene.c`, `cable_car.c`, `fldeff_flash.c`, `link_rfu_2.c`

## No se usan

| Archivo | Por qué |
|---|---|
| `oak_speech.c`, `title_screen_frlg.c`, `intro_frlg.c`, `credits_frlg.c`, `hall_of_fame_frlg.c`, `fame_checker.c`, `seagallop.c`, `map_preview_screen.c`, `trainer_tower.c` | de Rojo Fuego y Verde Hoja |
| `battle_info.c` | `B_INFO_ENABLED` está en `FALSE` |
| `bxpy_interface.c`, `mining_minigame.c` | de la expansión; ningún mapa los llama. Si se quieren usar, hay que bocetarlos |
| `quickstart.c`, `debug.c`, `battle_debug.c`, `pokemon_sprite_visualizer.c` | solo para desarrollar |
| `berry_fix_program.c` | reparador para cartuchos de Rubí y Zafiro |
