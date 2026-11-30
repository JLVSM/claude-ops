# Obsidian y los agentes (Claude, Cursor, Grok)

Rutas de fuente relativas a `~/Claudito/Learning/Textos/obsidian-docs/`. Vuelve a [SKILL.md](../SKILL.md).

## Lo esencial
- **Los agentes no necesitan Obsidian para trabajar con la piscina.** Es una carpeta de Markdown, y Obsidian recoge solo los cambios hechos desde fuera (`ayuda/en/Files and folders/How Obsidian stores data.md`).
  - Claude Code y Cursor: Read, Grep, Edit y git sobre `~/Spacexito/memoria`.
  - Bots de Grok: leen GitHub, o la copia filtrada `memoria-lectura/` (sin `scripts/` ni transcripciones; ver `memoria/.gitattributes`).
- **MCP de Obsidian: 🔴, no hace falta** (ficha del toolkit «Obsidian como piscina», 23-nov-2026). Los que existen piden Obsidian abierto y exponen escritura y borrado (`~/Spacexito/investigacion/obsidian-docs/10-obsidian-con-agentes-de-ia.md`).
- Recorrido de lectura de un agente: `LEEME-PRIMERO.md` → `00-INDICE.md` → el `LEEME.md` de la carpeta → la nota. Se busca con `grep` por nombre o por `aliases`.
- Escritura: la capa curada, por rama y PR. Los bots proponen en `mkt-thenomba/spacexito` → `propuestas/<bot>.md`, nunca en `main` de la memoria (`memoria/LEEME-PRIMERO.md`).

## Obsidian CLI
- Controla **la app de escritorio en marcha** desde la terminal; si está cerrada, la abre (`ayuda/en/Extending Obsidian/Obsidian CLI.md`).
- Requisitos: instalador 1.12.7 o superior y **Ajustes → General → Command line interface**. En macOS crea el enlace `/usr/local/bin/obsidian` y pide permiso de administrador (misma página, «Troubleshooting»).
- **Estado en el Mac de Juan (30-nov-2026):** Obsidian 1.15.1, CLI **sin registrar** (no existe `/usr/local/bin/obsidian`). Activarla es un cambio de configuración: lo decide Juan.
- Para la piscina, los comandos útiles son los de mantenimiento (misma página):

| Comando | Qué hace |
|---|---|
| `obsidian vault=<nombre> <comando>` | Elige la bóveda; `vault=` va el primero |
| `obsidian search query="…" path=crear` | Busca y devuelve rutas |
| `obsidian backlinks file=<nota>` | Enlaces entrantes |
| `obsidian unresolved verbose` | Enlaces rotos, con su origen |
| `obsidian orphans` · `obsidian deadends` | Notas sin enlaces entrantes · sin salientes |
| `obsidian base:query file=<base>` | Ejecuta una base y devuelve resultados |
| `obsidian properties` · `obsidian property:read name=…` | Propiedades |
| `obsidian plugins:restrict` | Ver o activar el modo restringido |

- `file=` resuelve el nombre como un wikilink; `path=` pide la ruta exacta desde la raíz.
- **Nunca** `obsidian eval` (ejecuta JavaScript dentro de la app), ni `plugin:install` o `theme:install`.
- No escribas en la piscina con `create`, `append`, `property:set` ni `delete`. La escritura va por ficheros y git, para que pase `piscina_check` y quede en un PR.
- Sin la app abierta, `piscina_check.py --huerfanas` y `grep` cubren lo mismo. La CLI no sirve para bots en la nube.

## Obsidian URI
- `obsidian://acción?parámetros`. Acciones: `open`, `new`, `daily`, `unique`, `search` y `choose-vault`. Los valores van codificados: `/` → `%2F`, espacio → `%20` (`ayuda/en/Extending Obsidian/Obsidian URI.md`).
- Abrir una nota: `obsidian://open?vault=memoria&file=00-INDICE`; o por ruta absoluta con `path=` (busca la bóveda que la contiene). `paneType=tab|split|window` (misma página).
- Desde la app: paleta → «Copy Obsidian URL for current file» (misma página).
- Uso en casa: **abrir**, como hace `/piscina` (`~/.claude/skills/piscina/abrir.py`). `new` escribe en la bóveda: para eso, ficheros y PR.

## Obsidian Headless
- Cliente sin interfaz para Sync y Publish, en beta abierta, con Node 22 o superior (`ayuda/en/Extending Obsidian/Obsidian Headless.md`). La ayuda lo propone para dar a los agentes acceso a una bóveda sin acceso al ordenador entero (misma página).
- **Exige Sync de pago** (`ayuda/en/Obsidian Sync/Headless Sync.md`) → **parado** por la decisión del 30-nov. Lo evaluado (versión 0.0.14 fijada, contenedor de prueba, la «puerta») está en [equipo y sync](equipo-y-sync.md).

## Connectors oficiales (skills de Obsidian para agentes)
- Paquete oficial `obsidianmd/obsidian-skills`, que enseña a un agente a escribir Markdown de Obsidian, Bases y Canvas, a usar la CLI y Headless (`ayuda/en/Extending Obsidian/Connectors.md`).
- Siete skills: `obsidian-markdown`, `obsidian-bases`, `json-canvas`, `obsidian-cli`, `obsidian-headless`, `defuddle` y `knap` (misma página).
- Instalación según la ayuda: en Claude Code, `claude plugin marketplace add obsidianmd/obsidian-skills` y `claude plugin install obsidian@obsidian-skills`; Cursor, desde su marketplace; Grok Bot, con «Add to Grok Bot» en su página (misma página).
- Las de Markdown, Bases y Canvas solo describen formatos. `obsidian-cli` necesita la app abierta con la CLI. Defuddle, Knap y Headless son herramientas aparte, que se instalan desde npm si faltan (misma página).
- Privacidad: lo que el agente lee de la bóveda entra en la conversación y lo procesa el modelo (misma página). Otro motivo para que la piscina no lleve datos personales.
- **Estado en casa: sin evaluar en `_index.md`.** La investigación del 18-nov propuso evaluar solo `obsidian-markdown`, `obsidian-bases` y `json-canvas` (`~/Spacexito/investigacion/obsidian.md` §3.4). Instalar plugins en Claude Code, Cursor o Grok es configuración: **decide Juan**. Mientras tanto, esta skill y [funciones](funciones.md) cubren la sintaxis.

## El método de bóveda para agentes (vídeo del 26-nov-2026)
Ficha: `~/Claudito/Learning/Textos/referencias-video/2026-11-26/2125918742253326602/ficha.md` (tutorial de 10 min publicado por @RoundtableSpace). Sus 5 piezas, frente a la piscina:

| Pieza | Qué hacemos | Por qué |
|---|---|---|
| **Nota maestra por carpeta**, que resume y enlaza todo; el agente lee una y sigue los enlaces | **Copiado**: `LEEME.md` en cada carpeta + `00-INDICE.md` | Es la decisión 7 de la skill |
| **Carpeta de procedimientos** («Jobs»): «lee X, Y, Z en este orden» por tarea | **Ya lo teníamos**: `crear/` (recetas formato × marca con «Lee en este orden»). Ampliable con un `procesos/` que apunte a las skills, para los bots, que no las leen | Sin decidir; es una propuesta de la ficha |
| **Regla anti-hinchazón**: nota nueva solo si hace falta | **Copiado**: regla 21 de `memoria/reglas.md`, «añadir antes que crear» | La ficha del vídeo la daba por no escrita; ya lo está |
| **Diario escrito por el agente con índice arriba** (3-5 viñetas en negrita) | **Copiada la idea del índice arriba**; **no** el diario escrito desde la sesión. El nuestro sale solo del `git log` (`scripts/diario.py`), sin mensajes | Privacidad: nunca chats ni mensajes de Juan |
| **Memoria de Claude dentro de la bóveda** | **No se copia** | La memoria de Claude es privada (chats y decisiones de Juan); la piscina es compartida. Es la diferencia clave |

- Tampoco se copia la promesa de dinero del gancho («100.000 $ al mes»): no está verificada (misma ficha y ficha 🟡 del toolkit del 22-oct).

## API de plugins y checklists (solo para saber que existen)
**No construimos plugins para la piscina:** la regla es solo core. Esto sirve para leer o auditar uno, o para entender una propuesta.
- **La API existe:** plugins en TypeScript sobre la API pública (`obsidianmd/obsidian-api`), con guías de editor, vistas, comandos, ajustes y publicación (`desarrolladores/en/Home.md`, `desarrolladores/en/Plugins/`, `desarrolladores/en/Reference/TypeScript API/`). Hay una guía para hacer vistas de Bases (`desarrolladores/en/Plugins/Guides/Build a Bases view.md`) y otra para guardar secretos (`desarrolladores/en/Plugins/Guides/Store secrets.md`).
- **Checklist de autocrítica de plugins** (`desarrolladores/en/Obsidian October plugin self-critique checklist.md`). Lo útil para auditar uno:
  - declarar en el README pagos, cuentas, red, acceso a ficheros externos, anuncios y telemetría;
  - sin telemetría en el cliente;
  - pocas dependencias («less is safer») y fichero de bloqueo versionado;
  - `requestUrl` en lugar de `fetch`;
  - `FileManager.processFrontMatter` para el frontmatter, `trashFile` para borrar, `Vault.process` para editar en segundo plano;
  - `Vault.configDir` en vez de `.obsidian` escrito a mano.
- **Checklist de temas** (`desarrolladores/en/Obsidian October theme self-critique checklist.md`): variables CSS, sin `!important`, recursos locales (sin fuentes ni imágenes remotas) y con licencia.
- **Checklist de bóveda** (`desarrolladores/en/Obsidian October vault self-critique checklist.md`). Encaja con el repaso mensual de la piscina (plan, Task 8):
  - ¿la bóveda cumple su propósito? ¿encuentras en segundos lo que usaste hace una semana? ¿de cuándo es tu última copia?;
  - borrar adjuntos sin usar, carpetas vacías y etiquetas muertas;
  - rehacer o enlazar las huérfanas y arreglar los enlaces rotos;
  - vaciar la bandeja (`_bandeja/`);
  - plantillas para los tipos de nota frecuentes;
  - añadir las propiedades que falten y pasar etiquetas a propiedades;
  - quitar plugins, temas y fragmentos CSS sin usar.
  - Su punto final, «mira la galería de plugins buscando ideas», **no aplica**: solo core.
