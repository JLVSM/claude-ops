# Ejemplos resueltos

## 1 · Crear: «que la app de ponentes detecte gente interesante en YouTube»
**Petición (dictada):** «Quiero que la app de ponentes detecte gente interesante en YouTube y me muestre por qué podría
llenar un Thinkglao. No sé si ya tenemos integración ni datos de ventas. Devuélveme el prompt, no implementes».

**Lo que la FASE 0 de la skill encontró antes de redactar (paso 0):** la app es `~/Claudito/casting-thinkglaos`
(repo `mkt-thenomba/casting-thinkglao`, Netlify + Supabase). Ya tiene `descubrir.js`, `apify.js`, `popularidad.js` y
`semanal.js`: **puede que la detección ya exista en parte** → no se pide construirla, se pide verificarla. Su README dice
que la unidad de trabajo es la **propuesta de escenario**, no un listado de influencers.

**1. Lectura estratégica.** No hace falta «un detector de YouTube»: hace falta saber qué hace ya `descubrir.js` y añadir,
si falta, el *porqué podría llenar un Thinkglao* como propuesta de escenario con evidencia. Las ventas no existen como dato
en la app: no se puede prometer «llenará»; se puede mostrar señales públicas (temas, audiencia, formato) y aprender de
los thinkglaos ya hechos.

**2. Decisiones.** Reutilizar `descubrir.js`/`apify.js` antes de crear nada · la unidad es la propuesta de escenario, no el
canal · nada de contacto ni disponibilidad inferidos · medir qué propuestas acaban en thinkglao (aprender) · fuera: CRM,
scoring opaco con IA, envío automático de invitaciones.

**3. Prompt** (pasa la forma de `revisar_prompt.py`, modo completo; el juicio lo dan la autocrítica y el revisor aparte):
```text
ACTÚA COMO
Ingeniero del repo casting-thinkglao (Node, Netlify Functions, Supabase) y editor de It's Time To Think.

OBJETIVO
Que el equipo de ITTT vea, para cada canal de YouTube candidato, una propuesta de escenario con su porqué (qué historia
aguantaría 18 minutos y qué pregunta atraería público) apoyada en evidencia pública, y pueda Audicionar o Descartar.

CONTEXTO DEL PROYECTO
- App interna de ITTT para descubrir, valorar e invitar ponentes; la unidad es la propuesta de escenario (README).
- Existen descubrir.js, apify.js, popularidad.js y semanal.js (verificar en repositorio qué hacen y con qué fuentes).
- Datos en Supabase, esquema casting; data/ lleva contactos profesionales: no se toca ni se expone.
- Doctrina ITTT: un thinkglao no es una conferencia genérica ni un funnel de influencers; no se atribuye disponibilidad,
  honorarios, contacto ni interés sin evidencia.

REGLA PRINCIPAL
No empieces implementando. Primero inspecciona el repositorio, demuestra qué existe y presenta un plan mínimo.

FASE 0 — AUDITORÍA OBLIGATORIA
- Lee README, PORT-SUPABASE.md, SEGURIDAD-DESPLIEGUE.md, progress.md, checks.md y los módulos citados.
- Verifica: ¿descubrir.js ya busca en YouTube? ¿con la YouTube Data API oficial o con un actor de Apify? ¿qué cuota y coste?
- Verifica si existe ya algún campo de «porqué» o de propuesta en el esquema casting.
- Verifica si hay datos de asistencia o ventas de thinkglaos en algún sitio del repo (si no, dilo: no se inventan).
- Entrega: qué existe, qué falta, riesgos y el plan mínimo por capas con su check.

FASE 1 — CONTRATO DE PRODUCTO
- Usuario: el equipo editorial de ITTT (roles editor y lector ya existen).
- Flujo: búsqueda semanal → bandeja de candidatos → propuesta de escenario con evidencia → Audicionar / Descartar con motivo.
- Wireframe en texto de la bandeja y de la ficha de propuesta.
- Estados: sin candidatos, cuota de API agotada, canal borrado, duplicado, sin permiso (lector).
- Fuera: invitaciones automáticas, contacto, scoring opaco.

FASE 2 — DATOS Y CONTRATOS
- Solo los campos que falten para la propuesta: historia candidata, pregunta gancho, evidencias (URL de vídeo + minuto).
- Id estable por canal; un descartado no reaparece. Cada evidencia con su URL; nada sin fuente.

FASE 3 — IMPLEMENTACIÓN
- Capa a capa: esquema → función que arma la propuesta → bandeja. Check en verde y commit por capa.
- Reutiliza lo que haga descubrir.js; si usa Apify, respeta su cuota y su coste.

FASE 5 — PRUEBAS
- Tests de la lógica de propuesta y de no-reaparición; prueba manual del flujo en el navegador con datos reales.

CRITERIOS DE ACEPTACIÓN
1. Cada propuesta muestra al menos 1 evidencia con URL de vídeo y minuto; sin evidencia no se muestra.
2. Al descartar con motivo, el mismo canal no vuelve a aparecer en las 4 búsquedas semanales siguientes.
3. Un usuario con rol lector ve la bandeja pero no puede Audicionar ni Descartar.
4. Con la cuota de API agotada, la bandeja enseña el aviso y la última búsqueda buena, sin errores en consola.

RESTRICCIONES
- Solo la API oficial de YouTube o el actor ya en uso; nada tras login ni scraping de comentarios.
- Ningún dato de contacto nuevo; data/ no se expone. No inventar audiencias ni ventas.
- Voz y tokens de la app existente.

NO CONSTRUIR TODAVÍA
- CRM de ponentes, envío de invitaciones, predicción de ventas, puntuación con IA sin evidencia.

ENTREGA
- Auditoría y plan; archivos tocados; tests con su salida; checks.md y progress.md al día; lo no medido, dicho.

EMPIEZA POR LA FASE 0.
```

**4. Comprobación final.** Sin verificar desde aquí: qué hace exactamente `descubrir.js` y si hay datos de asistencia.
La FASE 0 lo resuelve. La primera ejecución debe devolver solo el informe de auditoría y el plan, sin código.

## 2 · Mejorar un prompt de Perplexity
**Fallos típicos del original** (y su arreglo):
1. Empieza por «crea una app con Next.js, Prisma y OpenAI» → sin auditar lo que hay ni justificar el stack.
2. Cifras de mercado sin fuente («el 73 % de las empresas…») → fuera, o «verificar en fuente primaria».
3. «Debe ser moderno e intuitivo» → criterios observables.
4. Promete integraciones que no consta que existan → tareas de verificación en la FASE 0.
5. No dice qué no construir → sección explícita.
6. Mezcla lo que quiere Juan con lo que «suele hacerse» → se conserva la intención, se quita el relleno.
La respuesta devuelve el prompt **entero reescrito** con la plantilla, no una lista de consejos.

## 3 · Fuera de TheNomba: una herramienta suelta
**Petición:** «Prepárame un prompt para un script que ordene las facturas PDF de mi carpeta de descargas por mes».
- Contexto: lo pone la carpeta, no ninguna marca. Ninguna doctrina de TheNomba aplica.
- Siempre aplican: Regla #0, privacidad (las facturas llevan datos personales: nada sale del Mac, nada se sube a
  servicios externos), no borrar ni mover sin modo en seco primero, cierre con evidencia.
- Prompt **corto**: OBJETIVO · FASE 0 (listar qué hay, sin tocar) · CAMBIO (modo `--seco` primero, luego mover con
  registro deshacer) · CRITERIOS (n.º de ficheros antes = después; un `--deshacer` lo devuelve todo) · RESTRICCIONES
  (sin red, sin dependencias) · ENTREGA.
