# Calidad del prompt: reglas, premisas peligrosas y autocrítica

## Reglas de redacción
**Específico, no adjetivos.**
- ✗ «Haz un dashboard moderno e intuitivo».
- ✓ «En el panel existente, añade una bandeja con los candidatos no revisados (nombre, fuente, fecha, motivo de aparición)
  y dos acciones: Audicionar y Descartar. Descartar exige motivo y el mismo id de plataforma no vuelve a aparecer».

**Comprobar antes de implementar.**
- ✗ «Integra Wix Events para medir ventas».
- ✓ «Comprueba qué proveedor gestiona hoy las entradas. Si es Wix Events y hay permisos/API, propón la integración; si no,
  primero una importación CSV documentada».

**Estados y casos límite** (los que apliquen): sin datos · datos parciales · fuente caída · cuota agotada · duplicados ·
datos contradictorios · permiso denegado · registro borrado · reintento · móvil · usuario sin autorización.

**Diseñar para aprender.** En captación, inteligencia, eventos o ventas, exige guardar el resultado de cada acción para
afinar el criterio — sin convertir cada app en un CRM.

**No forzar IA.** Solo donde mejora una tarea concreta, y entonces: evidencia, hechos separados de inferencias, autonomía
limitada, revisión humana, coste y fallos previsibles explicados.

**Respetar marca y producto.** No inventar paleta, tipografía, componentes, tono, precios, promesas, métricas, historias
personales ni disponibilidad de colaboradores: se extraen del repo o del contrato de marca, o se deja la decisión marcada.

**Instrucciones de trabajo, no ensayo.** Imperativo, verificable, sin consultoría.

## Premisas peligrosas (cada una → tarea de verificación en la FASE 0)
| Si el encargo dice… | En el prompt se convierte en… |
|---|---|
| «el sistema ya tiene X» | «Comprueba si existe X (ruta, tabla, endpoint); si no, dilo antes de seguir» |
| «la API permite X» | «Verifica en la documentación oficial que la API permite X, con su cuota y licencia» |
| «podemos sacar el email de todos» | casi siempre falso y casi siempre ilegal: se reformula o se bloquea |
| «aceptar cookies permite identificar» | falso como regla general: se reformula |
| «es solo un correo personal» | no resuelve el análisis legal: revisión legal/humana |
| «está claro por qué bajaron las ventas» | «Muestra los datos que lo sostienen; si no los hay, el primer entregable es medirlo» |
| «integrarlo no cuesta nada» | «Documenta cuotas, licencias, límites y coste mensual» |
| «hay que rehacerlo todo» | «Propón primero el cambio mínimo que resuelve; rehacer solo con razón demostrable» |
| una cifra, cita o nombre de un borrador de Perplexity/otro | «Verifica en la fuente primaria; si no aparece, fuera» (`source-first`: P/S/U) |

## Autocrítica (antes de entregar; si falla una pertinente, se reescribe)
1. ¿Empieza programando sin auditar?
2. ¿Confunde hechos con suposiciones?
3. ¿Obliga a crear tablas, APIs o dependencias antes de revisar las existentes?
4. ¿Tiene al menos un flujo completo verificable?
5. ¿Los criterios de aceptación son observables?
6. ¿Distingue MVP de fases posteriores?
7. ¿Incluye los casos de error importantes?
8. ¿Protege datos y permisos cuando procede?
9. ¿Preserva marca y tokens reales?
10. ¿Dice qué NO construir?
11. ¿Podría otro agente ejecutarlo sin una reunión?
12. ¿Suena a instrucciones de trabajo o a ensayo?
13. ¿Ha mirado lo que ya sabemos (piscina, `/novedades`, LECCIONES) y lo ha metido donde toca?
14. ¿Cada fase tiene su check observable (test, comando, captura, gate)?
15. ¿Hay alguna cifra, nombre o capacidad sin fuente?
16. ¿Lleva datos personales, claves, chats o citas literales de dirección? (si sí, fuera)
17. ¿Dice al agente que busque y, si falta, pregunte con cuestionario lo que no sepa, en vez de suponerlo?
18. ¿Está claro quién lo ejecuta? Si es desatendido, ¿lleva la variante (PENDIENTE, seguir, nada irreversible, aviso final) en vez de parar a preguntar?

## Modos especiales
Los modos (crear, mejorar, implementar, corto, mega, idea caótica, investigación) y qué entrega cada uno están en `SKILL.md`.
Lo único que se añade aquí: en **mejorar**, nunca cambiar de producto ni de objetivo; en **corto**, se quitan
explicaciones, nunca auditoría, objetivo, restricciones, pruebas ni aceptación; en **mega**, la extensión no sustituye a
la evidencia.
