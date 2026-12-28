# Reglas mínimas para un agente de este repositorio

Lee esto y tu encargo (`docs/agentes/<id>.md`). `CLAUDE.md` no se lee entero: se busca en él lo que haga falta.

1. Al dueño del proyecto se le llama **Noom**, siempre. Documentos y respuestas en **español**; código, comentarios y commits en inglés.
2. **Boceto antes que ROM.** Toda interfaz empieza como hoja en `previews/menu/<hoja>_boceto.png`, hecha por un guion propio en
   `tools/title_mock/<algo>.py` (parte de `ui_kit.py`: `t`, `bar`, `sheet`, `icon`, `front`). Nada entra en la ROM sin que Noom apruebe la hoja.
3. **Persistencia de estilo.** Barra de abajo común (B «Atrás» la última a la derecha, solo se anuncian B y los atajos que no se adivinan),
   teclas con corchetes, menús con el botón de Blanco y Negro 2, tipos con las etiquetas ya hechas. Paleta por defecto: la de BW2 de la
   Pokédex (`previews/menu/paleta_bw2_boceto.png`). Si la pantalla viene de otro juego y Noom pidió su aspecto, el encargo lo dice.
4. **Que quepa de verdad**: pantalla 240×160 (útil 240×144), línea de texto 11 px, icono 32×32, sprite frontal 64×64. Di lo que no cabe.
5. **Textos por idioma**: cada cadena en español e inglés (`translations/es.txt`, cadenas globales `gK...`).
6. **Franqueza**: di qué probaste y qué no, y qué dibujaste sin referencia.
7. **Fuentes**: nada de descargar archivos nuevos sin permiso de Noom. Leer páginas web para investigar sí. Nunca ROM parcheadas.
8. **Buscar, no leer**: los archivos de miles de líneas se consultan con búsquedas y tramos.

## En esta oleada (fase A: investigar y bocetar)

- **No toques** `src/`, `include/`, `data/`, `graphics/`, `translations/`, `CLAUDE.md`, `COORDINACION.md`, `PLAN_AGENTES.md` ni archivos de otro encargo.
- **No ejecutes `make`** ni `git add`, `git commit`, `git push`, `git checkout`: el integrador commitea. Solo crea los archivos que tu encargo nombra.
- Entrega: tu hoja o documento, y un informe de quince líneas como máximo en `docs/agentes/informes/<id>.md`:

```
Tarea: <id>
Mirar: <archivos que entregas>
Hallazgos: ...
Sin comprobar: ...
Decisiones que necesita Noom: ... (numeradas, cada una con tu recomendación)
```
