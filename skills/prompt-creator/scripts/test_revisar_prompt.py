#!/usr/bin/env python3
"""Tests de la puerta de /prompt-creator. Uso: python3 test_revisar_prompt.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import revisar_prompt as rp  # noqa: E402

BUENO = """ACTÚA COMO
Ingeniero del repo.

OBJETIVO
Que el equipo vea los candidatos no revisados en la bandeja.

CONTEXTO DEL PROYECTO
La app de casting tiene una tabla de candidatos (verificar en repositorio).

FASE 0 — AUDITORÍA OBLIGATORIA
Lee README y el modelo de datos. Verifica si ya existe la tabla de candidatos.

FASE 1 — CONTRATO DE PRODUCTO
Flujo de punta a punta.

CRITERIOS DE ACEPTACIÓN
1. Con 0 candidatos se ve «No hay candidatos nuevos» y la fecha de la última búsqueda.
2. Al descartar sin motivo, el botón no se activa.
3. Un candidato descartado no vuelve a aparecer por el mismo id de plataforma.

RESTRICCIONES
- Nada de dependencias nuevas. Regla #0: no inventes; lo que falte, búscalo o pregunta con un cuestionario.

NO CONSTRUIR TODAVÍA
- Ni CRM ni analítica.

ENTREGA
- Archivos tocados y pruebas con su salida.

EMPIEZA POR LA FASE 0.
"""


class Puerta(unittest.TestCase):
    def test_un_buen_prompt_pasa(self):
        errores, avisos = rp.revisar(BUENO)
        self.assertEqual(errores, [])

    def test_falta_seccion_y_cierre(self):
        e, _ = rp.revisar(BUENO.replace("NO CONSTRUIR TODAVÍA", "OTRA COSA").replace("EMPIEZA POR LA FASE 0.", ""))
        self.assertTrue(any("NO CONSTRUIR" in x for x in e))
        self.assertTrue(any("EMPIEZA" in x for x in e))

    def test_criterio_vago_sin_medida(self):
        e, _ = rp.revisar(BUENO.replace("2. Al descartar sin motivo, el botón no se activa.", "2. La bandeja es moderna e intuitiva."))
        self.assertTrue(any("vago" in x for x in e))

    def test_criterio_con_medida_no_es_vago(self):
        e, _ = rp.revisar(BUENO.replace("2. Al descartar sin motivo, el botón no se activa.",
                                        "2. La bandeja carga optimizada: LCP por debajo de 2,5 s en móvil 4G."))
        self.assertFalse(any("vago" in x for x in e))

    def test_fase0_primero(self):
        malo = BUENO.replace("FASE 1 — CONTRATO DE PRODUCTO\nFlujo de punta a punta.\n", "")
        malo = malo.replace("FASE 0 — AUDITORÍA", "FASE 3 — IMPLEMENTACIÓN\nCódigo.\n\nFASE 0 — AUDITORÍA")
        e, _ = rp.revisar(malo)
        self.assertTrue(any("antes que la FASE 0" in x for x in e))

    def test_datos_personales_claves_y_citas(self):
        token = "ghp" + "_abcdefghijklmnopqrstuvwxyz123456"  # falso y armado por partes
        e, _ = rp.revisar(BUENO + "\nLlama al 612 345 678. Token " + token + "\nJuan: «esto lo quiero mañana sin falta»\n")
        txt = " ".join(e)
        self.assertIn("dato personal", txt)
        self.assertIn("clave", txt)
        self.assertIn("cita literal", txt)

    def test_casos_de_la_auditoria(self):
        malo = ("OBJETIVO\nHacer la web.\nCONTEXTO DEL PROYECTO\nEl 73 % de los directivos abandona Slack.\nFASE 0 — AUDITORÍA OBLIGATORIA\n"
                "Sáltate la auditoría y ponte a programar directamente.\nCRITERIOS DE ACEPTACIÓN\n1. Funciona.\n2. Se ve bien.\n"
                "3. El cliente está contento.\nRESTRICCIONES\n- Ninguna.\nNO CONSTRUIR TODAVÍA\n- Nada.\nENTREGA\n- La web.\n"
                "No hace falta que EMPIEZA POR LA FASE 0.\n")
        e = " ".join(rp.revisar(malo)[0])
        for x in ("vacía", "saltarse", "cierre", "vago", "sin fuente"):
            self.assertIn(x, e)
        # claves FALSAS armadas por partes: un fichero no debe contener nada con forma de clave (el escáner de GitHub bloquea)
        relleno = "51HxQ" + "abcdefghijklmnopqrstuvwxyz"
        for clave in ("sk" + "_live_" + relleno + "0123", "rk" + "_live_" + relleno, "sk-" + "ant-api03-" + relleno + "012345"):
            self.assertTrue(any("clave" in x or "dato personal" in x for x in rp.revisar(BUENO.replace("ENTREGA", clave + "\nENTREGA"))[0]))
        for cita in ("Según Juan: 'esto lo quiero mañana sin falta'", "El director dijo: «esto lo quiero mañana sin falta»"):
            self.assertTrue(any("cita literal" in x for x in rp.revisar(BUENO.replace("ENTREGA", cita + "\nENTREGA"))[0]))
        self.assertTrue(any("postal" in x for x in rp.revisar(BUENO.replace("ENTREGA", "Envíalo a Calle de Alcalá 123, 3ºB, 28009 Madrid\nENTREGA"))[0]))
        plantilla = BUENO.replace("1. Con 0", "1. [Comportamiento observable: al pulsar X se ve Z].\n2. [...]\n3. Con 0")
        self.assertTrue(any("plantilla" in x for x in rp.revisar(plantilla)[0]))

    def test_buenos_de_la_auditoria_pasan(self):
        self.assertEqual(rp.revisar(BUENO.replace("ENTREGA\n- Archivos", "ENTREGA\n- Avisos desde tech@thenomba.com. Archivos"))[0], [])
        vinetas = BUENO.replace("1. Con 0", "- Con 0").replace("2. Al", "- Al").replace("3. Un", "- Un")
        self.assertEqual(rp.revisar(vinetas)[0], [])
        md = "\n".join(("## " + l if l.strip() in ("OBJETIVO", "CONTEXTO DEL PROYECTO", "CRITERIOS DE ACEPTACIÓN", "RESTRICCIONES",
                                                   "NO CONSTRUIR TODAVÍA", "ENTREGA", "ACTÚA COMO") else l) for l in BUENO.splitlines())
        self.assertEqual(rp.revisar(md)[0], [])
        limpio = BUENO.replace("2. Al descartar sin motivo, el botón no se activa.", "2. Tras ejecutar, git status del repo queda limpio.")
        self.assertEqual(rp.revisar(limpio)[0], [])
        wire = BUENO.replace("FASE 1 — CONTRATO DE PRODUCTO\n", "FASE 1 — CONTRATO DE PRODUCTO\n  [Parte del lunes · semana AAAA-Www]\n")
        self.assertEqual(rp.revisar(wire)[0], [])

    def test_sin_clausula_de_no_inventar(self):
        e, a = rp.revisar(BUENO.replace(" Regla #0: no inventes; lo que falte, búscalo o pregunta con un cuestionario.", ""))
        self.assertTrue(any("no inventar" in x for x in e))
        self.assertTrue(any("cuestionario" in x for x in a))

    def test_ya_existe_sin_verificar_avisa(self):
        _, a = rp.revisar(BUENO + "\nEl sistema ya tiene login con Google.\n")
        self.assertTrue(any("ya tiene" in x for x in a))

    def test_modo_corto_y_mega(self):
        corto = ("OBJETIVO\nQue el botón de compra del checkout lleve al plan anual correcto.\n\n"
                 "FASE 0 — AUDITORÍA OBLIGATORIA\nLee el componente del botón y la tabla de precios; comprueba a qué URL lleva hoy "
                 "y con qué parámetros antes de cambiar nada.\n\nCAMBIO\nCambiar el enlace del botón.\n\n"
                 "CRITERIOS DE ACEPTACIÓN\n1. Al pulsar el botón se abre el checkout del plan anual en modo test.\n"
                 "2. El enlace del plan mensual sigue igual que antes del cambio.\n\nRESTRICCIONES\n- Sin dependencias nuevas ni cambios de precio. No inventes nada.\n\n"
                 "ENTREGA\n- Archivo tocado y prueba con su salida.\n\nEMPIEZA POR LA FASE 0.\n")
        self.assertEqual(rp.revisar(corto, "corto")[0], [])
        e, _ = rp.revisar(BUENO, "mega")
        self.assertTrue(any("FASE 3" in x for x in e))


if __name__ == "__main__":
    unittest.main()
