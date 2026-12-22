#!/usr/bin/env python3
"""Agrega una corrida al registro de corridas de la base (una línea JSON por corrida).

Uso:
  python3 "9. Sistema/corridas/registrar.py" --skill cierre --quien Ana --resultado ok \
      [--area Administración] [--disparo manual|rutina] [--problema "texto" ...] \
      [--escribio "1. Áreas/Administración/STATUS.md" ...] [--nota "texto"] \
      [--version 1.3] [--leyo "Atención/conocimiento/plazos.md (validado 2026-02-01)" ...]

Escribe en 9. Sistema/corridas/AAAA-MM-<quien>.jsonl: un archivo por persona y por mes, así dos
personas no escriben el mismo archivo a la vez. Solo agrega; nunca reescribe una línea.
No guarda datos personales de nadie: solo el nombre de quien corrió (el de la tabla de personas).

--version: la versión de la skill que corrió (la del `version:` de su SKILL.md).
--leyo: un archivo que leyó, con su fecha `validado` si la nota la tiene. Se repite una vez por archivo.
Si un --leyo apunta a `solo-dueño/` o a un archivo listado como sensible en `9. Sistema/datos-sensibles.md`
(entre comillas invertidas), no se anota: queda "(archivo reservado)".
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


def norm(texto):
    return unicodedata.normalize("NFC", texto.replace("\\", "/")).casefold()


def rutas_sensibles(raiz):
    """Rutas o archivos que datos-sensibles.md lista entre comillas invertidas (sin los <...> sin completar)."""
    f = raiz / "9. Sistema" / "datos-sensibles.md"
    if not f.exists():
        return []
    out = []
    for t in re.findall(r"`([^`\n]+)`", f.read_text(encoding="utf-8", errors="replace")):
        t = t.strip()
        if t.startswith("<") or not ("/" in t or re.search(r"\.\w{2,5}$", t)):
            continue
        out.append(norm(t))
    return out


def filtrar_leyo(leyo, raiz):
    """Cambia por "(archivo reservado)" lo que sea de solo-dueño/ o esté listado como sensible."""
    sensibles = rutas_sensibles(raiz)
    out = []
    for item in leyo:
        n = norm(item)
        reservado = "solo-dueño/" in n or "solo-dueno/" in n or any(r in n for r in sensibles)
        out.append("(archivo reservado)" if reservado else item)
    return out


def main():
    # Windows: captured output defaults to a legacy codepage that cannot print "⚠".
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser()
    p.add_argument("--skill", required=True)
    p.add_argument("--quien", required=True, help="persona, o rutina:<nombre> si corrió sola")
    p.add_argument("--resultado", required=True, choices=RESULTADOS)
    p.add_argument("--area", default="")
    p.add_argument("--disparo", default="manual", choices=("manual", "rutina"))
    p.add_argument("--problema", action="append", default=[])
    p.add_argument("--escribio", action="append", default=[])
    p.add_argument("--nota", default="")
    p.add_argument("--version", default="", help="versión de la skill que corrió (opcional, recomendado)")
    p.add_argument("--leyo", action="append", default=[],
                   help="archivo que leyó, con su fecha validado si la tiene; se repite")
    a = p.parse_args()
    if a.resultado != "ok" and not a.problema:
        sys.exit("Si el resultado no es ok, anotá al menos un --problema.")
    ahora = dt.datetime.now().astimezone()
    linea = {"cuando": ahora.isoformat(timespec="seconds"), "skill": a.skill, "area": a.area,
             "quien": a.quien, "disparo": a.disparo, "resultado": a.resultado,
             "problemas": a.problema, "escribio": a.escribio, "nota": a.nota}
    raiz = base()
    if a.version:
        linea["version"] = a.version
    if a.leyo:
        linea["leyo"] = filtrar_leyo(a.leyo, raiz)
    if a.escribio:
        linea["escribio"] = filtrar_leyo(a.escribio, raiz)
    carpeta = raiz / "9. Sistema" / "corridas"
    destino = carpeta / f"{ahora:%Y-%m}-{slug(a.quien)}.jsonl"
    with destino.open("a", encoding="utf-8") as f:
        f.write(json.dumps(linea, ensure_ascii=False) + "\n")
    print(f"registrada: {a.skill} · {a.resultado} · {destino.name}")


if __name__ == "__main__":
    main()
