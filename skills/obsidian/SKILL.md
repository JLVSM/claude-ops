---
name: obsidian
description: Cómo se usa Obsidian en TheNomba — la piscina (bóveda en git, ~/Spacexito/memoria), sintaxis (wikilinks, embeds, callouts, propiedades, Bases, Canvas, búsqueda), lo que se hace y lo que no, plugins core, Sync/Publish/Headless/CLI/Connectors y su veredicto, y seguridad. Basada en la ayuda oficial clonada y en las decisiones de la casa, que mandan. Usar cuando Juan o una sesión diga «/obsidian», «Obsidian», «bóveda», «vault», «nota de Obsidian», «wikilink», «Bases», «Canvas», «frontmatter de la piscina», «cómo uso Obsidian», o antes de escribir o revisar una nota, un `.base` o un `.canvas` de la piscina, o de proponer un plugin, Sync, Publish o un conector. Para ABRIR la piscina en Obsidian, la skill es /piscina.
---

# /obsidian

Obsidian es un editor de Markdown local: la bóveda es una carpeta de ficheros `.md` y Obsidian recoge solo los cambios hechos desde fuera (`ayuda/en/Files and folders/How Obsidian stores data.md`). En TheNomba **Obsidian solo abre la piscina**; la piscina vive en git y la escriben scripts, agentes y PR.

**Las decisiones de la casa mandan sobre la documentación.** Si la ayuda oficial recomienda algo que choca con la tabla de abajo, gana la tabla. Las rutas `ayuda/…` y `desarrolladores/…` son relativas a `~/Claudito/Learning/Textos/obsidian-docs/` (clon oficial: ayuda `dfcde45` del 29-nov-2026, desarrolladores `da382ee` del 25-nov-2026; versión en español en `ayuda/es/`).

## Cuándo usarla
- Vas a **escribir, mover o revisar una nota** de la piscina, un `.base` o un `.canvas`.
- Dudas de **sintaxis**: enlaces, incrustaciones, callouts, propiedades, búsqueda.
- Alguien propone **un plugin, Obsidian Sync, Publish, Headless, la CLI o un conector** para agentes.
- Alguien del equipo pregunta **«cómo uso Obsidian»**.
- Para abrirla en el Mac o explicar cómo la recibe el personal: **`/piscina`** (`~/.claude/skills/piscina/SKILL.md`).

## Decisiones de la casa (no se reabren sin Juan)
1. **La piscina vive en git**: repo `mkt-thenomba/spacexito-memoria`, copia local `~/Spacexito/memoria`. Obsidian solo la abre. Git da historial, PR y la puerta `piscina_check` (ficha del toolkit «Obsidian como piscina de conocimiento», 23-nov-2026).
2. **Solo plugins core.** Bases en lugar de Dataview. **Ningún plugin de comunidad**, tampoco los oficiales que se instalan por la tienda de comunidad (Importer, Maps). Motivo: cadena de suministro; un plugin hereda todo el acceso de la app y Obsidian no puede limitarlo (`ayuda/en/Extending Obsidian/Plugin security.md`). Detalle en [seguridad](referencias/seguridad.md).
3. **Sin Obsidian Sync ni Publish.** Decisión de dirección del 30-nov-2026: «tiene que ser gratis». El personal recibirá la piscina por GitHub con un script `piscina`, que se está construyendo: ver `/piscina`. Detalle en [equipo y sync](referencias/equipo-y-sync.md).
4. **Nunca chats ni mensajes de Juan** en la piscina. Una decisión se escribe «decisión de dirección (fecha): …», sin citarle. **Nunca datos personales ni claves.**
5. **Regla 21: añadir antes que crear.** Antes de una nota nueva, busca la que ya trata el tema y completa o reescribe su línea (`memoria/reglas.md`).
6. **Frontmatter obligatorio**: `tipo`, `capa`, `marca`, `fuente`, `actualizado`, `estado`. Capas: `datos`, `informacion`, `conocimiento`, `sabiduria` (sin tildes).
7. **Una nota maestra por carpeta**: cada carpeta tiene su `LEEME.md` que resume y enlaza todo lo que hay dentro. El diario lleva el índice arriba.
8. **Wikilinks `[[ruta|alias]]`**, con el formato de enlace «shortest» (`.obsidian/app.json`: `newLinkFormat: shortest`, `useMarkdownLinks: false`).
9. **`00-INDICE.md` es la entrada**: por pregunta, por marca y por capa.

## Sí y no
| ✅ Se hace | ❌ No se hace |
|---|---|
| Leer y escribir la piscina como ficheros (Read, Grep, Edit, git) | Montar un MCP de Obsidian para leerla (🔴 en el toolkit: los agentes leen ficheros) |
| Buscar antes de crear y completar la nota que ya existe | Crear una nota por cada idea, o una nota gigante con temas distintos |
| Frontmatter completo y `marca` del registro `marcas/registro.yml` | Inventar una marca, poner `capa: sabiduría` con tilde o dejar `fuente` vacía (salvo `moc` y `diario`) |
| `[[carpeta/nota\|alias]]`; nombres únicos y `aliases` | Enlaces a bloque `^id` (fallan fuera de Obsidian y el check los rechaza) |
| Lo canónico escrito en su nota | Contenido importante solo dentro de un `![[…]]` (en GitHub es texto plano) |
| Enlazar la nota nueva desde el `LEEME` de su carpeta | Dejar notas huérfanas (`piscina_check.py --huerfanas`) |
| Capa curada por rama + PR; `git add` de ficheros concretos | Escribir en `main` la capa curada o hacer `git add .` |
| Vistas con Bases (`.base`, YAML) | Dataview, Templater, Obsidian Git u otro plugin de comunidad |
| Marcar lo no comprobado con `[SIN VERIFICAR]` | Datos personales, claves, chats o citas literales de Juan |
| `.obsidian/` versionado solo con `app.json`, `core-plugins.json` y `templates.json` | Subir `.obsidian/plugins/`, `themes/` ni `workspace*.json` |
| Modo restringido activado en todo Obsidian que abra la piscina | Pagar Sync o Publish, o abrir la piscina con «cualquiera con el enlace» |

## Cómo escribir una nota de la piscina
1. **Busca primero** (regla 21): `grep -ril "<tema>" ~/Spacexito/memoria --include=*.md`, el `LEEME.md` de la carpeta y los `aliases`. Si ya hay nota, añade ahí.
2. **Sitúala** en el árbol de `00-INDICE.md`. La capa sale de la carpeta: `fuentes/`, `diario/` y `proyectos/` son `datos`; las fichas, `informacion`; los LEEME y temas, `conocimiento`; `sabiduria/`, `crear/`, reglas y decisiones, `sabiduria`.
3. **Parte de una plantilla** de `_plantillas/` (`nota`, `ficha-mentoria`, `ficha-programa`, `persona-publica`, `decision`). Frontmatter mínimo:
   ```yaml
   ---
   tipo: ficha          # fuente, ficha, moc, decision, metodo, marca, persona, pieza, diario, regla, receta
   capa: informacion    # datos, informacion, conocimiento, sabiduria
   marca: [ittt]        # lista; ids de marcas/registro.yml: thenomba, ittt, thefunsex, aladetres, ecosistema
   fuente: ruta o URL   # obligatoria salvo tipo moc o diario
   actualizado: 2026-11-30
   estado: borrador     # borrador, vigente, antiguo
   aliases: [Nombre corto]
   ---
   ```
4. **Cuerpo**: un `# Título`, la línea `> **Para qué:** …` y la vuelta a su índice (`Vuelve a [[carpeta/LEEME|…]]`). Cada dato con su fuente; lo no comprobado, `[SIN VERIFICAR]`.
5. **Enlázala** desde el `LEEME.md` de su carpeta, con una línea de «para qué».
6. **Comprueba** desde `~/Spacexito/memoria`: `python3 scripts/piscina_check.py <ruta>` y `python3 scripts/piscina_check.py --huerfanas`. Tienen que salir sin fallos.
7. **Entrega**: la capa curada va por rama `piscina/<tema>` y PR para Juan; `fuentes/` y `diario/` los escriben los scripts (`importar.py`, `diario.py`), no a mano.

Sintaxis exacta (callouts, propiedades, Bases, Canvas, búsqueda): [funciones](referencias/funciones.md).

## Lo que no se sabe → cuestionario (nunca se inventa: Regla #0)
Si una función, un atajo o un comportamiento de Obsidian no está en la ayuda clonada
(`~/Claudito/Learning/Textos/obsidian-docs/`) ni en estas referencias, no se afirma: se dice «no lo documenta la ayuda» y
se prueba o se marca como no verificado. Si lo que falta es una decisión (un plugin, Sync, un conector), se busca antes en
la memoria, nomba-mem y la piscina, y lo que siga abierto se pregunta a Juan con un **cuestionario corto**
(`AskUserQuestion`: opciones sacadas de lo encontrado, con su fuente, la recomendada primero).

## Mapa de referencias
| Fichero | Qué tiene |
|---|---|
| [referencias/funciones.md](referencias/funciones.md) | Markdown de Obsidian, enlaces, incrustaciones, propiedades, callouts, Bases, Canvas, búsqueda y sus operadores, plantillas, atajos y plugins core recomendados y desaconsejados |
| [referencias/equipo-y-sync.md](referencias/equipo-y-sync.md) | Compartir una bóveda: Sync y sus límites reales, Headless, Publish, licencias, por qué no los usamos y git como alternativa |
| [referencias/agentes.md](referencias/agentes.md) | CLI, URI, Headless y Connectors oficiales para Claude, Cursor y Grok; qué está evaluado; el método de bóveda para agentes del vídeo analizado, qué copiamos y qué no; resumen de la API de plugins y las checklists de autocrítica |
| [referencias/seguridad.md](referencias/seguridad.md) | Modo restringido, capacidades de los plugins, red, `.obsidian` en git y lo que nunca entra |

## De dónde sale
- Ayuda oficial: `~/Claudito/Learning/Textos/obsidian-docs/ayuda/en/` (181 páginas) y `ayuda/es/`. Se actualiza con `git -C <carpeta> pull`.
- Nuestras decisiones: ficha «Obsidian como piscina» en `~/Claudito/Security/referencias/toolkit-curado.md` (con `grep -n`, nunca entero), `~/Spacexito/docs/plans/2026-11-18-piscina-obsidian.md`, `~/Spacexito/docs/plans/2026-11-18-piscina-inventario.md` §5, `~/Spacexito/investigacion/obsidian.md` y, en la bóveda, `00-INDICE.md`, `reglas.md`, `publicable.yml`, `.obsidian/*.json` y `.gitignore`.
- Fecha de esta skill: 30-nov-2026. Si una decisión cambia, se corrige aquí la línea que toque.
