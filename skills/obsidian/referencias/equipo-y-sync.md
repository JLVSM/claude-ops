# Compartir una bóveda: Sync, Headless, Publish y git

Rutas de fuente relativas a `~/Claudito/Learning/Textos/obsidian-docs/`. Vuelve a [SKILL.md](../SKILL.md).

## La decisión (manda sobre todo lo de abajo)
- **Sin Obsidian Sync ni Obsidian Publish.** Decisión de dirección del 30-nov-2026: «tiene que ser gratis».
- **La piscina vive en git** (`mkt-thenomba/spacexito-memoria`). Los agentes la leen como ficheros; los bots de Grok, en GitHub; Juan y Claude la escriben por commit o PR.
- **El personal la recibirá por GitHub con un script `piscina`**, que se está construyendo. No describas aquí cómo funciona: la referencia viva es `/piscina` (`~/.claude/skills/piscina/SKILL.md`).
- Lo que el personal puede ver lo fija `memoria/publicable.yml` (carpetas, capas y estados que salen; nunca `datos` ni `borrador`).

## Obsidian es gratis, también para empresa
- La app es gratis y «100 % sostenida por los usuarios». La licencia Commercial es **voluntaria** y no da ninguna función (`ayuda/en/Teams/Commercial license.md`). No hay mínimo de puestos (misma página).
- Gratis para uso comercial desde el 20-feb-2025; la Commercial cuesta 50 $ por usuario y año (ficha del toolkit, fuente obsidian.md/license; la ayuda clonada no da precios).
- La Commercial **no incluye** Sync, Publish ni Catalyst (misma página). Sync y Publish se pagan aparte (`ayuda/en/Licenses and payment/Introduction to licenses and payment.md`).

## Obsidian Sync: lo que dice la ayuda
| Punto | Dato | Fuente |
|---|---|---|
| Qué es | Servicio de pago para sincronizar entre dispositivos, con cifrado | `ayuda/en/Obsidian Sync/Introduction to Obsidian Sync.md` |
| Bóveda compartida | **Máximo 20 colaboradores** | `ayuda/en/Obsidian Sync/Collaborate on a shared vault.md` |
| Quién paga | **Cada colaborador necesita su propia suscripción activa**; una sola no vale para un equipo de varias personas | Misma página y `ayuda/en/Teams/Syncing for teams.md` |
| Permisos | **Sin permisos finos**: todos tienen los permisos del dueño (pueden editar y borrar); solo el dueño invita | `Collaborate on a shared vault.md` |
| Edición en vivo | No hay: no ves el cursor del otro; los cambios se fusionan al sincronizar | Misma página |
| Planes | Standard: 1 bóveda, 5 MB por fichero, 1 GB, historial de 1 mes. Plus: 10 bóvedas, 200 MB por fichero, de 10 a 100 GB, historial de 12 meses | `ayuda/en/Obsidian Sync/Plans and storage limits.md` |
| Precio | 4 $ por persona y mes en anual, 5 $ en mensual | Ficha del toolkit (de obsidian.md/sync; la ayuda no da precios) |
| Cifrado | De extremo a extremo por defecto (AES-256-GCM, clave con scrypt); si se pierde la contraseña, los datos no se recuperan | `ayuda/en/Obsidian Sync/Security and privacy.md` |
| Servidor propio | No existe | `ayuda/en/Teams/Syncing for teams.md` |
| SSO | No existe | `ayuda/en/Teams/Security considerations for teams.md` |
| Mezclar servicios | No sincronices la misma bóveda con Sync y con otro servicio a la vez | `ayuda/en/Getting started/Sync your notes across devices.md` |

## Obsidian Headless
- Cliente de línea de comandos para los servicios de Obsidian, **en beta abierta**, sin la app de escritorio. Pide Node.js 22 o superior: `npm install -g obsidian-headless`, y se entra con `ob login` (`ayuda/en/Extending Obsidian/Obsidian Headless.md`).
- **Headless Sync exige una suscripción activa de Sync** (`ayuda/en/Obsidian Sync/Headless Sync.md`). Sin Sync, Headless no sirve para la piscina.
- Comandos: `ob sync-list-remote`, `ob sync-setup --vault …`, `ob sync` y `ob sync --continuous`. `ob sync-config --mode` admite `bidirectional`, `pull-only` (solo baja e ignora lo local) y `mirror-remote` (solo baja y revierte lo local). No uses Sync de la app y Headless en el mismo equipo (misma página).
- **Lo que llegamos a evaluar** (ficha del toolkit, 30-nov-2026): versión fijada a **0.0.14** en npm; mantenedor lishid, cofundador de Obsidian; licencia propietaria (UNLICENSED); dependencias better-sqlite3 12.11.1 y commander 14.0.3. Se probó en `node:22-bookworm-slim` arm64 con raíz de solo lectura y sin capacidades. Diseño de una «puerta» que convertía cambios del personal en PR (`memoria/scripts/puerta.py`, rama `piscina/puerta`). **Queda parado** al decidirse que no hay Sync.

## Obsidian Publish
- Servicio de pago que publica notas como web en `publish.obsidian.md/<sitio>` o en dominio propio (`ayuda/en/Obsidian Publish/Introduction to Obsidian Publish.md`).
- Solo paga el dueño del sitio, no cada empleado (`ayuda/en/Teams/Publishing for teams.md`).
- Acceso: **una contraseña para todo el sitio**; no hay contraseña por nota. Si se quita, el sitio entero queda público (`ayuda/en/Obsidian Publish/Security and privacy.md`).
- **No lo usamos**: tiene coste y no queremos la piscina en una web. La investigación del 18-nov proponía una web privada gratis (Quartz 5 + Cloudflare Pages + Access) como opción futura. **No está montada** y montarla es un despliegue nuevo, con su lista de seguridad (`~/Spacexito/investigacion/obsidian.md` §0.2 y §0.3).

## Git como alternativa (la nuestra)
- La ayuda lo cita entre los métodos para compartir una bóveda y para sincronizar equipos: «Git, almacenamiento en red, Dropbox, Google Drive…» (`ayuda/en/Teams/Syncing for teams.md`, `ayuda/en/Getting started/Sync your notes across devices.md`).
- Su límite, según la ayuda: **la sincronización no es automática**; hay que hacer `pull` y `push` a mano (misma página, «Manual syncing required»). Para el personal lo resuelve el script `piscina` (ver `/piscina`), no un plugin.
- Lo que ganamos con git: historial, PR, revisión y la puerta `piscina_check` (esquema, marcas, datos personales y citas), con CI en cada push (`memoria/.github/workflows/piscina.yml`).
- **El plugin Obsidian Git no se usa.** La ayuda lo nombra en la guía de copias de seguridad (`ayuda/en/Getting started/Back up your Obsidian files.md`), pero es de comunidad.
- `.obsidian/workspace.json` y `workspaces.json` cambian cada vez que abres una nota: la ayuda recomienda ignorarlos en git (`ayuda/en/Files and folders/How Obsidian stores data.md`). Lo hacemos, y además `appearance.json` y `graph.json` (`memoria/.gitignore`).
- Mismo `.obsidian` para todos: la ayuda recomienda una plantilla común de la carpeta de configuración (`ayuda/en/Teams/Deploy Obsidian across your team.md`). La nuestra son los tres JSON versionados.

## Google Drive, iCloud, OneDrive
- La ayuda no da soporte oficial a Google Drive en iOS y pide marcar la carpeta «disponible sin conexión» (`ayuda/en/Getting started/Sync your notes across devices.md`).
- Hubo un espejo en Drive para el personal (plan, Task 7, 23-nov). Decisión de dirección del 30-nov: el personal no va por Drive. Si encuentras documentos que aún lo explican, avisa: están desfasados.

## Si alguien propone Sync o Publish
1. Respuesta corta: decisión de dirección del 30-nov-2026, «tiene que ser gratis».
2. Si trae un motivo nuevo (que deje de costar, permisos finos, servidor propio), se apunta como `NOVEDAD:` para que lo evalúe Claudito; decide Juan.
3. Nunca se crea una cuenta ni se activa una suscripción de prueba sin el OK de Juan (tech@thenomba.com, una a una).
