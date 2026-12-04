#!/usr/bin/env python3
"""Convierte un examen HTML de la plantilla en PDF A4 cuando no hay macOS (p. ej. en el entorno de claude.ai).

Uso:  python3 html_a_pdf.py examen.html [salida.pdf]

Prueba, por orden:
  1. Playwright (Chromium) si está instalado:  pip install playwright && playwright install chromium
  2. Un Chrome/Chromium del sistema en modo headless (--print-to-pdf).
En macOS es preferible scripts/html_a_pdf.swift (no necesita instalar nada).
Las fórmulas se cargan desde la CDN de KaTeX: hace falta acceso a internet.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def con_playwright(html: Path, pdf: Path) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pag = nav.new_page()
        pag.goto(html.resolve().as_uri(), wait_until="networkidle")
        try:
            pag.wait_for_function("typeof window.katex !== 'undefined' && document.fonts.status === 'loaded'", timeout=20000)
        except Exception:
            print("AVISO: KaTeX no se ha cargado (¿sin internet?); las fórmulas saldrán como texto LaTeX.")
        pag.wait_for_timeout(500)
        errores = pag.evaluate("document.querySelectorAll('.katex-error').length")
        if errores:
            print(f"AVISO: {errores} fórmulas con error de KaTeX")
        pag.emulate_media(media="print")
        pag.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
        nav.close()
    return True


def con_chrome(html: Path, pdf: Path) -> bool:
    for nombre in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome"):
        exe = shutil.which(nombre)
        if exe:
            break
    else:
        return False
    with tempfile.TemporaryDirectory() as perfil:
        cmd = [exe, "--headless=new", "--disable-gpu", "--no-sandbox", f"--user-data-dir={perfil}",
               "--no-pdf-header-footer", "--virtual-time-budget=15000",
               f"--print-to-pdf={pdf}", html.resolve().as_uri()]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return r.returncode == 0 and pdf.exists()


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    html = Path(sys.argv[1])
    pdf = Path(sys.argv[2]) if len(sys.argv) > 2 else html.with_suffix(".pdf")
    for metodo in (con_playwright, con_chrome):
        try:
            if metodo(html, pdf):
                print(f"PDF creado: {pdf} ({metodo.__name__})")
                return
        except Exception as e:  # prueba el siguiente método
            print(f"AVISO: {metodo.__name__} falló: {e}")
    print("ERROR: no hay ningún motor disponible para crear el PDF. Entrega el HTML e indica: "
          "abrir en el navegador → Imprimir → Guardar como PDF (A4, márgenes: ninguno).")
    sys.exit(1)


if __name__ == "__main__":
    main()
