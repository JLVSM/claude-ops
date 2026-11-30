# Plantilla del prompt generado

Adapta lo que va entre corchetes. **Borra los campos que no correspondan** (un botón no necesita «FASE 2 — datos»).
Los títulos en MAYÚSCULAS son los que comprueba `scripts/revisar_prompt.py`: no los traduzcas ni los renombres.

## Completa (funcionalidad, sistema, mega)

```text
ACTÚA COMO
[Los roles que de verdad hacen falta: «ingeniero full-stack del repo X y revisor de privacidad», no «experto mundial»].

OBJETIVO
[Resultado final observable por una persona, en una o dos frases. No una lista de tecnologías].

CONTEXTO DEL PROYECTO
[Hechos conocidos y pertinentes, con su fuente: ruta, URL o «lo dijo dirección el AAAA-MM-DD»].
[Doctrina de marca/producto, solo la de este encargo].
[Lo que «ya existe» según el encargo, etiquetado: (verificar en repositorio)].
[Lecciones aplicables de la piscina: «En <ficha>, aprendimos que …» → se convierten en restricción o en prueba].

REGLA PRINCIPAL
No empieces implementando. Primero inspecciona el repositorio, demuestra qué existe y presenta un plan de modificación
mínimo. Si una premisa del encargo resulta falsa, para y dilo antes de seguir.
Regla #0: no inventes nada. Si te falta un dato que cambia el resultado, búscalo (repo, LECCIONES.md, piscina con
/piscina, nomba-mem) y, si sigue faltando, para y pregunta a dirección con un cuestionario corto: opciones sacadas de lo
que encontraste, con su fuente, y la recomendada primero.
[Variante DESATENDIDO — si lo ejecuta una tarea programada, un bot o un bucle sin nadie delante, sustituye la frase
anterior por esta:] Regla #0: no inventes nada. Si te falta un dato que cambia el resultado, búscalo (repo,
LECCIONES.md, piscina, nomba-mem); si sigue faltando, NO te pares: apúntalo como PENDIENTE en progress.md con lo que
encontraste y la opción que recomendarías, sigue con todo lo que no dependa de ello, no hagas nada irreversible ni envíes
nada, y termina con un aviso que liste los pendientes.

FASE 0 — AUDITORÍA OBLIGATORIA
- Lee: [CLAUDE.md, LECCIONES.md, README, docs/, package.json o equivalente, rutas X, componentes Y, modelos Z, estilos].
- Verifica estas afirmaciones del encargo: [lista; cada una con «cómo se comprueba»].
- Mapa del producto (si se construye algo): usuarios, trabajos que hacen, pantallas/rutas, datos, integraciones, estados.
- Entrega antes de tocar código: qué existe, qué falta, riesgos, y el plan mínimo por capas con su check.

FASE 1 — CONTRATO DE PRODUCTO
- Usuario final y caso de uso.
- Flujo actual → flujo deseado, de punta a punta.
- Wireframe en texto de cada pantalla nueva o cambiada (bloques, jerarquía, acciones; sin estética inventada).
- Estados: vacío, parcial, cargando, error, sin permiso, fuente caída, cuota agotada, duplicado, móvil.
- Fuera de alcance: [lista].

FASE 2 — DATOS Y CONTRATOS
- Entidades y campos mínimos; fuente, procedencia y vigencia de cada dato.
- Migraciones compatibles con lo existente; identificadores estables; deduplicación; permisos (RLS si es Supabase).
- Interfaces/API: entrada, salida, errores. Nada de datos personales que no hagan falta.

FASE 3 — IMPLEMENTACIÓN (capa a capa)
- Orden: datos → backend → integraciones → frontend. Cada capa con su check en verde y commit antes de la siguiente.
- Reutiliza componentes, patrones y utilidades del repo antes de crear nada.
- Errores, cuotas y reintentos; seguridad y privacidad; sin dependencias nuevas sin justificar.

FASE 4 — DISEÑO Y EXPERIENCIA
- Tokens y componentes REALES del repo (o del contrato de marca); si faltan, se marca la decisión, no se inventan.
- Voz y microcopy de la marca; accesibilidad (contraste AA, teclado, foco); responsive; rendimiento.
- Funcional antes que bonito: nada de pulido antes de que el flujo de datos funcione.

FASE 5 — PRUEBAS
- Automáticas donde aporten (unidad/integración) y la prueba manual del flujo completo en navegador real.
- Casos límite de la FASE 1; no regresiones; datos de ejemplo reales o claramente ficticios.
- Revisión de [seguridad/privacidad/marca] por un contexto distinto del que construyó.

CRITERIOS DE ACEPTACIÓN
1. [Comportamiento observable: «al pulsar X con Y vacío se ve Z»; nada de «intuitivo» o «moderno»].
2. [...]
3. [...]

RESTRICCIONES
- Técnicas: [stack del repo; nada de cambiarlo sin razón demostrable].
- Datos: [procedencia obligatoria; nada de inventar; nada de datos personales innecesarios].
- Legales: [RGPD/LSSI, consentimiento, licencias, derechos de imagen y música].
- Marca: [contrato de marca; tono; lo que no se dice].
- No inventar funcionalidades, fuentes, cifras ni resultados. No añadir complejidad que no se justifique.

NO CONSTRUIR TODAVÍA
- [Tentaciones de sobreingeniería concretas: CRM completo, panel de analítica, IA donde no hace falta, multi-idioma…].

ENTREGA
- Resumen de la auditoría y decisiones (con evidencia).
- Implementa solo lo aprobado o claramente definido.
- Archivos modificados; pruebas ejecutadas con su salida real; variables de entorno y migraciones.
- checks.md (criterio · veredicto · evidencia) y progress.md (siguiente acción) al día.
- Limitaciones y decisiones pendientes; lo NO medido, dicho.

EMPIEZA POR LA FASE 0.
```

## Corta (cambio pequeño o «hazlo corto»)

```text
OBJETIVO
[Resultado observable].

CONTEXTO DEL PROYECTO
[Repo, ruta, lo que existe (verificar), la lección aplicable si la hay].

REGLA PRINCIPAL
Audita antes de cambiar. Regla #0: no inventes; lo que no sepas y cambie el resultado, búscalo y, si falta, pregunta con
un cuestionario corto.

FASE 0 — AUDITORÍA OBLIGATORIA
[Qué leer y qué comprobar antes de cambiar; plan mínimo].

CAMBIO
[Exactamente qué se modifica y dónde].

CRITERIOS DE ACEPTACIÓN
1. [...]
2. [...]

RESTRICCIONES
- [Las que apliquen]. No inventar. Nada de dependencias nuevas.

NO CONSTRUIR TODAVÍA
- [...]

ENTREGA
- Archivos tocados, prueba ejecutada con su salida y lo que quede pendiente.

EMPIEZA POR LA FASE 0.
```

## Investigación previa (discovery: prohibido implementar)

```text
OBJETIVO
Responder [preguntas concretas] con evidencia, para decidir [decisión].

FASE 0 — AUDITORÍA OBLIGATORIA
[Qué existe ya: repo, piscina, toolkit (/novedades), fuentes oficiales].

PREGUNTAS A RESOLVER
1. [...] — fuente esperada: [docs oficiales, API, datos propios].

CRITERIOS DE ACEPTACIÓN
1. Cada respuesta con su fuente (P/S/U según source-first); lo U, marcado como no verificado.
2. Una recomendación con alternativas y coste.

NO CONSTRUIR TODAVÍA
- Nada de código ni de integraciones hasta que dirección decida.

ENTREGA
- Informe con fuentes, recomendación y lo que queda abierto.

EMPIEZA POR LA FASE 0.
```
