# Skills de la casa (fuente de verdad)

Las skills de Claude Code que nacen en este trabajo viven **aquí**, con su historial. `~/.claude/skills/<skill>` es un
**enlace simbólico** a `skills/<skill>` de este repo: lo que se edite en cualquiera de los dos sitios es lo mismo y entra en git.

| Skill | Para qué |
|---|---|
| `piscina` | La piscina de conocimiento (`~/Spacexito/memoria`): consultar, alimentar, abrir, buscar, subir (fichas con lo aprendido) y auditar huecos |
| `obsidian` | Cómo se usa Obsidian en la casa: sintaxis, lo que sí y lo que no, Sync/Headless/CLI/Connectors con su veredicto, seguridad |
| `prompt-creator` | De idea, nota de voz o prompt de Perplexity a un prompt ejecutable con nuestra metodología; puerta `scripts/revisar_prompt.py` (con tests) |

**Reglas comunes:** Regla #0 (`protocols/no-fabrication.md`); lo que no se sabe se busca (memoria, nomba-mem, piscina,
proyecto) y lo que siga faltando se pregunta a Juan con un cuestionario corto, nunca se supone.

## Instalar o reparar los enlaces (en el Mac)
```bash
bash ~/Claudito/claude-ops-ref/skills/instalar.sh
```
Si ya hay una carpeta real con ese nombre en `~/.claude/skills`, la mueve a `~/.claude/skills/.respaldo-<fecha>/` antes de enlazar.

## Cambiar una skill
Edítala (en el repo o por el enlace), pasa sus tests si los tiene (`python3 skills/prompt-creator/scripts/test_revisar_prompt.py`)
y commit **solo de esa carpeta**. Una skill nueva de la casa: carpeta aquí + fila en esta tabla + `instalar.sh`.
