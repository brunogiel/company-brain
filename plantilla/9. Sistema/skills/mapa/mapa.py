#!/usr/bin/env python3
"""Genera el mapa de la base: 9. Sistema/mapa.md (fuente de verdad) y 9. Sistema/mapa.html (para mirar).

Uso:  python3 mapa.py [ruta de la base]
Sin argumento, sube desde este archivo hasta encontrar la carpeta que tiene CLAUDE.md y "9. Sistema".
Solo lee nombres, fechas y el encabezado de cada SKILL.md. No abre archivos de trabajo.
"""
import datetime as dt
import html
import json
import os
import re
import sys
from pathlib import Path

SISTEMA = "9. Sistema"
ARCHIVOS_DE_TRABAJO = {".xlsx", ".xls", ".csv", ".pdf", ".docx", ".doc", ".png", ".jpg", ".jpeg",
                      ".gsheet", ".gdoc", ".gslides", ".zip", ".pptx"}


def encontrar_base(arg):
    if arg:
        return Path(arg).expanduser().resolve()
    p = Path(__file__).resolve()
    for padre in p.parents:
        if (padre / "CLAUDE.md").exists() and (padre / SISTEMA).is_dir():
            return padre
    sys.exit("No encontré la base: pasá la ruta como argumento.")


def fecha(path):
    return dt.datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")


def frontmatter(skill_md):
    texto = skill_md.read_text(encoding="utf-8", errors="replace")
    datos = {"name": skill_md.parent.name, "description": "", "estado": "", "prueba": ""}
    m = re.match(r"^---\n(.*?)\n---", texto, re.S)
    if not m:
        return datos
    bloque = m.group(1)
    for clave in ("name", "estado", "prueba"):
        mm = re.search(rf"^{clave}:\s*(.+)$", bloque, re.M)
        if mm:
            datos[clave] = mm.group(1).strip()
    mm = re.search(r"^description:\s*>?\s*\n((?:[ \t]+.+\n?)+)", bloque + "\n", re.M)
    if mm:
        datos["description"] = " ".join(l.strip() for l in mm.group(1).splitlines())
    else:
        mm = re.search(r"^description:\s*(.+)$", bloque, re.M)
        if mm:
            datos["description"] = mm.group(1).strip()
    # La primera oración alcanza para el mapa.
    datos["description"] = re.split(r"(?<=\.)\s", datos["description"], maxsplit=1)[0]
    return datos


def skills_en(carpeta):
    if not carpeta.is_dir():
        return []
    out = []
    for skill_md in sorted(carpeta.glob("*/SKILL.md")):
        d = frontmatter(skill_md)
        d["ruta"] = str(skill_md.parent)
        d["cambio"] = max(fecha(f) for f in skill_md.parent.rglob("*") if f.is_file())
        out.append(d)
    return out


def leer_corridas(base):
    """Última corrida por skill y corridas con problemas de los últimos 7 días, desde 9. Sistema/corridas/."""
    ultima, problemas = {}, []
    hace7 = (dt.datetime.now() - dt.timedelta(days=7)).isoformat()
    for f in sorted((base / SISTEMA / "corridas").glob("*.jsonl")):
        for linea in f.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                c = json.loads(linea)
            except ValueError:
                continue
            s = c.get("skill", "")
            if s and c.get("cuando", "") > ultima.get(s, {}).get("cuando", ""):
                ultima[s] = c
            if c.get("resultado") != "ok" and c.get("cuando", "")[:19] >= hace7[:19]:
                problemas.append(c)
    return ultima, problemas


def rutinas_en(carpeta):
    """Una rutina, un archivo: lee nombre, estado, dueño y última corrida de cada ficha."""
    if not carpeta.is_dir():
        return []
    out = []
    for f in sorted(carpeta.glob("*.md")):
        if f.name == "LEEME.md":
            continue
        texto = f.read_text(encoding="utf-8", errors="replace")
        titulo = re.search(r"^#\s+(.+)$", texto, re.M)

        def campo(nombre):
            m = re.search(rf"\*\*{nombre}:\*\*\s*(.+)$", texto, re.M)
            return m.group(1).replace("`", "").strip() if m else "-"
        skill = re.search(r"skills/([^/`]+)/", campo("Skill que corre") + "/")
        out.append({"nombre": titulo.group(1).strip() if titulo else f.stem, "estado": campo("Estado"),
                    "skill": skill.group(1) if skill else "",
                    "dueno": campo("Dueño · compu"), "ultima": campo("Última corrida"),
                    "ruta": str(f)})
    return out


def recorrer(base):
    areas = []
    carpeta_areas = next((c for c in base.iterdir() if c.is_dir() and c.name.startswith("1.")), None)
    if carpeta_areas:
        for area in sorted(carpeta_areas.iterdir()):
            if not area.is_dir() or area.name.startswith(("_", ".")):
                continue
            status = area / "STATUS.md"
            rutinas = rutinas_en(area / "rutinas")
            areas.append({
                "nombre": area.name,
                "status": fecha(status) if status.exists() else "sin STATUS",
                "skills": skills_en(area / "skills"),
                "rutinas": rutinas,
                "conocimiento": sorted(c.stem for c in (area / "conocimiento").glob("*.md")
                                       if c.name != "LEEME.md") if (area / "conocimiento").is_dir() else [],
            })
    recursos = next((c for c in base.iterdir() if c.is_dir() and c.name.startswith("2.")), None)
    comunes = skills_en(recursos / "skills") if recursos else []
    sistema = skills_en(base / SISTEMA / "skills")
    rutinas_base = rutinas_en(base / SISTEMA / "rutinas")
    colados = [str(f.relative_to(base)) for f in base.rglob("*")
               if f.is_file() and f.suffix.lower() in ARCHIVOS_DE_TRABAJO
               and not str(f.relative_to(base)).startswith(("3.", ".git"))]
    inbox = next((c for c in base.iterdir() if c.is_dir() and c.name.startswith("0.")), None)
    pendientes_inbox = len([f for f in inbox.glob("*.md") if f.name != "INBOX.md"]) if inbox else 0
    ultima, problemas = leer_corridas(base)
    for s in comunes + sistema + [s for a in areas for s in a["skills"]]:
        c = ultima.get(s["name"])
        s["corrida"] = f"{c['cuando'][:10]} · {c['quien']} · {c['resultado']}" if c else "sin corridas"
    for r in rutinas_base + [r for a in areas for r in a["rutinas"]]:
        c = ultima.get(r["skill"])
        if c and c.get("disparo") == "rutina":
            r["ultima"] = f"{c['cuando'][:10]} · {c['resultado']}"
    return areas, comunes, sistema, colados, pendientes_inbox, rutinas_base, problemas


def fila_skill(s, base):
    ruta = os.path.relpath(s["ruta"], base)
    estado = s["estado"] + (f" {s['prueba']}" if s["estado"] == "prueba" and s["prueba"] else "")
    return f"| `{s['name']}` | {s['description']} | {estado or '-'} | {s['cambio']} | {s.get('corrida', '-')} | `{ruta}/` |"


def filas_rutinas(lista):
    cab = ["| Rutina | Estado | Dueño · compu | Última corrida |", "|---|---|---|---|"]
    return cab + [f"| {r['nombre']} | {r['estado']} | {r['dueno']} | {r['ultima']} |" for r in lista]


def escribir_md(base, areas, comunes, sistema, colados, pendientes_inbox, rutinas_base, problemas, hoy):
    l = [f"# Mapa de la base", "",
         f"> Lo genera la skill `mapa` (`9. Sistema/skills/mapa/mapa.py`). No se edita a mano. Al {hoy}.", ""]
    cab = ["| Skill | Qué hace | Estado | Último cambio | Última corrida | Dónde |", "|---|---|---|---|---|---|"]
    for a in areas:
        l += [f"## {a['nombre']}", "", f"- STATUS: {a['status']}",
              f"- Conocimiento: {', '.join(a['conocimiento']) or 'vacío'}", ""]
        if a["rutinas"]:
            l += ["Rutinas:", ""] + filas_rutinas(a["rutinas"]) + [""]
        l += (cab + [fila_skill(s, base) for s in a["skills"]] + [""]) if a["skills"] else ["Sin skills todavía.", ""]
    l += ["## Skills comunes (2. Recursos)", ""]
    l += (cab + [fila_skill(s, base) for s in comunes] + [""]) if comunes else ["Ninguna.", ""]
    l += ["## Skills de la base (9. Sistema)", ""] + cab + [fila_skill(s, base) for s in sistema] + [""]
    l += ["## Rutinas de la base", ""] + (filas_rutinas(rutinas_base) if rutinas_base else ["Ninguna."]) + [""]
    l += ["## Alertas", ""]
    l += [f"- Archivos de trabajo adentro de la base: {len(colados)}"] + [f"  - `{c}`" for c in colados[:20]]
    l += [f"- Ítems en el Inbox: {pendientes_inbox}"]
    abiertas, reinc = 0, 0
    for f in (base / SISTEMA / "correcciones").glob("*.md"):
        for linea in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if re.match(r"^\| \d+ \|", linea) and linea.rstrip().endswith("| abierta |"):
                abiertas += 1
                reinc += "⚠ reincidente" in linea
    l += [f"- Correcciones abiertas: {abiertas} (⚠ reincidentes: {reinc})"]
    l += [f"- Corridas con problemas en los últimos 7 días: {len(problemas)}"]
    l += [f"  - {c['cuando'][:16]} · {c.get('skill')} · {c.get('quien')} · {'; '.join(c.get('problemas', []))}" for c in problemas[:20]]
    l += [""]
    (base / SISTEMA / "mapa.md").write_text("\n".join(l), encoding="utf-8")


def escribir_html(base, areas, comunes, sistema, colados, pendientes_inbox, rutinas_base, problemas, hoy):
    e = html.escape

    def tarjetas(lista):
        if not lista:
            return '<p class="vacio">Ninguna todavía.</p>'
        out = []
        for s in lista:
            badge = f'<span class="b {e(s["estado"] or "x")}">{e(s["estado"] or "sin estado")} {e(s["prueba"]) if s["estado"] == "prueba" else ""}</span>'
            out.append(f'<div class="t"><b>{e(s["name"])}</b>{badge}<p>{e(s["description"])}</p>'
                       f'<small>cambió el {e(s["cambio"])} · última corrida: {e(s.get("corrida", "-"))}</small></div>')
        return '<div class="g">' + "".join(out) + "</div>"

    bloques = []
    for a in areas:
        bloques.append(f'<section><h2>{e(a["nombre"])}</h2><p class="m">Estado al {e(a["status"])} · '
                       f'rutinas: {e(", ".join(r["nombre"] + " " + r["estado"] for r in a["rutinas"]) or "ninguna")} · '
                       f'conocimiento: {e(", ".join(a["conocimiento"]) or "vacío")}</p>{tarjetas(a["skills"])}</section>')
    bloques.append(f'<section><h2>Comunes a todas las áreas</h2>{tarjetas(comunes)}</section>')
    bloques.append(f'<section><h2>Las que mantienen la base</h2>{tarjetas(sistema)}</section>')
    filas = "".join(f'<tr><td>{e(r["nombre"])}</td><td>{e(r["estado"])}</td><td>{e(r["dueno"])}</td><td>{e(r["ultima"])}</td></tr>'
                    for r in rutinas_base + [r for a in areas for r in a["rutinas"]])
    bloques.append('<section><h2>Lo que corre solo</h2><table class="r"><tr><th>Rutina</th><th>Estado</th>'
                   '<th>Dueño · compu</th><th>Última corrida</th></tr>' + (filas or '<tr><td colspan="4">Ninguna.</td></tr>')
                   + '</table></section>')
    alerta_corridas = (f'<p class="al">⚠ {len(problemas)} corrida(s) con problemas en los últimos 7 días.</p>'
                       if problemas else '')
    alerta = alerta_corridas + (f'<p class="al">⚠ {len(colados)} archivo(s) de trabajo adentro de la base. Van afuera, con link.</p>'
              if colados else '<p class="ok">✓ Ningún archivo de trabajo adentro de la base.</p>')
    total = sum(len(a["skills"]) for a in areas) + len(comunes) + len(sistema)
    pagina = f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Mapa de la base</title>
<style>
body{{margin:0;background:#f5f6f3;color:#1c2427;font:16px/1.5 "Helvetica Neue",Arial,sans-serif}}
.w{{max-width:1000px;margin:0 auto;padding:28px 18px 48px}}h1{{font-size:30px;margin:0 0 6px}}
h2{{font-size:20px;margin:0 0 6px}}section{{margin-top:30px}}.m{{color:#56626a;font-size:14px;margin:0 0 10px}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}}
.t{{background:#fff;border:1px solid #d5dad6;border-radius:12px;padding:12px 14px}}.t p{{margin:6px 0;font-size:14px}}
.t small{{color:#56626a}}.b{{font-size:12px;border-radius:6px;padding:1px 7px;margin-left:8px;background:#eceeeb}}
.b.aprobado{{background:#e1efed;color:#0b4f4c}}.b.prueba{{background:#fbf1dc;color:#6b4600}}
.al{{background:#fbe3e1;padding:10px 14px;border-radius:10px}}.ok{{color:#0f6e6a}}.vacio{{color:#56626a}}
.r{{border-collapse:collapse;width:100%;background:#fff;font-size:14px}}.r td,.r th{{border:1px solid #d5dad6;padding:6px 8px;text-align:left}}
.k{{display:flex;gap:22px;flex-wrap:wrap;margin-top:12px}}.k div{{font-size:14px;color:#56626a}}.k b{{display:block;font-size:28px;color:#0f6e6a}}
</style></head><body><div class="w">
<h1>Mapa de la base</h1><p class="m">Generado el {e(hoy)}. Cada tarjeta es una skill: qué hace y cuándo cambió.</p>
<div class="k"><div><b>{len(areas)}</b>áreas</div><div><b>{total}</b>skills</div><div><b>{pendientes_inbox}</b>en el Inbox</div></div>
{alerta}{"".join(bloques)}</div></body></html>"""
    (base / SISTEMA / "mapa.html").write_text(pagina, encoding="utf-8")


def main():
    base = encontrar_base(sys.argv[1] if len(sys.argv) > 1 else None)
    hoy = dt.date.today().isoformat()
    datos = recorrer(base)
    escribir_md(base, *datos, hoy)
    escribir_html(base, *datos, hoy)
    areas, comunes, sistema, colados, inbox, _, _ = datos
    print(f"mapa: {len(areas)} áreas · {sum(len(a['skills']) for a in areas) + len(comunes) + len(sistema)} skills · "
          f"{len(colados)} archivos de trabajo adentro · {inbox} en el Inbox")
    print(f"escrito: {base / SISTEMA / 'mapa.md'} y mapa.html")


if __name__ == "__main__":
    main()
