#!/usr/bin/env python3
"""Agrega una corrida al registro de corridas de la base (una línea JSON por corrida).

Uso:
  python3 "9. Sistema/corridas/registrar.py" --skill cierre --quien Ana --resultado ok \
      [--area Administración] [--disparo manual|rutina] [--problema "texto" ...] \
      [--escribio "1. Áreas/Administración/STATUS.md" ...] [--nota "texto"]

Escribe en 9. Sistema/corridas/AAAA-MM-<quien>.jsonl: un archivo por persona y por mes, así dos
personas no escriben el mismo archivo a la vez. Solo agrega; nunca reescribe una línea.
No guarda datos personales de nadie: solo el nombre de quien corrió (el de la tabla de personas).
"""
import argparse
import datetime as dt
import json
import re
import sys
import unicodedata
from pathlib import Path

RESULTADOS = ("ok", "con-problemas", "fallo")


def base():
    for padre in Path(__file__).resolve().parents:
        if (padre / "CLAUDE.md").exists() and (padre / "9. Sistema").is_dir():
            return padre
    sys.exit("No encontré la base.")


def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") or "sin-nombre"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--skill", required=True)
    p.add_argument("--quien", required=True, help="persona, o rutina:<nombre> si corrió sola")
    p.add_argument("--resultado", required=True, choices=RESULTADOS)
    p.add_argument("--area", default="")
    p.add_argument("--disparo", default="manual", choices=("manual", "rutina"))
    p.add_argument("--problema", action="append", default=[])
    p.add_argument("--escribio", action="append", default=[])
    p.add_argument("--nota", default="")
    a = p.parse_args()
    if a.resultado != "ok" and not a.problema:
        sys.exit("Si el resultado no es ok, anotá al menos un --problema.")
    ahora = dt.datetime.now().astimezone()
    linea = {"cuando": ahora.isoformat(timespec="seconds"), "skill": a.skill, "area": a.area,
             "quien": a.quien, "disparo": a.disparo, "resultado": a.resultado,
             "problemas": a.problema, "escribio": a.escribio, "nota": a.nota}
    carpeta = base() / "9. Sistema" / "corridas"
    destino = carpeta / f"{ahora:%Y-%m}-{slug(a.quien)}.jsonl"
    with destino.open("a", encoding="utf-8") as f:
        f.write(json.dumps(linea, ensure_ascii=False) + "\n")
    print(f"registrada: {a.skill} · {a.resultado} · {destino.name}")


if __name__ == "__main__":
    main()
