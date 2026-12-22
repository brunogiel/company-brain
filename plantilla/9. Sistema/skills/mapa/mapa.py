#!/usr/bin/env python3
"""Genera el mapa de la base: 9. Sistema/mapa.md (fuente de verdad) y 9. Sistema/mapa.html (para mirar).

Uso:  python3 mapa.py [ruta de la base] [--personas]
Sin ruta, sube desde este archivo hasta encontrar la carpeta que tiene CLAUDE.md y "9. Sistema".
Lee nombres, fechas, el encabezado de cada SKILL.md, los enlaces.md de cada área y el encabezado de las
notas de conocimiento. No abre archivos de trabajo.
Con --personas arma además 9. Sistema/solo-dueño/personas.md y personas.html (solo para el dueño).
Sin el flag, el mapa común no incluye personas.
"""
import argparse
import datetime as dt
import html
import json
import os
import re
import sys
from pathlib import Path

SISTEMA = "9. Sistema"
ARCHIVOS_DE_TRABAJO = {".xlsx", ".xls", ".csv", ".pdf", ".docx", ".doc", ".png", ".jpg", ".jpeg",
                      ".gsheet", ".gdoc", ".gslides", ".zip", ".pptx", ".heic", ".webp", ".tsv", ".ods", ".odt",
                      ".sql", ".xml", ".rar", ".7z", ".eml", ".mp3", ".m4a", ".mp4", ".mov"}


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
    texto = skill_md.read_text(encoding="utf-8-sig", errors="replace")
    datos = {"name": skill_md.parent.name, "description": "", "estado": "", "prueba": "", "version": ""}
    m = re.match(r"^---\n(.*?)\n---", texto, re.S)
    if not m:
        return datos
    bloque = m.group(1)
    for clave in ("name", "estado", "prueba", "version"):
        mm = re.search(rf"^{clave}:\s*(.+)$", bloque, re.M)
        if mm:
            datos[clave] = mm.group(1).strip().strip("\"'")
    mm = re.search(r"^description:\s*>?\s*\n((?:[ \t]+.+\n?)+)", bloque + "\n", re.M)
    if mm:
        datos["description"] = " ".join(l.strip() for l in mm.group(1).splitlines())
    else:
        mm = re.search(r"^description:\s*(.+)$", bloque, re.M)
        if mm:
            datos["description"] = mm.group(1).strip()
    datos["description"] = datos["description"].strip().strip("\"'")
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
        for linea in f.read_text(encoding="utf-8-sig", errors="replace").splitlines():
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
        texto = f.read_text(encoding="utf-8-sig", errors="replace")
        titulo = re.search(r"^#\s+(.+)$", texto, re.M)

        def campo(nombre):
            m = re.search(rf"\*\*{nombre}:\*\*\s*(.+)$", texto, re.M)
            return m.group(1).replace("`", "").strip() if m else "-"
        skill = re.search(r"skills/([^/`]+)/", campo("Skill que corre") + "/")
        out.append({"nombre": titulo.group(1).strip() if titulo else f.stem, "estado": campo("Estado"),
                    "skill": skill.group(1) if skill else "",
                    "dueno": campo("Dueño · compu") if "Dueño · compu:" in texto else campo("Dueño"), "suplente": campo("Suplente"),
                    "ultima": campo("Última corrida"),
                    "ruta": str(f)})
    return out


PLACEHOLDER = re.compile(r"<(?!https?://)[^<>\n]+>")


def tablas_md(texto):
    """Tablas markdown de un texto: [(subtítulo, [encabezados], [filas])]. El subtítulo es el último ## o ###."""
    out, titulo, i = [], "", 0
    lineas = texto.replace("\r\n", "\n").splitlines()
    while i < len(lineas):
        m = re.match(r"^#{2,3}\s+(.+?)\s*$", lineas[i])
        if m:
            titulo = m.group(1)
        if lineas[i].lstrip().startswith("|") and i + 1 < len(lineas) and re.match(r"^\s*\|[\s:|-]+\|?\s*$", lineas[i + 1]):
            cab = [c.strip() for c in lineas[i].strip().strip("|").split("|")]
            filas, i = [], i + 2
            while i < len(lineas) and lineas[i].lstrip().startswith("|"):
                filas.append([c.strip() for c in lineas[i].strip().strip("|").split("|")])
                i += 1
            out.append((titulo, cab, filas))
            continue
        i += 1
    return out


def seccion_md(texto, titulo):
    """El texto de la sección `## titulo` (hasta el próximo ##), o ''."""
    m = re.search(rf"^##\s+{re.escape(titulo)}\b[^\n]*$", texto, re.M | re.I)
    if not m:
        return ""
    resto = texto[m.end():]
    fin = re.search(r"^##\s", resto, re.M)
    return resto[:fin.start()] if fin else resto


def leer_enlaces(archivos):
    """Enlaces de uno o más enlaces*.md, agrupados por subtítulo. Marca filas sin link o sin completar."""
    grupos = {}
    for f in archivos:
        texto = f.read_text(encoding="utf-8-sig", errors="replace")
        for titulo, cab, filas in tablas_md(texto):
            low = [c.lower() for c in cab]
            ilink = next((k for k, c in enumerate(low) if "link" in c or "enlace" in c or "url" in c), None)
            iman = next((k for k, c in enumerate(low) if "mantiene" in c or "responsable" in c), None)
            for fila in filas:
                fila = fila + [""] * (len(cab) - len(fila))
                link = fila[ilink] if ilink is not None else ""
                sin_completar = any(PLACEHOLDER.search(c) for c in fila)
                vacio = link.strip("`* ") in ("", "-", "—", "?")
                estado = "sin link" if vacio else ("sin completar" if sin_completar else "")
                if vacio and sin_completar:
                    estado = "sin completar"
                grupos.setdefault(titulo or "General", []).append({
                    "nombre": fila[0].replace("*(ejemplo)*", "(ejemplo)").replace("`", "").strip("* "),
                    "link": link.strip("` "), "mantiene": (fila[iman].strip("` ") if iman is not None else ""),
                    "estado": estado})
    return [{"grupo": g, "filas": f} for g, f in grupos.items()]


def archivos_enlaces(carpeta):
    if not carpeta.is_dir():
        return []
    return sorted(f for f in carpeta.glob("enlaces*.md") if f.is_file())


def encabezado_nota(path):
    texto = path.read_text(encoding="utf-8-sig", errors="replace").replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---", texto, re.S)
    datos = {}
    if m:
        for linea in m.group(1).splitlines():
            mm = re.match(r"^([\wáéíóúñ ]+?):\s*(.*)$", linea)
            if mm:
                datos[mm.group(1).strip().lower()] = mm.group(2).split("←")[0].strip()
    return datos, bool(m)


def plazo_en_dias(texto):
    """«90», «90 días», «3 meses», «2 semanas», «1 año» → días. Sin número → 0."""
    m = re.search(r"(\d+)\s*([a-záéíóú]*)", (texto or "").lower())
    if not m:
        return 0
    n, unidad = int(m.group(1)), m.group(2)
    if unidad.startswith("sem"):
        return n * 7
    if unidad.startswith("mes"):
        return n * 30
    if unidad.startswith("a"):
        return n * 365
    return n


def leer_notas(archivos, area, hoy):
    """Notas de conocimiento: fecha validado, plazo de revisión y si tienen fuente."""
    out = []
    for f in archivos:
        d, _ = encabezado_nota(f)
        validado = re.search(r"\d{4}-\d{2}-\d{2}", d.get("validado", ""))
        nota = {"nombre": f.stem, "area": area, "validado": validado.group(0) if validado else "",
                "plazo": plazo_en_dias(d.get("revisar cada", "")), "fuente": bool(d.get("fuente", "").strip()),
                "vencida": False, "dias": 0,
                "fecha_rara": bool(d.get("validado", "").strip()) and not validado}
        if nota["validado"]:
            try:
                fecha = dt.date.fromisoformat(nota["validado"])
            except ValueError:
                nota["fecha_rara"], fecha = True, None
            if fecha and nota["plazo"]:
                vence = fecha + dt.timedelta(days=nota["plazo"])
                nota["dias"] = (hoy - vence).days
                nota["vencida"] = nota["dias"] > 0
        out.append(nota)
    return out


def notas_en(carpeta, excluir=("LEEME.md",)):
    if not carpeta.is_dir():
        return []
    return sorted(f for f in carpeta.rglob("*.md") if f.name not in excluir)


def contar_inbox(inbox):
    """Un archivo por ítem, más las líneas de la lista de INBOX.md (sin la de ejemplo)."""
    n = len([f for f in inbox.glob("*.md") if f.name != "INBOX.md"])
    lista = inbox / "INBOX.md"
    if lista.exists():
        lineas = seccion_md(lista.read_text(encoding="utf-8-sig", errors="replace"), "Lista").splitlines()
        n += sum(l.startswith("- ") and "*(ejemplo)*" not in l for l in lineas)
    return n


# CBU/CVU: 22 digits, however they are grouped (see tiene_cbu). CUIT/CUIL: 11 digits with a known prefix.
# No checksum on purpose: a mistyped number copied into a note is just as unwanted.
CORRIDA_DE_CIFRAS = re.compile(r"(?<![A-Za-z0-9])\d+(?:[-. \u00a0]\d+)*(?![A-Za-z0-9])")
CUIT = re.compile(r"(?<![A-Za-z0-9])(?:20|23|24|27|30|33|34)[-. ]?\d{8}[-. ]?\d(?![A-Za-z0-9])")

# "clave de Odoo:", "**Clave:**", "la clave de Odoo es": up to four words between the label and the value.
_ETIQUETA = r"(?:api[_ -]?key|token|secret|password|passwd|contrase[ñn]a|clave)"
_PALABRAS = r"(?:[ \t]+[^\s:=|.,;()]+){0,4}?"
_IGUAL = r"[\"'`*_]*\s*[:=][\s\"'`*_]*"
_NO_ES_VALOR = r"(?!https?://|\[|[${]|[*•.xX_-]{8})"
_MEZCLA = r"(?:(?=[^\s\"'`<>]*\d)(?=[^\s\"'`<>]*[a-z])[^\s\"'`<>]{8,}|\d{8,}(?![\d.,/-]))"
CLAVES = (
    # Well-known prefixes and 40 hex chars (Odoo API keys).
    re.compile(r"(?<![A-Za-z0-9])(?:sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}"
               r"|AIza[0-9A-Za-z_-]{35}|[0-9a-f]{40})(?![A-Za-z0-9])"),
    # Label right before the value, which has a digit in it.
    re.compile(rf"(?i){_ETIQUETA}{_IGUAL}(?=[^\s\"'`<>]*\d)[^\s\"'`<>]{{8,}}"),
    # Words in between, or "es" instead of a colon: the value mixes letters and digits, or is one long number.
    re.compile(rf"(?i)(?<![a-zñ]){_ETIQUETA}{_PALABRAS}(?:{_IGUAL}|[ \t]+(?:es|is)[ \t]+[\"'`*_]*){_NO_ES_VALOR}{_MEZCLA}"),
    # No digits: a single word closing the line or the cell. "clave" only as a noun, not "palabra clave: ...".
    re.compile(rf"(?i)(?:(?<![a-zñ])(?:password|passwd|contrase[ñn]a)|(?:^[\s>*_#\d.)-]*|[,;·/|(]\s*|\b(?:la|su|mi|tu|una|y|nueva)\s+)"
               rf"[*_]*clave){_PALABRAS}{_IGUAL}{_NO_ES_VALOR}"
               r"(?!pedir|pregunt|consult|compartid|pendient|guardad|obligatori|requer|requir|ningun)"
               r"[^\s\"'`<>|]{8,}(?:[\"'`*_]*\s*(?:$|[·|/)])|[\"']\s*[,}])"),
)


def tiene_cbu(linea):
    """22 digits together or in up to six groups (4-4-4-4-4-2, 8-14, 12-10...). Six leaves out dates and amounts."""
    for corrida in CORRIDA_DE_CIFRAS.finditer(linea):
        largos = [len(g) for g in re.split(r"\D", corrida.group(0))]
        if any(sum(largos[i:j]) == 22 for i in range(len(largos)) for j in range(i + 1, min(i + 6, len(largos)) + 1)):
            return True
    return False


def tipos_en(linea):
    """Which kinds of identifier a line holds. Never the value."""
    tipos = []
    if tiene_cbu(linea):
        tipos.append("CBU")
    if CUIT.search(linea):
        tipos.append("CUIT")
    if any(patron.search(linea) for patron in CLAVES):
        tipos.append("clave")
    return tipos


def buscar_identificadores(base):
    """Where a CBU, CUIT or key ended up in the base. Never returns the value itself."""
    hallazgos = []
    for f in sorted(base.rglob("*")):
        rel = f.relative_to(base)
        texto = f.suffix.lower() in (".md", ".txt", ".json", ".jsonl", ".csv", ".tsv", ".yml", ".yaml", ".env")
        if (not f.is_file() or not (texto or f.name.startswith(".env"))
                or ".git" in rel.parts or f.name == "mapa.md"):
            continue
        for n, linea in enumerate(f.read_text(encoding="utf-8-sig", errors="replace").splitlines(), 1):
            hallazgos += [f"{rel.as_posix()} · línea {n} · {tipo}" for tipo in tipos_en(linea)]
    return hallazgos


def recorrer(base):
    areas = []
    hoy = dt.date.today()
    carpeta_areas = next((c for c in base.iterdir() if c.is_dir() and c.name.startswith("1.")), None)
    if carpeta_areas:
        for area in sorted(carpeta_areas.iterdir()):
            if not area.is_dir() or area.name.startswith(("_", ".")):
                continue
            status = area / "STATUS.md"
            rutinas = rutinas_en(area / "rutinas")
            conocimiento = notas_en(area / "conocimiento")
            areas.append({
                "nombre": area.name,
                "ruta": str(area),
                "enlaces": leer_enlaces(archivos_enlaces(area)),
                "notas": leer_notas(conocimiento, area.name, hoy),
                "status": fecha(status) if status.exists() else "sin STATUS",
                "skills": skills_en(area / "skills"),
                "rutinas": rutinas,
                "conocimiento": sorted(c.stem for c in (area / "conocimiento").glob("*.md")
                                       if c.name != "LEEME.md") if (area / "conocimiento").is_dir() else [],
            })
    recursos = next((c for c in base.iterdir() if c.is_dir() and c.name.startswith("2.")), None)
    comunes = skills_en(recursos / "skills") if recursos else []
    enlaces_recursos = leer_enlaces([recursos / "enlaces.md"] if recursos and (recursos / "enlaces.md").exists() else [])
    notas_recursos = []
    if recursos:
        sueltas = [f for f in recursos.glob("*.md") if f.name not in ("enlaces.md", "LEEME.md") and encabezado_nota(f)[1]]
        notas_recursos = leer_notas(sorted(sueltas) + notas_en(recursos / "conocimiento"), "2. Recursos", hoy)
    extra = {"enlaces_recursos": enlaces_recursos, "notas_recursos": notas_recursos,
             "identificadores": buscar_identificadores(base)}
    sistema = skills_en(base / SISTEMA / "skills")
    rutinas_base = rutinas_en(base / SISTEMA / "rutinas")
    colados = [f.relative_to(base).as_posix() for f in base.rglob("*")
               if f.is_file() and f.suffix.lower() in ARCHIVOS_DE_TRABAJO
               and not str(f.relative_to(base)).startswith(("3.", ".git"))]
    inbox = next((c for c in base.iterdir() if c.is_dir() and c.name.startswith("0.")), None)
    pendientes_inbox = contar_inbox(inbox) if inbox else 0
    ultima, problemas = leer_corridas(base)
    for s in comunes + sistema + [s for a in areas for s in a["skills"]]:
        c = ultima.get(s["name"])
        s["corrida"] = f"{c['cuando'][:10]} · {c['quien']} · {c['resultado']}" if c else "sin corridas"
    for r in rutinas_base + [r for a in areas for r in a["rutinas"]]:
        c = ultima.get(r["skill"])
        if c and c.get("disparo") == "rutina":
            r["ultima"] = f"{c['cuando'][:10]} · {c['resultado']}"
        elif "registro de corridas" in r["ultima"]:
            r["ultima"] = "sin corridas"
    return areas, comunes, sistema, colados, pendientes_inbox, rutinas_base, problemas, extra


def fila_skill(s, base):
    ruta = Path(os.path.relpath(s["ruta"], base)).as_posix()
    estado = s["estado"] + (f" {s['prueba']}" if s["estado"] == "prueba" and s["prueba"] else "")
    return (f"| `{s['name']}` | {s['description']} | {s['version'] or '—'} | {estado or '-'} | {s['cambio']} | "
            f"{s.get('corrida', '-')} | `{ruta}/` |")


def filas_rutinas(lista):
    cab = ["| Rutina | Estado | Dueño · compu | Última corrida |", "|---|---|---|---|"]
    return cab + [f"| {r['nombre']} | {r['estado']} | {r['dueno']} | {r['ultima']} |" for r in lista]


def todas_las_notas(areas, extra):
    return [n for a in areas for n in a["notas"]] + extra["notas_recursos"]


def lineas_enlaces(grupos):
    l = []
    for g in grupos:
        l += [f"- **{g['grupo']}**"]
        for f in g["filas"]:
            marca = f" ⚠ {f['estado']}" if f["estado"] else ""
            quien = f" · lo mantiene: {f['mantiene']}" if f["mantiene"] and not PLACEHOLDER.search(f["mantiene"]) else ""
            link = f" · {f['link']}" if f["link"] and not PLACEHOLDER.search(f["link"]) else ""
            l += [f"  - {f['nombre']}{link}{quien}{marca}"]
    return l


def escribir_md(base, areas, comunes, sistema, colados, pendientes_inbox, rutinas_base, problemas, extra, hoy):
    l = [f"# Mapa de la base", "",
         f"> Lo genera la skill `mapa` (`9. Sistema/skills/mapa/mapa.py`). No se edita a mano. Al {hoy}.", ""]
    cab = ["| Skill | Qué hace | Versión | Estado | Último cambio | Última corrida | Dónde |", "|---|---|---|---|---|---|---|"]
    for a in areas:
        l += [f"## {a['nombre']}", "", f"- STATUS: {a['status']}",
              f"- Conocimiento: {', '.join(a['conocimiento']) or 'vacío'}", ""]
        if a["rutinas"]:
            l += ["Rutinas:", ""] + filas_rutinas(a["rutinas"]) + [""]
        l += (cab + [fila_skill(s, base) for s in a["skills"]] + [""]) if a["skills"] else ["Sin skills todavía.", ""]
    l += ["## Mapa de enlaces", "",
          "> Salen de los `enlaces.md` de cada área y de `2. Recursos/enlaces.md`. ⚠ = sin link o sin completar.", ""]
    hay = False
    for a in areas:
        if a["enlaces"]:
            hay = True
            l += [f"### {a['nombre']}"] + lineas_enlaces(a["enlaces"]) + [""]
    if extra["enlaces_recursos"]:
        hay = True
        l += ["### 2. Recursos (lo común)"] + lineas_enlaces(extra["enlaces_recursos"]) + [""]
    if not hay:
        l += ["Ningún `enlaces.md` todavía.", ""]
    l += ["## Skills comunes (2. Recursos)", ""]
    l += (cab + [fila_skill(s, base) for s in comunes] + [""]) if comunes else ["Ninguna.", ""]
    l += ["## Skills de la base (9. Sistema)", ""] + cab + [fila_skill(s, base) for s in sistema] + [""]
    l += ["## Rutinas de la base", ""] + (filas_rutinas(rutinas_base) if rutinas_base else ["Ninguna."]) + [""]
    l += ["## Alertas", ""]
    l += [f"- Archivos de trabajo adentro de la base: {len(colados)}"] + [f"  - `{c}`" for c in colados[:20]]
    ids = extra["identificadores"]
    l += [f"- CBU, CUIT o claves escritos en la base: {len(ids)}"] + [f"  - ⚠ `{h}`" for h in ids[:20]]
    l += [f"- Ítems en el Inbox: {pendientes_inbox}"]
    abiertas, reinc = 0, 0
    for f in (base / SISTEMA / "correcciones").glob("*.md"):
        for linea in f.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            if re.match(r"^\| \d+ \|", linea) and linea.rstrip().endswith("| abierta |"):
                abiertas += 1
                reinc += "⚠ reincidente" in linea
    l += [f"- Correcciones abiertas: {abiertas} (⚠ reincidentes: {reinc})"]
    notas = todas_las_notas(areas, extra)
    vencidas = sorted((n for n in notas if n["vencida"]), key=lambda n: -n["dias"])
    sin_fuente = [n for n in notas if not n["fuente"]]
    l += [f"- Notas vencidas: {len(vencidas)} (de {len(notas)})"]
    l += [f"  - 🟡 {n['area']} · {n['nombre']} · validada {n['validado']}, revisar cada {n['plazo']} días, vencida hace {n['dias']} días"
          for n in vencidas[:20]]
    l += [f"- Notas sin `fuente:`: {len(sin_fuente)}"] + [f"  - {n['area']} · {n['nombre']}" for n in sin_fuente[:20]]
    l += [f"- Corridas con problemas en los últimos 7 días: {len(problemas)}"]
    l += [f"  - {c['cuando'][:16]} · {c.get('skill')} · {c.get('quien')} · {'; '.join(c.get('problemas', []))}" for c in problemas[:20]]
    l += [""]
    (base / SISTEMA / "mapa.md").write_text("\n".join(l), encoding="utf-8")


def escribir_html(base, areas, comunes, sistema, colados, pendientes_inbox, rutinas_base, problemas, extra, hoy):
    e = html.escape

    def tarjetas(lista):
        if not lista:
            return '<p class="vacio">Ninguna todavía.</p>'
        out = []
        for s in lista:
            badge = f'<span class="b {e(s["estado"] or "x")}">{e(s["estado"] or "sin estado")} {e(s["prueba"]) if s["estado"] == "prueba" else ""}</span>'
            ver = f' <span class="v">v{e(s["version"])}</span>' if s["version"] else ' <span class="v">sin versión</span>'
            out.append(f'<div class="t"><b>{e(s["name"])}</b>{ver}{badge}<p>{e(s["description"])}</p>'
                       f'<small>cambió el {e(s["cambio"])} · última corrida: {e(s.get("corrida", "-"))}</small></div>')
        return '<div class="g">' + "".join(out) + "</div>"

    def enlaces_html(grupos):
        if not grupos:
            return '<p class="vacio">Sin enlaces.md todavía.</p>'
        out = []
        for g in grupos:
            filas = []
            for f in g["filas"]:
                link = f["link"] if f["link"] and not PLACEHOLDER.search(f["link"]) else ""
                if link.startswith("http"):
                    txt = f'<a href="{e(link)}">{e(f["nombre"])}</a>'
                else:
                    txt = e(f["nombre"]) + (f' <small>{e(link)}</small>' if link else "")
                quien = f["mantiene"] if f["mantiene"] and not PLACEHOLDER.search(f["mantiene"]) else ""
                marca = f' <span class="am">{e(f["estado"])}</span>' if f["estado"] else ""
                cls = ' class="fa"' if f["estado"] else ""
                por = f" · <small>lo mantiene {e(quien)}</small>" if quien else ""
                filas.append(f"<li{cls}>{txt}{por}{marca}</li>")
            out.append(f'<div class="t"><b>{e(g["grupo"])}</b><ul class="en">{"".join(filas)}</ul></div>')
        return '<div class="g">' + "".join(out) + "</div>"

    notas = todas_las_notas(areas, extra)
    vencidas = sorted((n for n in notas if n["vencida"]), key=lambda n: -n["dias"])
    sin_fuente = [n for n in notas if not n["fuente"]]
    bloques = []
    for a in areas:
        bloques.append(f'<section><h2>{e(a["nombre"])}</h2><p class="m">Estado al {e(a["status"])} · '
                       f'rutinas: {e(", ".join(r["nombre"] + " " + r["estado"] for r in a["rutinas"]) or "ninguna")} · '
                       f'conocimiento: {e(", ".join(a["conocimiento"]) or "vacío")}</p>{tarjetas(a["skills"])}</section>')
    enlaces = "".join(f'<h3>{e(a["nombre"])}</h3>{enlaces_html(a["enlaces"])}' for a in areas)
    bloques.append(f'<section><h2>Mapa de enlaces</h2><p class="m">Salen de los enlaces.md de cada área. '
                   f'En ámbar, lo que no tiene link o quedó sin completar.</p>{enlaces}'
                   f'<h3>2. Recursos (lo común)</h3>{enlaces_html(extra["enlaces_recursos"])}</section>')
    bloques.append(f'<section><h2>Comunes a todas las áreas</h2>{tarjetas(comunes)}</section>')
    bloques.append(f'<section><h2>Las que mantienen la base</h2>{tarjetas(sistema)}</section>')
    filas = "".join(f'<tr><td>{e(r["nombre"])}</td><td>{e(r["estado"])}</td><td>{e(r["dueno"])}</td><td>{e(r["ultima"])}</td></tr>'
                    for r in rutinas_base + [r for a in areas for r in a["rutinas"]])
    bloques.append('<section><h2>Lo que corre solo</h2><table class="r"><tr><th>Rutina</th><th>Estado</th>'
                   '<th>Dueño · compu</th><th>Última corrida</th></tr>' + (filas or '<tr><td colspan="4">Ninguna.</td></tr>')
                   + '</table></section>')
    alerta_notas = ""
    if vencidas:
        items = "".join(f'<li>{e(n["area"])} · {e(n["nombre"])} · validada {e(n["validado"])}, revisar cada '
                        f'{n["plazo"]} días: vencida hace {n["dias"]} días</li>' for n in vencidas)
        alerta_notas += f'<div class="am2"><b>{len(vencidas)} nota(s) vencida(s)</b><ul>{items}</ul></div>'
    if sin_fuente:
        alerta_notas += f'<p class="am2">{len(sin_fuente)} nota(s) sin <code>fuente:</code>.</p>'
    alerta_corridas = (f'<p class="al">⚠ {len(problemas)} corrida(s) con problemas en los últimos 7 días.</p>'
                       if problemas else '')
    alerta = alerta_notas + alerta_corridas + (f'<p class="al">⚠ {len(colados)} archivo(s) de trabajo adentro de la base. Van afuera, con link.</p><ul class="col">'
              + "".join(f"<li>{e(c)}</li>" for c in colados[:20]) + "</ul>"
              if colados else '<p class="ok">✓ Ningún archivo de trabajo adentro de la base.</p>')
    ids = extra["identificadores"]
    if ids:
        alerta = (f'<p class="al">⚠ {len(ids)} línea(s) con CBU, CUIT o claves. Se borran de la base: el dato vive en la planilla '
                  f'o el sistema, y una clave que quedó escrita se cambia.</p><ul class="col">' + "".join(f"<li>{e(h)}</li>" for h in ids[:20]) + "</ul>") + alerta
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
.am{{font-size:12px;border-radius:6px;padding:1px 7px;background:#fbf1dc;color:#6b4600}}.am2{{background:#fbf1dc;color:#6b4600;padding:10px 14px;border-radius:10px;margin:8px 0}}
.am2 ul{{margin:6px 0 0;padding-left:18px}}.v{{font-size:12px;color:#56626a}}h3{{font-size:16px;margin:16px 0 6px}}
.en{{margin:6px 0 0;padding-left:18px;font-size:14px;overflow-wrap:anywhere}}.en small{{color:#56626a}}.fa{{background:#fbf1dc;border-radius:4px}}
.col{{font-size:14px;margin:6px 0 0;padding-left:22px;overflow-wrap:anywhere}}.al{{background:#fbe3e1;padding:10px 14px;border-radius:10px}}.ok{{color:#0f6e6a}}.vacio{{color:#56626a}}
.r{{border-collapse:collapse;width:100%;background:#fff;font-size:14px}}.r td,.r th{{border:1px solid #d5dad6;padding:6px 8px;text-align:left}}@media (max-width:640px){{.r{{display:block;overflow-x:auto}}}}
.k{{display:flex;gap:22px;flex-wrap:wrap;margin-top:12px}}.k div{{font-size:14px;color:#56626a}}.k b{{display:block;font-size:28px;color:#0f6e6a}}
</style></head><body><div class="w">
<h1>Mapa de la base</h1><p class="m">Generado el {e(hoy)}. Cada tarjeta es una skill: qué hace y cuándo cambió.</p>
<div class="k"><div><b>{len(areas)}</b>áreas</div><div><b>{total}</b>skills</div><div><b>{pendientes_inbox}</b>en el Inbox</div></div>
{alerta}{"".join(bloques)}</div></body></html>"""
    (base / SISTEMA / "mapa.html").write_text(pagina, encoding="utf-8")


def nombre_de(texto):
    """'`Ana` · `compu`' -> 'Ana'. Vacío si es un <...> sin completar."""
    n = texto.split("·")[0].replace("`", "").strip()
    return "" if not n or n == "-" or PLACEHOLDER.search(n) else n


def leer_personas(base, areas, rutinas_base):
    """Tabla de personas de working-preferences.md, tablas «Quién tiene acceso» de cada área y rutinas a cargo."""
    personas, accesos = [], []
    wp = base / SISTEMA / "working-preferences.md"
    if wp.exists():
        for _, cab, filas in tablas_md(seccion_md(wp.read_text(encoding="utf-8-sig", errors="replace"), "Personas y permisos")):
            if cab and cab[0].lower().startswith("persona"):
                personas = [{"cab": cab, "fila": f + [""] * (len(cab) - len(f))} for f in filas]
                cabecera = cab
    for a in areas:
        claude = Path(a["ruta"]) / "CLAUDE.md"
        if not claude.exists():
            continue
        for _, cab, filas in tablas_md(seccion_md(claude.read_text(encoding="utf-8-sig", errors="replace"), "Quién tiene acceso")):
            accesos.append({"area": a["nombre"], "cab": cab, "filas": [f + [""] * (len(cab) - len(f)) for f in filas]})
    cargo = {}
    for r in rutinas_base + [r for a in areas for r in a["rutinas"]]:
        for campo, rol in (("dueno", "dueño"), ("suplente", "suplente")):
            n = nombre_de(r[campo])
            if n:
                cargo.setdefault(n.casefold(), {"nombre": n, "rutinas": []})["rutinas"].append(f"{r['nombre']} ({rol})")
    cab_p = personas[0]["cab"] if personas else ["Persona", "Rol", "Áreas que trabaja", "Qué puede pedir que se cambie"]
    return cab_p, [p["fila"] for p in personas], accesos, cargo


def escribir_personas(base, areas, rutinas_base, hoy):
    cab_p, filas_p, accesos, cargo = leer_personas(base, areas, rutinas_base)
    carpeta = base / SISTEMA / "solo-dueño"
    carpeta.mkdir(exist_ok=True)

    def mdtabla(cab, filas):
        return ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)] + ["| " + " | ".join(f) + " |" for f in filas]

    def rutinas_de(nombre):
        return "; ".join(cargo.get(nombre.replace("`", "").strip().casefold(), {}).get("rutinas", [])) or "ninguna"
    l = ["# Personas y permisos", "",
         f"> Solo para el dueño. Lo genera la skill `mapa` con `--personas`. No se edita a mano. Al {hoy}.",
         "> Esta carpeta va con acceso limitado en el Drive: solo el dueño la abre. Sin datos personales: nombre y rol.", "",
         "## Personas", ""]
    l += mdtabla(cab_p, filas_p) if filas_p else ["Sin tabla de personas en `9. Sistema/working-preferences.md`."]
    l += ["", "## Quién tiene acceso, por área", ""]
    if not accesos:
        l += ["Ningún área tiene todavía la tabla «Quién tiene acceso».", ""]
    for t in accesos:
        l += [f"### {t['area']}", ""] + mdtabla(t["cab"], t["filas"]) + [""]
    nombres = [f[0] for f in filas_p] or []
    l += ["## Rutinas a cargo", "", "| Persona | Rutinas |", "|---|---|"]
    l += [f"| {n} | {rutinas_de(n)} |" for n in nombres]
    otros = [k for k in cargo if k not in {n.replace('`', '').strip().casefold() for n in nombres}]
    l += [f"| {cargo[k]['nombre']} (no está en la tabla de personas) | {'; '.join(cargo[k]['rutinas'])} |" for k in otros]
    l += [""]
    (carpeta / "personas.md").write_text("\n".join(l), encoding="utf-8")

    e = html.escape

    def htabla(cab, filas):
        return ('<table class="r"><tr>' + "".join(f"<th>{e(c)}</th>" for c in cab) + "</tr>"
                + "".join("<tr>" + "".join(f"<td>{e(c.replace(chr(96), ''))}</td>" for c in f) + "</tr>" for f in filas) + "</table>")
    cuerpo = "<h2>Personas</h2>" + (htabla(cab_p, filas_p) if filas_p else '<p class="vacio">Sin tabla de personas.</p>')
    cuerpo += "<h2>Quién tiene acceso, por área</h2>"
    cuerpo += "".join(f'<h3>{e(t["area"])}</h3>{htabla(t["cab"], t["filas"])}' for t in accesos) or \
        '<p class="vacio">Ningún área tiene la tabla «Quién tiene acceso».</p>'
    filas_r = [[n, rutinas_de(n)] for n in nombres] + [[f"{cargo[k]['nombre']} (no está en la tabla de personas)", "; ".join(cargo[k]["rutinas"])] for k in otros]
    cuerpo += "<h2>Rutinas a cargo</h2>" + htabla(["Persona", "Rutinas"], filas_r)
    pagina = f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Personas y permisos</title>
<style>
body{{margin:0;background:#f5f6f3;color:#1c2427;font:16px/1.5 "Helvetica Neue",Arial,sans-serif}}
.w{{max-width:1000px;margin:0 auto;padding:28px 18px 48px}}h1{{font-size:30px;margin:0 0 6px}}
h2{{font-size:20px;margin:28px 0 6px}}h3{{font-size:16px;margin:16px 0 6px}}.m{{color:#56626a;font-size:14px}}
.am2{{background:#fbf1dc;color:#6b4600;padding:10px 14px;border-radius:10px}}.vacio{{color:#56626a}}
.r{{border-collapse:collapse;width:100%;background:#fff;font-size:14px}}.r td,.r th{{border:1px solid #d5dad6;padding:6px 8px;text-align:left}}@media (max-width:640px){{.r{{display:block;overflow-x:auto}}}}
</style></head><body><div class="w"><h1>Personas y permisos</h1>
<p class="am2">Solo la ve el dueño. Va en una carpeta con acceso limitado. Generado el {e(hoy)}.</p>{cuerpo}</div></body></html>"""
    (carpeta / "personas.html").write_text(pagina, encoding="utf-8")
    return carpeta


def main():
    # Windows: captured output defaults to a legacy codepage that cannot print "⚠".
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Genera el mapa de la base.")
    ap.add_argument("ruta", nargs="?", help="ruta de la base (por defecto, la que contiene este archivo)")
    ap.add_argument("--personas", action="store_true",
                    help="arma también 9. Sistema/solo-dueño/personas.md y .html (solo para el dueño)")
    args = ap.parse_args()
    base = encontrar_base(args.ruta)
    hoy = dt.date.today().isoformat()
    datos = recorrer(base)
    try:
        escribir_md(base, *datos, hoy)
        escribir_html(base, *datos, hoy)
        escrito = f"escrito: {base / SISTEMA / 'mapa.md'} y mapa.html"
    except PermissionError:
        escrito = ("mapa sin actualizar: en esta compu `9. Sistema/` es de solo lectura. Es lo esperado si no sos el "
                   "dueño; lo actualiza el dueño con «mapa» o la rutina.")
    areas, comunes, sistema, colados, inbox, rutinas_base, _, extra = datos
    notas = todas_las_notas(areas, extra)
    print(f"mapa: {len(areas)} áreas · {sum(len(a['skills']) for a in areas) + len(comunes) + len(sistema)} skills · "
          f"{len(colados)} archivos de trabajo adentro · {len(extra['identificadores'])} líneas con CBU, CUIT o claves · "
          f"{inbox} en el Inbox · "
          f"{sum(n['vencida'] for n in notas)} notas vencidas · {sum(not n['fuente'] for n in notas)} sin fuente"
          + (f" · {sum(n['fecha_rara'] for n in notas)} con fecha que no se entiende (usar AAAA-MM-DD)" if any(n['fecha_rara'] for n in notas) else ""))
    print(escrito)
    if args.personas:
        c = escribir_personas(base, areas, rutinas_base, hoy)
        print(f"personas (solo para el dueño): {c / 'personas.md'} y personas.html")


if __name__ == "__main__":
    main()
