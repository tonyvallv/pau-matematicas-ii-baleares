# PAU Matemáticas II · Illes Balears (Illes Balears) — Skill para Claude

Skill para Claude que genera **exámenes y ejercicios tipo PAU/PBAU de Matemáticas II de las Islas Baleares** con el formato de la UIB, con **solucionario y criterios de corrección**, y los entrega en **PDF**.

## Qué hace

- **Examen completo** con la estructura vigente: Part A (3 preguntas obligatorias: geometría contextualizada, análisis, probabilidad) + Part B (2 preguntas con dos opciones: análisis y álgebra). 5 preguntas de 2 puntos, 90 minutos.
- **Examen de un solo bloque**: "hazme un examen solo de análisis", "uno de geometría"… Misma maquetación y tiempo, todos los problemas del bloque pedido.
- **Ejercicios sueltos tipo PAU** de un tema ("5 ejercicios de Bayes"), con tiempo orientativo.
- **Análisis de patrones** de los exámenes de 2019–2026.
- **Solucionario** paso a paso con baremo según los criterios de la UIB (errores leves/graves) y tabla de tiempos.
- Respeta los contenidos **no priorizados en 2026/27** (p. ej. sin binomial ni normal, sin inversas 3×3 por adjuntos).
- Castellano por defecto; catalán si se pide.

## Instalación

### Claude Code

```bash
npx skills add tonyvallv/pau-matematicas-ii-baleares
```

O manualmente: copia la carpeta `skills/pau-matematicas-ii-baleares` en `~/.claude/skills/`.

### claude.ai

1. Descarga este repositorio como ZIP (**Code → Download ZIP**) y comprime solo la carpeta `skills/pau-matematicas-ii-baleares` en un `.zip`.
2. En claude.ai: **Configuración → Capacidades → Skills → Subir skill** y selecciona el `.zip`.

## Uso

Pídeselo a Claude con naturalidad, por ejemplo:

- "Hazme un modelo de PBAU de Matemáticas II de Baleares"
- "Quiero un examen tipo UIB solo de análisis"
- "Dame 4 ejercicios tipo PAU de sistemas con parámetro"
- "En catalán, un simulacre complet amb solucionari"

## PDF

- **macOS**: `scripts/html_a_pdf.swift` usa el motor de Safari (no hay que instalar nada).
- **Otros sistemas**: `scripts/html_a_pdf.py` usa Playwright o Chrome/Chromium en modo headless.
- Las fórmulas se dibujan con KaTeX desde una CDN: hace falta conexión a internet al generar el PDF.

## Estructura

```
skills/pau-matematicas-ii-baleares/
├── SKILL.md                     # instrucciones principales
├── references/
│   ├── formato-examen.md        # estructura, cabeceras, tiempos
│   ├── patrones-por-bloque.md   # tipos de pregunta reales 2019–2026
│   └── temario-y-criterios.md   # matriz de especificaciones y criterios de corrección
├── assets/plantilla-examen.html # plantilla A4 (KaTeX)
└── scripts/
    ├── validar_examen.py        # comprueba estructura y sumas de puntos
    ├── html_a_pdf.swift         # HTML → PDF (macOS)
    └── html_a_pdf.py            # HTML → PDF (resto)
```

## Aviso

Proyecto no oficial, sin relación con la Universitat de les Illes Balears. Los exámenes generados son **modelos de práctica**; consulta siempre la información oficial de la UIB sobre la prueba.
