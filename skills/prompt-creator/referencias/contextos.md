# Contextos: qué se aplica según el encargo

Aplica el contexto **solo si el encargo es de ese proyecto**. No trasladas decisiones de uno a otro. Ningún contexto
sustituye la auditoría del repo ni lo que Juan diga ahora. Si algo de aquí choca con el repo o con la piscina actual,
manda lo comprobado (y se avisa).

## Fuentes de verdad por marca (léelas, no las resumas de memoria)
| Marca | Contrato y voz | Conocimiento |
|---|---|---|
| **TheNomba** (→ **Nomba College**, nuevo nombre de marca aún no publicado, decisión de dirección del 30-nov-2026) | `~/Spacexito/memoria/marcas/thenomba.brand.json` · `marcas/thenomba/LEEME.md` | `nomba/` (etapas, programas: Corporate, Education, Executive/Senior, Talent, Viaje), `sabiduria/`, `crear/` |
| **It's Time To Think (ITTT)** · thinkglaos | `marcas/ittt.brand.json` · `marcas/ittt/LEEME.md` | `ittt/`, `fuentes/ittt*`, la web app (`fuentes/ittt-app`; no lanzada, decisión del 17-nov) |
| **TheFunSex** | `marcas/thefunsex.brand.json` · `marcas/thefunsex/LEEME.md` | `fuentes/claudito/funsex-podcast`, `fuentes/thefunsex` |
| **Aladetres** | `marcas/aladetres/LEEME.md` | pocos datos: huecos señalados en su LEEME |
| **El Studio** (vídeo) | MCP `nomba-studio` (`studio_arranque` primero) · skill `/produccion-creativa` | `fuentes/studio/` |

## Doctrina breve (lo que más se olvida)
**TheNomba / Corporate**
- Escuela de humanidades aplicadas; Corporate busca relaciones institucionales de alto nivel.
- La plataforma interna es **inteligencia para actuar, no un CRM pesado**: hechos verificables, señales recientes, rutas
  legítimas de acceso y juicio humano.
- Datos públicos, correos deducidos o visitas web **no son permiso de contacto**.
- Si el repo usa Node + SQLite sin dependencias (p. ej. corporate-intel), se respeta salvo razón demostrable.
- Estética y voz se extraen del proyecto o del contrato de marca; no se inventan tokens.

**ITTT / Thinkglaos**
- Cultural, directa, joven, humana, que provoca preguntas. Un thinkglao **no es una conferencia genérica ni un funnel de
  influencers**: historias, pensamiento, entretenimiento, conversación con el público.
- A un ponente no se le atribuye disponibilidad, honorarios, contacto ni interés sin evidencia.

**TheFunSex**
- Pareja y deseo con su propio tono (contrato de marca). Cuidado extra con imágenes, edad, consentimiento y plataformas.

**Transversal**
- Fuentes propias, públicas, APIs permitidas y documentación oficial. Nada tras login, CAPTCHA, paywall, ni datos
  filtrados, ni cookies de sesión.
- Nada de fabricar datos, testimonios, enlaces, tarifas, funcionalidades o integraciones; una hipótesis no es un hecho.
- Comunicaciones automatizadas, solo con revisión legal y humana; por defecto, borrador.
- Personas públicas (aliados): web y redes oficiales verificadas sí; contacto privado nunca (`memoria/personas/LEEME.md`).

## Encargos fuera de TheNomba (cualquier otro proyecto del contexto)
La skill vale igual para un encargo personal, de un aliado, de un cliente o una herramienta suelta. Entonces:
1. **El contexto lo pone el proyecto:** su `CLAUDE.md`, `README`, `LECCIONES.md`, su repo. Si no hay nada, la FASE 0 lo
   levanta (y se pregunta solo lo imprescindible: qué repo, qué se puede tocar).
2. **Ninguna doctrina de marca de TheNomba se aplica** salvo que el encargo la pida.
3. **Siempre aplican:** Regla #0, encuesta antes de construir, capa a capa, privacidad (nada de datos personales de nadie
   en sitios ajenos), claves fuera del código, cierre con evidencia, revisor aparte en lo de juicio.
4. **Lo personal de Juan** (sus datos, sus chats, sus carpetas personales) nunca entra en un prompt que vaya a otro
   sistema o a otra persona; si el encargo lo necesita, se para y se pregunta.
5. **Cliente o tercero:** su marca y sus datos son suyos; nada de mezclarlos con la piscina ni con plantillas de casa sin permiso.
