# La metodología de la casa, como cláusulas de prompt

Cada fila: **cuándo aplica** → **la cláusula que se pega en el prompt** → de dónde sale (para que el agente pueda leerla).
Elige solo las que el encargo necesita. Pegar las veinte en un cambio de botón es ruido.

## Siempre
| Cuándo | Cláusula para el prompt | Origen |
|---|---|---|
| Falta un dato y nadie delante (tarea programada, bot, bucle) | «No te pares: apunta el dato como PENDIENTE en `progress.md` con lo encontrado y tu recomendación, sigue con lo que no dependa de él, nada irreversible ni enviado, y avisa al final con los pendientes.» | decisión de dirección (30-nov-2026) |
| Falta un dato | «Lo que no sepas y cambie el resultado: búscalo (memoria, nomba-mem, piscina, proyecto) y, si sigue faltando, para y pregunta a dirección con un cuestionario corto (opciones sacadas de lo encontrado, con fuente, la recomendada primero). Nunca lo supongas.» | decisión de dirección (30-nov-2026) · Regla #0 |
| Todo encargo | «Regla #0: no inventes. Cada dato, cifra, nombre o capacidad lleva su fuente; si no la hay, dilo y márcalo como no verificado.» | `claude-ops-ref/protocols/no-fabrication.md` |
| Hay repo | «Antes de añadir nada, inventaría lo que ya existe (scripts, componentes, patrones, convenciones) y reutilízalo.» | `protocols/survey-before-building.md` |
| Todo encargo | «Cierra con evidencia: rutas de salida y resultado real de las comprobaciones. Lo que no se midió, se dice.» | `playbooks/long-task-harness.md` §9 · CLAUDE.md global |
| Repo compartido | «Commitea solo tus ficheros, con `git add` de rutas concretas; nunca `git add -A`. Rama propia y PR; nada en `main` sin OK.» | memoria «commit solo lo mío» · `memoria/reglas.md` 2 |
| Varias sesiones | «Antes de escribir, `ls -lat` en la carpeta: si otra sesión tocó algo en la última hora, trabaja en un worktree.» | CLAUDE.md global, protocolo de sesiones |

## Construir (apps, webs, herramientas)
| Cuándo | Cláusula | Origen |
|---|---|---|
| Funcionalidad sin visión de conjunto | «Antes de diseñar, dibuja el mapa: resultado visible en una frase, usuarios, flujo de punta a punta, qué toca.» | `protocols/grand-scheme-first.md` |
| Varias capas | «Construye capa a capa: datos → backend → integraciones → frontend. Prueba cada capa de punta a punta antes de la siguiente; commit por capa.» | `protocols/layer-by-layer.md` · memoria «ladrillo a ladrillo» |
| Hay UI | «Funcional antes que bonito: ningún botón sin acción real ni pulido antes de que el flujo de datos funcione.» | `protocols/functional-first.md` |
| Web, landing, mini-app, pieza visual | «FASE 0 de referencias antes de prompts: 2-3 líderes de la categoría, lo nuestro que sirve, una anti-referencia y la restricción de marca. Cada parámetro de diseño traza a una referencia.» | `protocols/parametric-creation.md` · `Security/referencias/kit-web-expert/README.md` |
| Web | «Sigue el kit web de la casa: hoja de marca antes de tokens, `DESIGN.md` con los tokens, colores por pares medidos en cada tema (`scripts/contraste.py`), y pasa `python3 ~/Claudito/Security/scripts/gate.py web <fichero>` antes de entregar.» | `kit-web-expert/README.md` §3-§4 · CLAUDE.md global |
| Web de marketing de TheNomba | «La web vive en Framer: se trabaja con `/framer` (rama, staging, versión de vuelta atrás), no se rehace en otro stack.» | skill `/framer` · fichas de `piezas/webs/` |
| App de TheNomba | «Stack canónico salvo razón demostrable: Vite+React o Next + Tailwind; Supabase (Auth, RLS, Storage, Edge) como backend; Netlify. Primitiva de plataforma antes que infraestructura propia.» | `claude-ops-ref/references/thenomba-stack-canonical.md` |
| App que itera a ojo | «Monta pronto el inspector de elementos (⌘/Ctrl+⇧+E → descriptor + fichero:línea), solo para admins, con el acento de la marca.» | skill `/element-inspector` · CLAUDE.md global |
| >200 líneas de golpe | «Trocea: nada de generar más de ~200 líneas de una vez; cada trozo con su prueba.» | `protocols/chunk-size-protocol.md` |
| Arquitectura nueva | «Antes de proponer una arquitectura nueva, triangula con 2-3 referencias reales y justifica por qué no basta ampliar lo existente.» | `protocols/triangulate-references.md` |
| Herramienta, librería, SaaS | «Antes de recomendar, instalar o descartar nada, consulta `/novedades <término>` (veredicto del toolkit); si no está evaluado, se evalúa y se apunta.» | CLAUDE.md global · `Security/referencias/_index.md` |

## Ejecutar con seguridad
| Cuándo | Cláusula | Origen |
|---|---|---|
| Algo destructivo o irreversible | «Clasifica el radio de impacto (local / compartido / producción / externo) antes de ejecutar; lo irreversible, con OK humano.» | `protocols/blast-radius.md` · `memoria/reglas.md` 14 |
| Despliegue inicial o gordo | «Tras desplegar, pasa la lista BÁSICA y la MEDIA (`/gstack-cso`) del checklist de seguridad; sin informe no hay "hecho".» | `protocols/post-deploy-security-checklist.md` |
| Producción | «No toques producción sin OK: prepara, deja el comando escrito y pide aprobación.» | `memoria/reglas.md` 3 |
| Mismo error 3 veces | «Tres fallos iguales seguidos: para, cambia de enfoque o pregunta.» | `protocols/error-loop-detection.md` |
| Claves | «Ninguna clave en código, ficheros ni mensajes; servicios de pago solo por conectores MCP en lectura cuando así esté decidido.» | `memoria/reglas.md` 7 · `memoria/decisiones.md` |

## Tareas largas (varios ficheros, varias sesiones, autónomas)
| Cuándo | Cláusula | Origen |
|---|---|---|
| Siempre en largas | «Contrato antes de trabajar (entregable exacto, no-objetivos, criterios). `checks.md` (requisito · veredicto · evidencia · corrección) y `progress.md` (salidas, hecho con evidencia, decisiones, abierto, siguiente acción) al día tras cada etapa.» | `playbooks/long-task-harness.md` |
| Juicio (diseño, copy, seguridad) | «La revisión de juicio la hace un contexto aparte (subagente o sesión distinta) con el código y el contrato, nunca quien lo construyó.» | `long-task-harness.md` §6 · memoria «apps ladrillo a ladrillo» |
| Regla importante | «Codifica la regla dos veces: en prosa y en una puerta mecánica (test, hook, `gate.py`) que bloquee.» | `long-task-harness.md` §7 |
| Nunca | «Nunca debilites un check para que pase.» | `long-task-harness.md` §8 · `memoria/reglas.md` 6 |

## Datos, privacidad y comunicación
| Cuándo | Cláusula | Origen |
|---|---|---|
| Datos de personas | «Ningún dato personal que no haga falta; nada de enriquecer contactos, deducir correos ni convertir visitas o datos públicos en permiso de contacto.» | CLAUDE.md global (regla fundamental) · contexto Corporate |
| Fuentes externas | «Solo fuentes propias, públicas, APIs permitidas y documentación oficial. Nada de scraping tras login, CAPTCHA o paywall, ni datos filtrados, ni cookies de sesión.» | memoria «Reach» · `memoria/reglas.md` |
| Envíos (correo, mensajes, redes) | «Nada se envía ni se publica sin OK humano para ese mensaje; por defecto, borrador.» | CLAUDE.md global · `TECH-MAIL.md` |
| Cuentas y accesos de agentes | «Altas y accesos con tech@thenomba.com, solo con OK de dirección; contraseñas y 2FA los gestiona dirección.» | CLAUDE.md global (tech@) |
| Chats de dirección | «Nunca se copian chats ni citas literales de dirección en espacios compartidos; sus decisiones se resumen como "decisión de dirección (fecha): …".» | memoria «privacidad: chats de Juan» |

## Al cerrar
| Cuándo | Cláusula | Origen |
|---|---|---|
| Todo trabajo con aprendizajes | «Al terminar, deja la ficha con `/piscina subir <carpeta>` (qué se hizo en orden, auditoría, lo que aprendimos) y actualiza `LECCIONES.md` del proyecto (reescribe la línea, no añadas al final).» | skill `/piscina` · CLAUDE.md global (LECCIONES) |
| Artefacto para cliente | «Antes de entregar, `gate.py copy|web` y `corpus.py`; el juicio (test de 5 segundos, ¿suena a la marca?) lo hace un revisor aparte.» | CLAUDE.md global |
