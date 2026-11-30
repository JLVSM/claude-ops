# Funciones de Obsidian (lo que usamos y cómo)

Rutas de fuente relativas a `~/Claudito/Learning/Textos/obsidian-docs/`. Versión instalada en el Mac de Juan: **1.15.1** (leída del `Info.plist` el 30-nov-2026). Vuelve a [SKILL.md](../SKILL.md).

## 1. La bóveda
- Una bóveda es una carpeta con subcarpetas; las notas son `.md` en texto plano y se pueden editar con cualquier editor: Obsidian refresca solo (`ayuda/en/Files and folders/How Obsidian stores data.md`).
- **No metas una bóveda dentro de otra**: los enlaces son locales a la bóveda y pueden no actualizarse (misma página).
- La configuración de la bóveda va en `.obsidian/`. La configuración global de la app va en `~/Library/Application Support/obsidian` (macOS); nunca crees ahí una bóveda (misma página).
- Si el índice se desincroniza de los ficheros: **Ajustes → Files and links → reconstruir la caché de metadatos** (misma página, «Metadata cache»).
- **Ficheros excluidos** (`userIgnoreFilters`): no salen en búsqueda, grafo ni menciones sin enlazar, y bajan en el selector rápido (`ayuda/en/User interface/Settings.md`). En la piscina: `scripts/` y `.github/`.

## 2. Markdown de Obsidian
Obsidian admite CommonMark, GitHub Flavored Markdown y LaTeX, y añade extensiones propias (`ayuda/en/Editing and formatting/Obsidian Flavored Markdown.md`):

| Sintaxis | Qué es | ¿En la piscina? |
|---|---|---|
| `[[Nota]]` | Enlace interno | Sí, con ruta y alias |
| `![[Nota]]` | Incrustación | Sí, pero lo canónico no puede vivir solo ahí |
| `[[Nota#^id]]` y `^id` | Referencia a bloque | **No**: falla fuera de Obsidian y `piscina_check` lo rechaza |
| `[^1]` | Nota al pie | Sí |
| `%%texto%%` | Comentario (solo se ve al editar) | Con cuidado: en GitHub y para los bots se ve |
| `==texto==` | Resaltado | Sí |
| `- [ ]` / `- [x]` | Tareas | Sí |
| `> [!note]` | Callout | Sí |

- El Markdown **no se procesa dentro de HTML** (`<div>**esto no sale en negrita**</div>`) (misma página).
- Para ocultar texto también en otras apps, la ayuda recomienda `<!-- -->` en vez de `%%` (`ayuda/en/Editing and formatting/Basic formatting syntax.md`, «Comments»).
- **Tablas:** dentro de una tabla, el `|` de un alias o de un tamaño de imagen va escapado: `[[nomba/LEEME\|nomba]]` (`ayuda/en/Editing and formatting/Advanced formatting syntax.md`). Es lo que hace `00-INDICE.md`.
- **Diagramas:** bloque de código `mermaid` (misma página, «Diagram»). **Fórmulas:** LaTeX con `$…$` y `$$…$$` (misma página, «Math»).

## 3. Enlaces (`ayuda/en/Linking notes and files/Internal links.md`)
- Formatos: wikilink `[[Tres leyes]]` o Markdown `[Tres leyes](Tres%20leyes.md)`. Obsidian genera wikilinks por defecto. **En la piscina: wikilinks** (`useMarkdownLinks: false`).
- Ruta desde la raíz con `/`: `[[nomba/LEEME]]`. Si la nota no existe, se crea en esa ruta.
- **Texto visible:** `[[marcas/ittt/LEEME|marca ITTT]]`.
- **A un encabezado:** `[[Nota#Encabezado]]`; en la misma nota, `[[#Encabezado]]`; subencabezados, `[[Nota#A#B]]`. Buscar encabezados en toda la bóveda al escribir: `[[## palabra`.
- **A un bloque:** `[[Nota#^id]]`. No funciona fuera de Obsidian (aviso de interoperabilidad en la misma página). **Prohibido en la piscina.**
- **Caracteres que rompen un enlace:** `# | ^ : %% [[ ]]`. Nombres de fichero en minúsculas y con guiones (`reel-ittt.md`).
- Al renombrar, Obsidian actualiza los enlaces si «Automatically update internal links» está activo (lo está: `alwaysUpdateLinks: true`). Ojo: **solo dentro de Obsidian**. Un `git mv` desde la terminal no reescribe enlaces: búscalos con `grep` y corrígelos.
- **Formato de enlace nuevo** (`ayuda/en/User interface/Settings.md`, «New link format»): *Shortest path when possible* (la ruta única más corta; la nuestra), *Relative path to file* o *Absolute path in vault*. Con «shortest», un `LEEME` lleva siempre su carpeta, porque hay uno por carpeta.

## 4. Alias (`ayuda/en/Linking notes and files/Aliases.md`)
- Propiedad `aliases`, siempre como **lista** YAML: `aliases: [Receta reel ITTT]`.
- Al enlazar por un alias, Obsidian escribe `[[Nota real|alias]]`, no `[[alias]]`, para que otras apps lo entiendan.
- Úsalos para siglas, nombres cortos y otro idioma. Para cambiar el texto de un enlace en un solo sitio, usa `|` en el enlace.

## 5. Incrustaciones (`ayuda/en/Linking notes and files/Embed files.md`)
- Nota: `![[Nota]]`; encabezado: `![[Nota#Encabezado]]`.
- Imagen: `![[foto.jpg]]`, con ancho `![[foto.jpg|100]]` o ancho×alto `|100x145`.
- PDF en una página: `![[doc.pdf#page=3]]`; con altura `#height=400`.
- Canvas: `![[mapa.canvas]]`. Base: `![[vista.base]]` o con vista por defecto `![[vista.base#Vista]]` (`ayuda/en/Bases/Create a base.md`).
- **En la piscina:** sin vídeo, audio ni fuentes tipográficas (`.gitignore` y plan); adjuntos en `adjuntos/` (`attachmentFolderPath`).

## 6. Propiedades (`ayuda/en/Editing and formatting/Properties.md`)
- YAML al principio del fichero, entre `---`. Se añaden con **⌘;**, con el comando «Add file property» o escribiendo `---` en la primera línea.
- Tipos: texto, lista, número, casilla, fecha, fecha y hora, etiquetas. **El tipo se fija por nombre en toda la bóveda**: si `actualizado` es fecha en una nota, lo es en todas.
- Por defecto existen `tags`, `cssclasses` y `aliases`.
- Un enlace dentro de una propiedad va **entre comillas**: `fuente: "[[fuentes/studio/LEEME]]"`.
- **No admite** propiedades anidadas, edición masiva (para eso, scripts) ni Markdown dentro de una propiedad.
- Cada nombre, una sola vez por nota.
- Se renombran en la vista «All properties» (plugin core Properties view). En la piscina, renombrar una propiedad es cambio de esquema: va por `piscina_check.py` y PR, no a mano.

## 7. Callouts (`ayuda/en/Editing and formatting/Callouts.md`)
```markdown
> [!tip] Título propio
> Contenido con **Markdown** y [[enlaces]].

> [!faq]- Plegado por defecto (con + empieza desplegado)
> Respuesta.
```
- Se pueden anidar (`> > [!todo]`) y quedarse solo con el título.
- Tipos y sus alias: `note` · `abstract` (`summary`, `tldr`) · `info` · `todo` · `tip` (`hint`, `important`) · `success` (`check`, `done`) · `question` (`help`, `faq`) · `warning` (`caution`, `attention`) · `failure` (`fail`, `missing`) · `danger` (`error`) · `bug` · `example` · `quote` (`cite`).
- En GitHub se ven como cita: no escondas ahí lo único importante de la nota.

## 8. Etiquetas (`ayuda/en/Editing and formatting/Tags.md`)
- `#etiqueta` o en la propiedad `tags`. Anidadas con `/`: `#bandeja/por-leer`; `tag:bandeja` encuentra también las anidadas.
- Admiten letras, números, `_`, `-`, `/` y Unicode común.
- **En la piscina, el orden lo dan las propiedades** (`tipo`, `capa`, `marca`, `estado`), no las etiquetas. La checklist oficial de mantenimiento propone «convertir etiquetas en propiedades donde toque» (`desarrolladores/en/Obsidian October vault self-critique checklist.md`).

## 9. Bases (plugin core) (`ayuda/en/Bases/`)
- Vistas tipo base de datos sobre las notas y sus propiedades; los datos siguen en los `.md` (`Introduction to Bases.md`).
- Se guardan como **`.base` en YAML** o como bloque de código `base` dentro de una nota (`Create a base.md`). Los agentes los leen y escriben como texto.
- **Por defecto una base incluye todos los ficheros**; no hay `from`: se filtra con `filters` (`Bases syntax.md`).
- Esqueleto (como `_bases/mentorias.base`):
  ```yaml
  filters:
    and:
      - file.inFolder("mentorias")
  formulas:
    hace: 'actualizado.relative()'       # «hace 3 días» (Functions.md, relative())
  views:
    - type: table
      name: "Fichas"
      filters:
        and:
          - 'tipo == "ficha"'
      order: [file.name, programa, estado, actualizado]
      groupBy:
        property: note.estado
        direction: ASC
  ```
- Propiedades: de la nota (`note.marca` o `marca`), del fichero (`file.name`, `file.path`, `file.folder`, `file.mtime`, `file.tags`, `file.links`, `file.backlinks`, que es lento) y de fórmula (`formula.x`) (`Bases syntax.md`).
- Funciones útiles en filtros: `file.inFolder("x")`, `file.hasTag("x")`, `file.hasLink("Nota")`; la lista completa, en `Functions.md`.
- Fechas: se suman o restan duraciones en texto (`"1M"`, `"1 week"`), con `today()` y `now()`. Ejemplo para el repaso mensual de notas viejas: `'estado == "vigente"'` y `'actualizado < today() - "6M"'` (`Bases syntax.md`, «Date arithmetic»).
- `this`: en una base incrustada es la nota que la incrusta; en la barra lateral, la nota activa (`file.hasLink(this.file)` imita los enlaces entrantes) (`Bases syntax.md`).
- Vistas: tabla, lista, tarjetas, kanban (desde la 1.14) y mapa. **El mapa necesita el plugin Maps**, oficial pero de la tienda de comunidad: **no se usa** (`Layouts/Map view.md`, `Layouts/Kanban view.md`).
- Se pueden limitar resultados, copiar y **exportar a CSV** (`Views.md`).
- Nuestras vistas: `_bases/por-capa.base`, `por-marca.base`, `por-tipo.base`, `personas.base` y `mentorias.base`, descritas en `memoria/_bases/LEEME.md`. Si una vista sale vacía, lo primero es el filtro.

## 10. Canvas (plugin core) (`ayuda/en/Plugins/Canvas.md`)
- Lienzo infinito con tarjetas de texto, notas, adjuntos, páginas web, bases y carpetas, unidas con flechas (con etiqueta, color y dirección) y agrupadas.
- Se guarda como **`.canvas` en JSON Canvas**, un formato abierto (jsoncanvas.org; MIT según la ficha del toolkit). Se puede exportar como imagen.
- **Criterio de uso** (no hay decisión escrita; es la consecuencia de las reglas de enlaces): sirve para mapas y para pensar. Lo canónico va en notas `.md`, porque `piscina_check` solo revisa Markdown y una tarjeta de texto de un canvas no tiene frontmatter.

## 11. Búsqueda (plugin core) (`ayuda/en/Plugins/Search.md`)
Abrir: **⌘⇧F**. Solo dentro de la nota activa: **⌘F** (buscar) y **⌘⌥F** (buscar y reemplazar) (`ayuda/en/Editing and formatting/Find and replace.md`).

| Escribes | Encuentra |
|---|---|
| `reel ittt` | Notas con las dos palabras |
| `"letra abierta"` | La frase exacta |
| `reel OR carrusel` | Una u otra |
| `reel -thefunsex` | `reel` sin `thefunsex` |
| `reel (ittt OR thenomba)` | Agrupar con paréntesis |
| `file:receta` · `path:crear/` | En el nombre · en la ruta (cualquier fichero) |
| `content:"…"` | Solo en el contenido |
| `match-case:ITTT` · `ignore-case:` | Distinguir o no mayúsculas |
| `tag:#x` | Etiqueta (no encuentra `#y/x`) |
| `line:(a b)` · `block:(a b)` · `section:(a b)` | En la misma línea · bloque · sección |
| `task:` · `task-todo:` · `task-done:` | En tareas · pendientes · hechas |
| `[estado]` · `[estado:borrador]` · `[marca:ittt OR thenomba]` | Por propiedad y valor |
| `[fuente:null]` | Propiedad vacía (no detecta `""` ni `[]`) |
| `[orden:>5]` | Comparación (entre corchetes o comillas) |
| `/\d{4}-\d{2}-\d{2}/` | Expresión regular (sabor JavaScript) |

- «Explain search term» explica una búsqueda compleja. Los resultados se pueden ordenar y copiar.
- Para agentes no hace falta Obsidian: `grep -ril` sobre la carpeta hace lo mismo.

## 12. Plantillas (plugin core) (`ayuda/en/Plugins/Templates.md`)
- Carpeta `_plantillas` (`.obsidian/templates.json`, fecha `YYYY-MM-DD`).
- Variables: `{{title}}`, `{{date}}`, `{{time}}`, con formato Moment.js: `{{date:YYYY-MM-DD}}`.
- Al insertar, las propiedades de la plantilla se **fusionan** con las de la nota (`Properties.md`).

## 13. Recuperación de ficheros (plugin core) (`ayuda/en/Plugins/File recovery.md`)
- Instantáneas cada 5 minutos como mínimo, guardadas 7 días, **solo en ese equipo** y fuera de la bóveda. No es una copia de seguridad: la nuestra es git.

## 14. Atajos útiles (macOS)
| Atajo | Qué hace | Fuente |
|---|---|---|
| ⌘O | Selector rápido: abrir o crear una nota por su nombre | `ayuda/en/Plugins/Quick switcher.md` |
| ⌘P | Paleta de comandos | `ayuda/en/Plugins/Command palette.md` |
| ⌘⇧F | Buscar en toda la bóveda | `ayuda/en/Plugins/Search.md` |
| ⌘E | Cambiar entre edición y lectura | `ayuda/en/Editing and formatting/Views and editing mode.md` |
| ⌘; | Añadir propiedad | `ayuda/en/Editing and formatting/Properties.md` |
| ⌘ + pasar el ratón por un enlace | Vista previa (plugin Page preview) | `ayuda/en/Linking notes and files/Internal links.md` |
| `[[` | Autocompletar enlace | `ayuda/en/Linking notes and files/Internal links.md` |

La vista de grafo se abre desde la paleta («Graph view»); la ayuda no documenta un atajo por defecto.

## 15. Plugins core: cuáles sí y cuáles no
Lista oficial: `ayuda/en/Plugins/Core plugins.md`. Estado real de la piscina: `memoria/.obsidian/core-plugins.json`.

**Activados (y por qué):**
| Plugin | Para qué en la piscina |
|---|---|
| Bases | Vistas por capa, marca y tipo, en lugar de Dataview |
| File explorer, Quick switcher, Search, Command palette | Moverse y encontrar |
| Backlinks, Outgoing links, Page preview, Outline | Seguir los enlaces y ver la estructura de una nota |
| Graph view | Ver cómo se enlaza todo y detectar islas |
| Properties view, Tags view | Revisar el esquema y las etiquetas |
| Templates | Plantillas de `_plantillas/` |
| Canvas | Mapas visuales (lo canónico, en notas) |
| Bookmarks | Atajos personales a notas y búsquedas |
| Word count | Contar palabras |
| File recovery | Red de seguridad local, además de git |

**Desactivados (y por qué):**
| Plugin | Por qué no |
|---|---|
| Sync, Publish | Decisión de dirección del 30-nov-2026: sin coste ([equipo y sync](equipo-y-sync.md)) |
| Daily notes | El diario lo genera `scripts/diario.py` desde el `git log`; no se escribe a mano |
| Unique note creator | Pone nombres con fecha y hora; la piscina quiere nombres que digan de qué va la nota |
| Note composer | Fusiona y parte notas reescribiendo enlaces: en la capa curada eso va por PR y con revisión |
| Audio recorder | Graba audio dentro de la bóveda: nunca binarios en el repo |
| Web viewer | Abre webs dentro de Obsidian: más superficie de red sin necesidad |
| Slides, Workspaces, Random note, Slash commands, Footnotes view | No aportan a la piscina; se pueden activar en local, sin subir el cambio |

**Oficiales pero de la tienda de comunidad: no.** Importer y Maps los hace el equipo de Obsidian, pero se instalan como plugins de comunidad, así que exigen quitar el modo restringido (`ayuda/en/Import notes/Importer.md`, `ayuda/en/Bases/Layouts/Map view.md`). Para importar, la piscina tiene su importador con manifiesto (`memoria/scripts/importar.py`).
