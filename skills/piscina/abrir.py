#!/usr/bin/env python3
"""Abre una carpeta como bóveda de Obsidian: la registra si falta (con copia del registro) y la abre.
Uso: python3 abrir.py [ruta]   (por defecto la piscina, ~/Spacexito/memoria)"""
import json, secrets, shutil, subprocess, sys, time, urllib.parse
from pathlib import Path

ruta = Path(sys.argv[1] if len(sys.argv) > 1 else "~/Spacexito/memoria").expanduser().resolve()
reg = Path("~/Library/Application Support/obsidian/obsidian.json").expanduser()
assert ruta.is_dir(), f"no existe {ruta}"
d = json.loads(reg.read_text()) if reg.is_file() else {"vaults": {}}
if str(ruta) not in {v["path"] for v in d["vaults"].values()}:
    if subprocess.run(["pgrep", "-x", "Obsidian"], capture_output=True).returncode == 0:
        sys.exit("Obsidian está abierto: ciérralo (⌘Q) y repite, o añádela a mano con «Open folder as vault».")
    if reg.is_file():
        shutil.copy(reg, reg.with_suffix(".json.bak"))
    d["vaults"][secrets.token_hex(8)] = {"path": str(ruta), "ts": int(time.time() * 1000)}
    reg.parent.mkdir(parents=True, exist_ok=True)
    reg.write_text(json.dumps(d))
    print(f"registrada: {ruta}")
subprocess.run(["open", "obsidian://open?path=" + urllib.parse.quote(str(ruta / "00-INDICE.md") if (ruta / "00-INDICE.md").is_file() else str(ruta))], check=True)
print(f"abierta: {ruta}")
