---
name: pau-matematicas-ii-baleares
description: Genera exámenes y ejercicios tipo PAU/PBAU de Matemáticas II de las Islas Baleares (UIB) con el formato oficial (Part A obligatoria + Part B con opciones, 5 preguntas de 2 puntos, 90 minutos), con solucionario y criterios de corrección. Úsala siempre que el usuario pida un modelo de selectividad, examen PAU, PBAU o EBAU de Matemáticas II de Baleares/UIB, ejercicios "tipo PAU" de análisis, álgebra, geometría o probabilidad para 2º de bachillerato, un simulacro, un examen de un solo bloque (p. ej. "examen solo de análisis") o que analice patrones de exámenes anteriores de la UIB, aunque no diga "skill" ni "UIB" explícitamente si el contexto es Matemáticas II de bachillerato en Baleares.
---

# Exámenes PAU Matemáticas II · Illes Balears (UIB)

Esta skill produce exámenes y ejercicios que un profesor o alumno de 2º de bachillerato de Baleares reconocería como "de la UIB": misma estructura, misma maquetación, mismo tipo de enunciados, misma puntuación por apartados y contenidos dentro de lo que la UIB declara evaluable. El valor está en la fidelidad: un examen bonito pero con una estructura distinta, temas no prioritarios o cálculos feos no sirve para preparar la prueba.

## Archivos de referencia (léelos según lo que necesites)

| Archivo | Cuándo leerlo |
|---|---|
| `references/formato-examen.md` | Siempre. Estructura, textos de cabecera (ca/es), tiempo, reglas de puntuación, maquetación por páginas. |
| `references/patrones-por-bloque.md` | Siempre antes de redactar problemas. Tipos de pregunta reales 2019–2026 por bloque, contextos, repartos de puntos. |
| `references/temario-y-criterios.md` | Al elegir contenidos y al escribir el solucionario. Concreciones de la matriz, qué NO se prioriza en 2026/27, errores leves/graves, uso de calculadora, notación. |
| `assets/plantilla-examen.html` | Al producir el documento final (enunciado y solucionario). |
| `scripts/validar_examen.py` | Después de escribir el HTML, para comprobar estructura y sumas de puntos. |
| `scripts/html_a_pdf.swift` / `scripts/html_a_pdf.py` | Para generar el PDF final (Swift en macOS; Python con Chromium en el resto). |

Si el usuario tiene exámenes oficiales en su carpeta (p. ej. `Modelos Matemáticas PBAU Islas Baleares/`), puedes consultarlos para afinar el estilo, pero nunca copies un problema oficial tal cual: el objetivo son modelos nuevos.

## Qué puede pedir el usuario

1. **Examen completo** (por defecto): 5 preguntas con la estructura oficial vigente.
2. **Examen de un solo bloque** ("examen solo de análisis", "uno de geometría"): misma maquetación, mismas reglas (Part A con 3 obligatorias + Part B con 2 preguntas de doble opción, 2 puntos cada una, 90 minutos), pero todos los problemas del bloque pedido, cubriendo subtemas distintos del bloque. Ver la tabla de reparto en `formato-examen.md`.
3. **Ejercicios sueltos tipo PAU** de un tema (p. ej. "5 ejercicios de Bayes"): mismo estilo de enunciado y puntuación por apartados `[x punts]`, sin la estructura Part A/B, indicando el tiempo orientativo de cada uno.
4. **Análisis de patrones**: resumen de qué cae, con qué frecuencia y cómo, usando `patrones-por-bloque.md` (y los PDFs del usuario si los hay).

Si la petición es ambigua, elige lo más razonable y dilo en una línea; no bloquees con preguntas. Idioma por defecto: **castellano**; usa **catalán** si el usuario lo pide o escribe en catalán (la UIB publica en ambos, el original es en catalán).

## Flujo de trabajo

1. **Decide el plan del examen** antes de redactar: para cada pregunta, el bloque, la concreción de la matriz (p. ej. B.10 Bolzano, C.7 proyección ortogonal), el contexto y el reparto de puntos. Evita repetir subtema entre preguntas y entre P4.1/P4.2 o P5.1/P5.2: las dos opciones deben evaluar cosas distintas pero de dificultad equivalente (art. 13.7 RD 534/2024: elegir no puede reducir competencias evaluadas).
2. **Diseña los datos hacia atrás** para que los resultados sean limpios (enteros, fracciones sencillas, raíces simples). En la UIB los cálculos no son el obstáculo; lo es el razonamiento. Un determinante que da 0 para m = 1, una proyección con coordenadas enteras, un Bayes que compara 0,12 frente a 0,12…
3. **Resuelve cada problema por completo y verifica numéricamente** con `python3` (usa `fractions.Fraction` y `math`; sympy puede no estar instalado). No entregues un problema cuya solución no hayas comprobado: un error en un modelo de examen destruye la confianza del alumno. Comprueba también la coherencia contextual (probabilidades en [0,1], longitudes positivas, puntos con 3 coordenadas, tiempos ≥ 0).
4. **Estima el tiempo** de cada pregunta (ver `formato-examen.md`): el total debe caber en 90 minutos con margen de revisión. Si una pregunta supera ~20 min, simplifícala.
5. **Redacta el HTML** a partir de `assets/plantilla-examen.html` (copia el archivo y sustituye el contenido de ejemplo). Reparte el contenido en páginas como en los modelos oficiales (normalmente 3 páginas).
6. **Valida**: `python3 <ruta-skill>/scripts/validar_examen.py <examen.html>`. Corrige lo que señale. Si tienes navegador, comprueba además que ninguna página se desborda: sirve la carpeta con `python3 -m http.server` (las vistas previas de archivos locales pueden no cargar KaTeX desde la CDN) y revisa que `.pagina` no tenga la clase `desbordada` y que no haya `.katex-error`.
7. **Solucionario** en un segundo HTML con la misma plantilla (`<body class="solucionari">`): resolución paso a paso, puntuación desglosada por paso según los criterios de la UIB, y una nota de "errores típicos" por apartado (leves/graves según `temario-y-criterios.md`). Ocupa unas 4 páginas: reparte ~1,5 problemas por página, cierra con una tabla de tiempos por pregunta y ajusta los pies "n / N" al total real.
8. **Convierte a PDF** (el usuario quiere los exámenes en PDF; el HTML es solo el paso intermedio):
   - En macOS: `swift <ruta-skill>/scripts/html_a_pdf.swift examen.html` (motor de Safari, no instala nada; crea `examen.pdf` al lado, A4 vectorial, una hoja por `<div class="pagina">`). Avisa si alguna página se desborda.
   - En otros sistemas (p. ej. claude.ai): `python3 <ruta-skill>/scripts/html_a_pdf.py examen.html` (Playwright o Chrome headless).
   - Si ninguno funciona, entrega el HTML y explica: abrir en el navegador → Imprimir → Guardar como PDF (A4, márgenes "ninguno").
   Revisa el PDF resultante (léelo) antes de entregarlo: fórmulas renderizadas, nada cortado, pies "n / N" correctos.
9. **Entrega** los PDF en la carpeta de trabajo del usuario (p. ej. `Examenes generados/`), con nombres como `PAU-MatII-Analisis-Modelo1.pdf` y `...-Solucionario.pdf`; deja también los HTML por si quiere retocarlos. Si hay una herramienta para enviar archivos al usuario, úsala con los PDF. Explica en 3–5 líneas qué contiene cada pregunta y el tiempo estimado.

## Reglas de estilo de los enunciados (lo que hace que "suene a UIB")

- Problema 1 siempre **competencial-contextualizado** de geometría en el espacio: una situación real (estudio de grabación, satélites, contenedor, dron submarino, nave espacial…) donde el alumno debe **traducir el contexto a coordenadas** antes de calcular. A menudo con figura (descríbela en un `<figure>` con SVG sencillo si es útil). Los apartados están encadenados y el resultado debe tener sentido físico.
- Muchas preguntas de análisis, álgebra y probabilidad también van contextualizadas (dron, señal eléctrica, delfín, fábrica de fármacos, plataforma de videojuegos), pero también aparecen enunciados puramente matemáticos ("Sigui f(x) = …. Calcula …"). Mezcla ambos.
- Cada apartado lleva su puntuación en negrita entre corchetes al inicio: **[0.5 punts]**, **[1 punt]**, **[1.5 punts]**; o el problema entero **[2 punts]** si no tiene apartados. Usa punto decimal, como la UIB.
- Verbos típicos: *Calcula, Determina, Discuteix, Justifica, Demostra, Raoneu sense calcular…, Indica justificadament*. Incluye a menudo una pregunta de razonamiento sin cálculo (signo de una integral, si se puede determinar algo con los datos, si un máximo existe).
- Se aceptan datos que faltan o sobran en los problemas contextualizados, y preguntas del tipo "explica los pasos que seguirías" (ver especificaciones adicionales).
- No pidas calcular una inversa 3×3 por adjuntos: la UIB "proporciona información" (una identidad matricial, la propia inversa…). No pidas binomial ni normal en 2026/27 (no priorizadas).
