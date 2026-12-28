# NPC de Blanco y Negro

Hoja `friendly_characters.png`, enviada por Noom (extraída por Barubary: no pide crédito, sí que nadie se la atribuya).

- `bw_people.py`: qué casillas son cada persona (`SITIO`). Para cambiar a alguien, cambiar su línea y ejecutar `python3 tools/kuronia/overworld_sprites.py`.
- `roles.py`: asigna en todos los mapas el dibujo que toca a cada papel (clase del entrenador o nombre del guion). `todo.sh` lo ejecuta; se puede repetir.
- `all_maps.py [mapa]`: visita los mapas de Hoenn en la ROM (2 min) y comprueba dibujo y paleta de cada persona. Hay 16 paletas para todo: la Cúpula de Batalla llega a 16 y las rutas a 14.
- Al hacer un mapa: usar estos ids, y pasar `roles.py` y `all_maps.py <mapa>`.
- Siguen siendo de Emerald (la hoja no los trae): líderes, Alto Mando, Aqua, Magma, Norman, Blasco, Máximo, marinero, niño ninja entrenador, reporteros, bañistas con flotador y corredores.
