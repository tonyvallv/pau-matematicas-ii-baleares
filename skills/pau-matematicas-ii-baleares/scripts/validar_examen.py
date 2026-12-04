#!/usr/bin/env python3
"""Valida la estructura de un examen PAU Matemàtiques II generado con la plantilla.

Uso:
    python3 validar_examen.py examen.html            # examen completo (5 problemas, formato UIB)
    python3 validar_examen.py ejercicios.html --sueltos   # ejercicios sueltos: solo comprueba puntos/LaTeX

Comprueba:
  - Problemas 1..5 presentes; P4 y P5 con dos opciones (P4.1/P4.2, P5.1/P5.2); P1-P3 sin opciones.
  - Cada problema (o cada opción) suma 2 puntos.
  - Encabezados de Part A / Part B (o Parte A / Parte B).
  - Delimitadores LaTeX \\( \\) y \\[ \\] equilibrados y llaves equilibradas dentro de cada fórmula.
  - Número de páginas y numeración "n / N" del pie.
Solo usa la biblioteca estándar.
"""
import re
import sys
from html.parser import HTMLParser

PUNTS_RE = re.compile(r"\[\s*(\d+(?:[.,]\d+)?)\s*punt", re.I)


class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []          # (tag, classes, attrs)
        self.problems = {}       # num -> {"direct": [pts], "options": {id: [pts]}}
        self.pages = 0
        self.footers = []
        self.text_all = []
        self._in_punts = False
        self._punts_buf = ""
        self._in_peu = 0
        self._peu_buf = ""

    def _ctx(self, key):
        for tag, classes, attrs in reversed(self.stack):
            if key == "problema" and "problema" in classes:
                return attrs.get("data-num")
            if key == "opcio" and "opcio" in classes:
                return attrs.get("data-id")
        return None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").split()
        if tag in ("br", "img", "meta", "link", "input", "hr"):
            return
        self.stack.append((tag, classes, a))
        if "pagina" in classes:
            self.pages += 1
        if "problema" in classes:
            self.problems.setdefault(a.get("data-num"), {"direct": [], "options": {}})
        if "opcio" in classes:
            num = self._ctx("problema")
            if num is not None:
                self.problems[num]["options"].setdefault(a.get("data-id"), [])
        if "punts" in classes:
            self._in_punts = True
            self._punts_buf = ""
        if "peu" in classes:
            self._in_peu = len(self.stack)
            self._peu_buf = ""

    def handle_endtag(self, tag):
        if not self.stack:
            return
        # pop up to matching tag
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                t, classes, a = self.stack[i]
                if "punts" in classes and self._in_punts:
                    self._close_punts()
                if self._in_peu and i + 1 == self._in_peu:
                    self.footers.append(" ".join(self._peu_buf.split()))
                    self._in_peu = 0
                del self.stack[i:]
                break

    def _close_punts(self):
        self._in_punts = False
        m = PUNTS_RE.search(self._punts_buf)
        num, opt = self._ctx("problema"), self._ctx("opcio")
        if not m:
            print(f"  AVISO: etiqueta de puntos no reconocida: {self._punts_buf!r}")
            return
        val = float(m.group(1).replace(",", "."))
        if num is None:
            print(f"  AVISO: puntos {val} fuera de un <section class=\"problema\">")
            return
        if opt:
            self.problems[num]["options"][opt].append(val)
        else:
            self.problems[num]["direct"].append(val)

    def handle_data(self, data):
        self.text_all.append(data)
        if self._in_punts:
            self._punts_buf += data
        if self._in_peu:
            self._peu_buf += " " + data


def check_latex(text, errors):
    # Ignora comentarios HTML, el código de los <script> y los saltos de línea de LaTeX "\\[2mm]".
    text = re.sub(r"<!--.*?-->|<script.*?</script>", " ", text, flags=re.S)
    text = re.sub(r"\\\\(\[[^\]]*\])?", " ", text)
    for left, right in ((r"\(", r"\)"), (r"\[", r"\]")):
        if text.count(left) != text.count(right):
            errors.append(f"Delimitadores LaTeX desequilibrados: {text.count(left)} '{left}' frente a {text.count(right)} '{right}'")
    for m in re.finditer(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", text, re.S):
        body = m.group(1) or m.group(2) or ""
        clean = body.replace(r"\{", "").replace(r"\}", "")
        if clean.count("{") != clean.count("}"):
            errors.append(f"Llaves desequilibradas en la fórmula: {body.strip()[:70]}…")
        for env in re.findall(r"\\begin\{(\w+\*?)\}", body):
            if body.count(r"\begin{%s}" % env) != body.count(r"\end{%s}" % env):
                errors.append(f"Entorno \\begin{{{env}}} sin cerrar en: {body.strip()[:70]}…")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    path = sys.argv[1]
    sueltos = "--sueltos" in sys.argv
    with open(path, encoding="utf-8") as f:
        html = f.read()
    p = Parser()
    p.feed(html)
    errors, warnings = [], []
    text = "".join(p.text_all)

    def total(vals):
        return round(sum(vals), 4)

    if not sueltos:
        expected = {str(i) for i in range(1, 6)}
        found = {k for k in p.problems if k}
        if found != expected:
            errors.append(f"Problemas encontrados {sorted(found)}; se esperan 1..5")
        for num in sorted(found):
            pr = p.problems[num]
            if num in ("4", "5"):
                ids = sorted(pr["options"])
                exp_ids = [f"P{num}.1", f"P{num}.2"]
                if ids != exp_ids:
                    errors.append(f"Problema {num}: opciones {ids}, se esperan {exp_ids}")
                for oid, vals in pr["options"].items():
                    if total(vals) != 2:
                        errors.append(f"{oid}: suma {total(vals)} puntos (debe ser 2) -> {vals}")
                if pr["direct"]:
                    errors.append(f"Problema {num}: hay puntos fuera de las opciones {pr['direct']}")
            else:
                if pr["options"]:
                    errors.append(f"Problema {num}: no debería tener opciones")
                if total(pr["direct"]) != 2:
                    errors.append(f"Problema {num}: suma {total(pr['direct'])} puntos (debe ser 2) -> {pr['direct']}")
        if not re.search(r"Parte?\s+A\.", text):
            errors.append("Falta el encabezado 'Part A.' / 'Parte A.'")
        if not re.search(r"Parte?\s+B\.", text):
            errors.append("Falta el encabezado 'Part B.' / 'Parte B.'")
        if not re.search(r"TOTES|TODAS", text):
            warnings.append("No aparece 'Contestau TOTES' / 'Contestad TODAS' en la Part A")
    else:
        for num, pr in p.problems.items():
            for oid, vals in pr["options"].items():
                if not vals:
                    warnings.append(f"{oid}: sin puntuación")
            if not pr["direct"] and not pr["options"]:
                warnings.append(f"Ejercicio {num}: sin puntuación")

    check_latex(html, errors)

    n = p.pages
    for i, ft in enumerate(p.footers, 1):
        m = re.search(r"(\d+)\s*/\s*(\d+)", ft)
        if m and (int(m.group(1)) != i or int(m.group(2)) != n):
            warnings.append(f"Pie de la página {i}: '{ft}' no coincide con {i} / {n}")

    print(f"Archivo: {path}")
    print(f"Páginas: {n}")
    for num in sorted(k for k in p.problems if k):
        pr = p.problems[num]
        if pr["options"]:
            desc = ", ".join(f"{k}={total(v)}" for k, v in sorted(pr["options"].items()))
        else:
            desc = f"{total(pr['direct'])}"
        print(f"  Problema {num}: {desc}")
    for w in warnings:
        print(f"AVISO: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        sys.exit(1)
    print("OK: estructura correcta.")


if __name__ == "__main__":
    main()
