#!/usr/bin/env python3
"""Puerta determinista de /prompt-creator (0 €, stdlib). Comprueba la FORMA, no el juicio: un prompt que no la pasa no se
entrega; uno que la pasa aún necesita la autocrítica y, en mega o con datos/dinero/producción, un revisor aparte.

  python3 revisar_prompt.py <fichero|-> [--modo completo|corto|mega|investigacion]
  (alias: crear, mejorar, implementar, idea-caotica → completo · investigación → investigacion)

ERRORES (sale 1): sección obligatoria ausente o vacía · FASE 0 que no va primero o que manda saltarse la auditoría ·
cierre «EMPIEZA POR LA FASE 0.» que no es la última línea · restos de plantilla ([...], [Texto entre corchetes]) ·
criterios de aceptación insuficientes o vagos · cifra en el contexto sin fuente · sin cláusula de no inventar ·
dato personal, clave o cita literal.
AVISOS: adjetivos vagos fuera de los criterios · «ya existe/tiene» sin verificación · cifras sin fuente fuera del contexto ·
modo corto demasiado largo.
"""
import re
import sys
from pathlib import Path

SECCIONES = {
    "completo": ["OBJETIVO", "CONTEXTO DEL PROYECTO", "FASE 0", "CRITERIOS DE ACEPTACIÓN", "RESTRICCIONES",
                 "NO CONSTRUIR TODAVÍA", "ENTREGA"],
    "corto": ["OBJETIVO", "FASE 0", "CRITERIOS DE ACEPTACIÓN", "RESTRICCIONES", "ENTREGA"],
    "investigacion": ["OBJETIVO", "FASE 0", "CRITERIOS DE ACEPTACIÓN", "NO CONSTRUIR TODAVÍA", "ENTREGA"],
}
SECCIONES["mega"] = SECCIONES["completo"] + ["FASE 1", "FASE 3", "FASE 5"]
ALIAS = {"crear": "completo", "mejorar": "completo", "implementar": "completo", "idea-caotica": "completo",
         "idea caótica": "completo", "idea-caótica": "completo", "idea caotica": "completo", "investigación": "investigacion"}
MIN_CRITERIOS = {"completo": 3, "mega": 4, "corto": 2, "investigacion": 2}
MIN_PALABRAS = {"OBJETIVO": 6, "FASE 0": 12, "ENTREGA": 4, "RESTRICCIONES": 3}
VAGAS = (r"intuitiv\w*|modern\w*|bonit\w*|atractiv\w*|elegante\w*|user[- ]friendly|robust\w*|escalable\w*|"
         r"optimizad\w*|\bwow\b|impactante\w*|fluid[oa]s?\b|de calidad|se ve bien|\bfunciona\b|content[oa]s?\b|perfect\w*")
VERIFICABLE = re.compile(r"\d|`|/|\.\w{2,4}\b|\b(?:git|npm|python3?|curl|gate\.py|diff|status|exit|consola|captura|"
                         r"lighthouse|test\w*|log|error|aviso)\b", re.I)
SECRETOS = re.compile(r"(sk-ant-[\w-]{20,}|sk-[A-Za-z0-9]{16,}|[sprk]k_(?:live|test)_\w{16,}|whsec_\w{16,}|ghp_\w{20,}|"
                      r"github_pat_\w{20,}|AKIA[0-9A-Z]{16}|eyJ[\w-]{20,}\.[\w-]{10,}|xox[bpa]-[\w-]{10,}|"
                      r"-----BEGIN [A-Z ]*PRIVATE KEY)")
CITA = re.compile(r"(?:\bJuan\b|\b(?:direcci[oó]n|director[a]?|jefe)\b)[^\n«\"“']{0,25}[«\"“'][^»\"”'\n]{8,}[»\"”']", re.I)
DIRECCION = re.compile(r"\b(?:calle|c/|avda\.?|avenida|plaza|paseo|camino)\s[^\n]{2,60}\b\d{5}\b", re.I)
ROLES = ("tech@thenomba.com",)  # direcciones de rol de la casa (la cuenta de los agentes): no son datos personales
SIN_AUDITAR = re.compile(r"s[aá]ltate (?:la )?(?:fase 0|auditor[ií]a)|sin auditar|no (?:hace falta|hay que) "
                         r"(?:auditar|revisar el repo)|ponte a programar directamente", re.I)
PLANTILLA = re.compile(r"\[\.\.\.\]|^\s*(?:\d+[.)]|-)?\s*\[[A-ZÁÉÍÓÚÑ][^\]\n]{3,}\]\.\s*$", re.M)  # el relleno de la plantilla acaba en «].»
CIERRE = "EMPIEZA POR LA FASE 0"
CABECERA = r"^[ \t]*#*[ \t]*\**"


def _pc():
    """El filtro de datos personales de la piscina, si está; si no, uno mínimo."""
    try:
        sys.path.insert(0, str(Path("~/Spacexito/memoria/scripts").expanduser()))
        import piscina_check as pc  # noqa: E402
        return lambda t: pc.datos_personales(t, "prompt.md")
    except Exception:  # sin piscina en esta máquina: lo esencial
        tel, mail = re.compile(r"(?:\+34[\s.-]?)?[6789]\d{2}[\s.-]?\d{3}[\s.-]?\d{3}\b"), re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
        return lambda t: [x for x, r in (("teléfono", tel), ("email", mail)) if r.search(t)]


def _seccion(texto: str, nombre: str):
    m = re.search(CABECERA + re.escape(nombre) + r"\b", texto, re.M)
    return m.start() if m else None


def _bloque(texto: str, nombre: str) -> str:
    i = _seccion(texto, nombre)
    if i is None:
        return ""
    resto = texto[i:].split("\n", 1)[1] if "\n" in texto[i:] else ""
    m = re.search(CABECERA + r"[A-ZÁÉÍÓÚÑ0-9][A-ZÁÉÍÓÚÑ0-9 —–()/.-]{3,}\**[ \t]*$", resto, re.M)
    return resto[: m.start()] if m else resto


def revisar(texto: str, modo: str = "completo") -> tuple:
    modo = ALIAS.get(modo, modo)
    errores, avisos = [], []
    for s in SECCIONES[modo]:
        if _seccion(texto, s) is None:
            errores.append(f"falta la sección «{s}»")
        elif s in MIN_PALABRAS and len(re.findall(r"\w+", _bloque(texto, s))) < MIN_PALABRAS[s]:
            errores.append(f"la sección «{s}» está vacía o casi ({MIN_PALABRAS[s]} palabras mínimo)")
    f0 = _seccion(texto, "FASE 0")
    for otra in ("FASE 1", "FASE 2", "FASE 3", "CAMBIO"):
        j = _seccion(texto, otra)
        if f0 is not None and j is not None and j < f0:
            errores.append(f"«{otra}» va antes que la FASE 0: primero se audita")
    if SIN_AUDITAR.search(texto):
        errores.append("el prompt manda saltarse la auditoría: la FASE 0 es obligatoria")
    lineas = [l for l in texto.strip().splitlines() if l.strip()]
    if not lineas or not re.match(CABECERA + CIERRE + r"\.?\**\s*$", lineas[-1]):
        errores.append(f"el cierre «{CIERRE}.» tiene que ser la última línea, sola")
    if PLANTILLA.search(texto):
        errores.append("quedan restos de plantilla ([...] o [Texto entre corchetes]): rellénalos o bórralos")
    crit = _bloque(texto, "CRITERIOS DE ACEPTACIÓN")
    items = re.findall(r"^\s*(?:\d+[.)]|[-*•])\s+(.+)$", crit, re.M)
    if len(items) < MIN_CRITERIOS[modo]:
        errores.append(f"criterios de aceptación: {len(items)}; hacen falta al menos {MIN_CRITERIOS[modo]}")
    for n, it in enumerate(items, 1):
        v = re.search(VAGAS, it, re.I)
        if v and not VERIFICABLE.search(it):
            errores.append(f"criterio {n} vago («{v.group(0)}») y sin nada que comprobar: escríbelo como comportamiento observable")
        elif len(re.findall(r"\w+", it)) < 4:
            errores.append(f"criterio {n} demasiado corto para comprobarse: «{it.strip()[:40]}»")
    contexto = _bloque(texto, "CONTEXTO DEL PROYECTO")
    for linea in contexto.splitlines():
        if re.search(r"\d+(?:[.,]\d+)?\s?%|\d[\d.,]*\s?(?:€|\$|usuarios|personas|alumnos|clientes)", linea) and \
                not re.search(r"/|https?://|`|fuente|verificar|medid|seg[uú]n", linea, re.I):
            errores.append(f"cifra en el contexto sin fuente: «{linea.strip()[:70]}» (ruta, URL o «verificar»)")
    if not re.search(r"Regla #0|no inventes|no inventar|nada inventado|no (?:lo )?supongas", texto, re.I):
        errores.append("falta la cláusula de no inventar (Regla #0): lo que no se sepa se busca o se pregunta")
    if not re.search(r"pregunt|cuestionario|PENDIENTE", texto, re.I):
        avisos.append("no dice qué hacer cuando falte un dato: con alguien delante, cuestionario; desatendido, PENDIENTE y seguir")
    limpio = texto
    for r in ROLES:
        limpio = limpio.replace(r, "")
    datos = _pc()(limpio)
    if datos:
        errores.append("dato personal en el prompt: " + ", ".join(sorted(set(map(str, datos)))))
    if DIRECCION.search(limpio):
        errores.append("dirección postal en el prompt")
    if SECRETOS.search(texto):
        errores.append("parece una clave o un token: fuera del prompt")
    if CITA.search(texto):
        errores.append("cita literal de dirección: se escribe como «decisión de dirección (fecha): …», resumida")
    fuera = texto.replace(crit, "")
    for v in sorted({m.group(0).lower() for m in re.finditer(VAGAS, fuera, re.I)} - {"funciona", "contento", "contenta"}):
        avisos.append(f"adjetivo vago fuera de los criterios: «{v}» (¿se puede medir?)")
    for m in re.finditer(r"[^\n]*\b(ya (?:existe|tiene|está)|ya hay)\b[^\n]*", texto, re.I):
        if not re.search(r"verific|comprueb|confirm", m.group(0), re.I):
            avisos.append(f"«{m.group(1)}» sin pedir verificación: «{m.group(0).strip()[:80]}»")
    for linea in fuera.replace(contexto, "").splitlines():
        if re.search(r"\b\d+(?:[.,]\d+)?\s?%", linea) and not re.search(r"/|https?://|`|fuente|verific|medid|seg[uú]n|<|>|≥|≤",
                                                                         linea, re.I):
            avisos.append(f"cifra sin fuente: «{linea.strip()[:70]}»")
    if modo == "corto" and texto.count("\n") > 120:
        avisos.append(f"modo corto con {texto.count(chr(10))} líneas: ¿es de verdad corto?")
    return errores, avisos


def main(args: list) -> int:
    if not args:
        print(__doc__)
        return 2
    modo = args[args.index("--modo") + 1] if "--modo" in args else "completo"
    modo = ALIAS.get(modo.lower(), modo.lower())
    if modo not in SECCIONES:
        print(f"modo desconocido: {modo} (completo, corto, mega, investigacion; alias: {', '.join(sorted(ALIAS))})")
        return 2
    texto = sys.stdin.read() if args[0] == "-" else Path(args[0]).read_text()
    errores, avisos = revisar(texto, modo)
    for a in avisos:
        print(f"aviso: {a}")
    for e in errores:
        print(f"ERROR: {e}")
    print(f"prompt ({modo}): {'NO PASA' if errores else 'pasa la forma (el juicio: autocrítica y, si toca, revisor aparte)'}"
          f" · {len(errores)} errores · {len(avisos)} avisos")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
