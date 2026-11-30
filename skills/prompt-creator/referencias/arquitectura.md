# Visión de arquitectura de producto (webs, apps, herramientas)

Cuando el encargo **construye algo**, el prompt no pide «haz una app»: pide al agente que primero levante los planos
y después la obra, en este orden. Los modelos y ejemplos salen de lo nuestro — nunca de la imaginación.

## 1. Mapa del producto (antes de cualquier pantalla)
- **Para quién y para qué:** usuarios (rol, contexto, dispositivo) y el trabajo que vienen a hacer (*job*), en una frase cada uno.
- **El resultado visible:** qué ve o consigue la persona cuando funciona (una frase; es el criterio de aceptación n.º 1).
- **Lo que ya existe:** repo, datos, integraciones, piezas reutilizables → se verifica en la FASE 0, no se supone.
- **La idea que gobierna** (webs): una metáfora o idea que solo esta marca podría tener; si otra marca pudiera poner su
  logo y publicarla, se rehace (*test de sustitución*, `kit-web-expert/README.md` §0, punto 3).

## 2. Planos
| Plano | Qué contiene | Cómo se pide en el prompt |
|---|---|---|
| **Mapa de pantallas / rutas** | cada pantalla o ruta, quién entra, de dónde viene, a dónde va | lista o árbol en la FASE 1 |
| **Wireframe en texto** | por pantalla: bloques en orden, jerarquía, acciones, qué dato pinta cada bloque. Sin colores ni tipografías inventadas | caja ASCII o lista anidada en la FASE 1 (ejemplo abajo) |
| **Flujo** | de punta a punta, con sus estados: vacío, parcial, cargando, error, sin permiso, fuente caída, cuota, duplicado, móvil | FASE 1 |
| **Modelo de datos** | entidades, campos mínimos, procedencia y vigencia, identificadores, permisos (RLS) | FASE 2 |
| **Contratos** | API/funciones: entrada, salida, errores; eventos; cuotas | FASE 2 |
| **Mapa de piezas** | qué componentes existen ya (reutilizar) y cuáles faltan (crear) | FASE 0 → FASE 3 |

**Wireframe en texto (formato):**
```
[Pantalla: Bandeja de candidatos]  ← entra desde: menú «Casting»
┌ Cabecera: título · contador de no revisados · filtro por fuente
├ Lista (orden: fecha desc)
│   └ Tarjeta: nombre · fuente · fecha · motivo de aparición · [Audicionar] [Descartar*]
│       *Descartar pide motivo; el id de plataforma no vuelve a aparecer
├ Vacío: «No hay candidatos nuevos» + cuándo fue la última búsqueda
└ Error de fuente: aviso + reintentar; la lista anterior sigue visible
```

## 3. Bases
- **Stack:** el del repo manda.
  - **Webs de marketing de TheNomba / Nomba College** (thenomba.com, landings, popups, CMS): viven en **Framer** → skill
    `/framer` y las fichas de `piezas/webs/` hechas en Framer. No se rehacen en Next.
  - **Apps y herramientas de TheNomba sin repo previo:** el canónico — Vite+React o Next + Tailwind · Supabase (Auth, RLS,
    Storage, Edge) · Netlify (`claude-ops-ref/references/thenomba-stack-canonical.md`).
  - Excepción: el Studio (Remotion + Fastify), que no es plantilla de nada.
- **Diseño como contrato:** hoja de marca → `DESIGN.md` con tokens que citan su origen → componentes
  (`kit-web-expert/README.md` §3-§5). Si la marca tiene contrato (`~/Spacexito/memoria/marcas/<marca>.brand.json`), manda.
- **Referencias (las cuatro fuentes, kit §0, punto 1):** líderes de la categoría (5-8 + una anti-referencia), ejemplos de
  diseño de galerías, 2-3 ejemplos por componente, y los fundamentos nombrados (rejilla, escala tipográfica, lógica de
  color, jerarquía). Punto de partida: `~/Claudito/Security/referencias/kit-web-expert/biblioteca.json`
  (guías, categorías e ítems curados) — es suelo, no techo.
- **Herramientas:** cada librería o servicio pasa por `/novedades` (veredicto del toolkit) antes de entrar en el prompt.

## 4. Orden de obra (las puertas, con la MISMA numeración que la plantilla)
Adaptado del workflow `claude-ops-ref/playbooks/startup-creator-workflow.md` y de `layer-by-layer`:
| Fase de la plantilla | Obra | Artefacto | Puerta |
|---|---|---|---|
| FASE 0 · auditoría | spec y lo que existe | `docs/BRIEF.md` o el informe de FASE 0 | dirección aprueba el plan mínimo |
| FASE 1 · contrato | arquitectura y diseño como contrato | `docs/ARCHITECTURE.md` + `DESIGN.md` | contratos escritos antes de píxeles |
| FASE 2 · datos | modelo, migraciones, permisos | esquema + tests | tests de datos en verde |
| FASE 3 · implementación | fundación (lógica con tests, API) y superficies (una pantalla por vez, inspector de elementos) | código | `npm test` + typecheck; QA en navegador real, 0 errores de consola |
| FASE 4 · experiencia | pulido | — | `gate.py web`, contraste AA, `prefers-reduced-motion`, capturas a 3 anchos |
| FASE 5 · pruebas | flujo completo y casos límite; revisor aparte | informe | criterios de aceptación con evidencia |
| ENTREGA | despliegue (si toca) y cierre | URL + ficha | checklist de seguridad tras desplegar · `/piscina subir` |

## 5. Modelos de casa (fichas reales en la piscina, para imitar o evitar)
Léelas antes de un encargo parecido; sus «Lo que aprendimos» entran en el prompt como restricción o prueba.
| Si el encargo es… | Mira | Lo que enseña |
|---|---|---|
| web de celebración / 3D / datos en vivo | `~/Spacexito/memoria/piezas/webs/1000-nombas.md` | sin build, `site/` como único publicado; el LCP nunca espera a una librería; memorial en texto mejor que en 3D |
| rediseño de web o app con pantalla de acceso | `piezas/webs/nomba-rehaul.md` | contraste medido por fondo; derechos de cada fondo por escrito |
| checkout / precios / Stripe | `piezas/webs/checkout-redesign.md` + skill `/checkout` | incoherencias de copy entre Stripe y la web; probar en modo test |
| plataforma editorial / datos públicos | `piezas/webs/elecciones-29n.md` | marca, legal y procedencia de cada dato |
| popup, ticker, campaña en web | `campanas/popup-puertas-abiertas.md` + skill `/popup-video` | ramas por versión; medir origen de clics antes de atribuir altas |
| herramienta interna con datos | `metodos/transparencia-redes.md`, `metodos/montador-clases-nomba.md` | API oficial antes que scraping; regenerar sin cambios reproduce lo entregado |
| test, quiz o lead magnet | `~/Claudito/campaign-factory/docs/METODOLOGIA-TESTS.md` · `campanas/AUDITORIA-APRENDIZAJES.md` · `campanas/campaign-factory.md` | la primera pregunta es la palanca; medir dónde se cae la gente |
| conversión y medición | `campanas/MEDICION-POR-SITIO.md` · skills `/premium-web-craft`, `/leads`, `/check-ads` | dónde se mide cada sitio; atribuir con datos, no con intuición |
| cualquier otro | `~/Spacexito/memoria/proyectos/claudito-por-tipo.md` | el índice de todo lo hecho, por tipo, con su ficha cuando la hay |

## 6. Lo que el prompt prohíbe en arquitectura
- Arquitectura nueva cuando una ampliación pequeña resuelve (justificar con `triangulate-references` si no).
- Un CRM, un panel de analítica o una capa de IA «por si acaso».
- Dependencias o SaaS para no leer el código existente.
- Plantillas como base (son referencia, nunca punto de partida).
- Pulido antes de que el flujo de datos funcione.
