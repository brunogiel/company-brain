#!/usr/bin/env python3
"""Registro de correcciones: qué hizo mal Claude (o una skill), por dueño, y cuántas veces pasó.

Cada dueño (una skill o un área) tiene 9. Sistema/correcciones/<dueño>.md con una tabla:
    | # | Fecha | Qué falló | Dónde | Propuesta | Veces | Estado |

Uso:
  registrar.py --listar <dueño>                    filas abiertas
  registrar.py --listar-todo                       abiertas y reincidentes por dueño
  registrar.py --dueño X --fallo "..." --donde "..." --propuesta "..." --origen "..." --quien "..."
                                                   agrega una fila (1 vez)
  registrar.py --dueño X --fila N --origen "..." --quien "..."
                                                   la misma falla volvió a pasar: suma una vez
  registrar.py --dueño X --cerrar N --estado aplicado|descartado [--motivo "..."]

Desde la 2ª vez avisa: conviene un chequeo automático. A la 3ª, la fila queda ⚠ reincidente.
Quien llama decide si es la misma falla (--fila N); el script no adivina por parecido.
Sin datos personales: se describe la falla, no el caso.
"""
import argparse
import datetime as dt
import re
import unicodedata
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
HOY = dt.date.today().isoformat()
CAB = "| # | Fecha | Qué falló | Dónde | Propuesta | Veces | Estado |\n|---|---|---|---|---|---|---|\n"


def limpiar(t):
    return " ".join((t or "").replace("|", "/").split())


def archivo(dueno):
    t = unicodedata.normalize("NFKD", dueno).encode("ascii", "ignore").decode().lower()
    nombre = re.sub(r"[^a-z0-9]+", "-", t).strip("-") or "sin-nombre"
    if nombre in ("leeme", "registrar"):
        sys.exit(f"«{dueno}» no puede ser dueño: ese nombre es de un archivo del sistema.")
    return AQUI / f"{nombre}.md"


def leer(dueno):
    p = archivo(dueno)
    if not p.exists():
        return p, f"# Correcciones · {dueno}\n\nUna fila por falla. Las abiertas se leen antes de cambiar esta skill o área.\n\n" + CAB, []
    texto = p.read_text(encoding="utf-8")
    filas = [l for l in texto.splitlines() if re.match(r"^\| \d+ \|", l)]
    return p, texto, filas


def celdas(fila):
    return [c.strip() for c in fila.strip().strip("|").split("|")]


def main():
    # Windows: captured output defaults to a legacy codepage that cannot print "⚠".
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8", errors="replace")
    a = argparse.ArgumentParser()
    a.add_argument("--listar"); a.add_argument("--listar-todo", action="store_true")
    a.add_argument("--dueño", dest="dueno"); a.add_argument("--fallo"); a.add_argument("--donde", default="")
    a.add_argument("--propuesta", default=""); a.add_argument("--origen", default=""); a.add_argument("--quien", default="")
    a.add_argument("--fila", type=int); a.add_argument("--cerrar", type=int)
    a.add_argument("--estado", choices=("aplicado", "descartado")); a.add_argument("--motivo", default="")
    x = a.parse_args()

    if x.listar_todo:
        for p in sorted(AQUI.glob("*.md")):
            if p.name == "LEEME.md":
                continue
            filas = [celdas(l) for l in p.read_text(encoding="utf-8").splitlines() if re.match(r"^\| \d+ \|", l)]
            abiertas = [f for f in filas if f[6].startswith("abierta")]
            reinc = [f for f in abiertas if int(f[5]) >= 3]
            if abiertas:
                print(f"{p.stem}: {len(abiertas)} abiertas · {len(reinc)} ⚠ reincidentes")
        return
    if x.listar:
        _, _, filas = leer(x.listar)
        for f in filas:
            c = celdas(f)
            if c[6].startswith("abierta"):
                print(f"{c[0]}. {c[2]} · {c[3]} · {c[5]} vez/veces")
        return
    if not x.dueno:
        sys.exit("Falta --dueño.")
    p, texto, filas = leer(x.dueno)
    if x.cerrar:
        objetivo = next((f for f in filas if celdas(f)[0] == str(x.cerrar)), None)
        if not objetivo or not x.estado:
            sys.exit("No encontré esa fila abierta o falta --estado.")
        c = celdas(objetivo)
        if not c[6].startswith("abierta"):
            sys.exit(f"La fila #{x.cerrar} ya está cerrada ({c[6]}). No se pisa.")
        c[6] = f"{x.estado} {HOY}" + (f" ({limpiar(x.motivo)})" if x.motivo else "")
        p.write_text(texto.replace(objetivo, "| " + " | ".join(c) + " |"), encoding="utf-8")
        print(f"cerrada {x.dueno} #{x.cerrar}: {x.estado}")
        return
    if x.fila:
        objetivo = next((f for f in filas if celdas(f)[0] == str(x.fila)), None)
        if not objetivo:
            sys.exit("No encontré esa fila.")
        c = celdas(objetivo)
        veces = int(c[5]) + 1
        c[5] = str(veces)
        c[2] = ("⚠ reincidente · " if veces >= 3 and not c[2].startswith("⚠") else "") + c[2]
        c[1] = f"{c[1]}, {HOY}"
        p.write_text(texto.replace(objetivo, "| " + " | ".join(c) + " |"), encoding="utf-8")
        aviso = " · ⚠ reincidente" if veces >= 3 else (" · conviene un chequeo automático: proponelo" if veces == 2 else "")
        print(f"{x.dueno} #{x.fila}: {veces} veces{aviso}")
        return
    if not x.fallo:
        sys.exit("Falta --fallo.")
    n = max([int(celdas(f)[0]) for f in filas] or [0]) + 1
    origen = limpiar(f"{x.origen} · {x.quien}".strip(" ·"))
    fila = f"| {n} | {HOY} | {limpiar(x.fallo)} ({origen}) | {limpiar(x.donde)} | {limpiar(x.propuesta)} | 1 | abierta |\n"
    if not texto.endswith("\n"):
        texto += "\n"
    p.write_text(texto + fila, encoding="utf-8")
    print(f"registrada {x.dueno} #{n}")


if __name__ == "__main__":
    main()
