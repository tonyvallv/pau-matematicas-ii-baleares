# Patrones de los exámenes oficiales UIB (2019–2026)

Resumen de 15 exámenes oficiales de Matemàtiques II (Juny y Juliol 2019–2026) y del Model 1 de 2026. Úsalo para elegir tipos de problema, contextos y repartos de puntos. Inventa siempre datos y contextos nuevos.

## Tendencias generales

- **2025–2026**: giro competencial. Casi todos los problemas tienen contexto real, apartados encadenados y preguntas de "justifica si se puede / razona sin calcular". Menos cálculo mecánico largo.
- Desaparece la normal/binomial a partir de 2025 (antes siempre había una pregunta de N(0,1) con tabla).
- Las inversas se dan o se deducen de una identidad matricial; no se piden por adjuntos en 3×3.
- Reutilización: la UIB recicla enunciados (el de natación 38 %/ciclismo 21 % aparece en 2024 y en el modelo 2026; AX−X=B en 2023 y en el modelo 2026). Es válido usar "variantes" de enunciados clásicos con datos nuevos.
- Repartos de puntos de los apartados: 1+1 (lo más común), 0.5+1.5, 1.5+0.5, 0.5×4, 1.25+0.75, 0.75+0.75+0.5… o [2 punts] sin apartados (frecuente en 2026 para un único cálculo de peso: un límite, una discusión de sistema, Bolzano).

## Bloque C — Geometría (Problema 1, competencial)

Esquema: contexto → definir/obtener coordenadas → objeto geométrico (recta, plano) → operación (proyección, intersección, distancia, coplanaridad) → interpretación.

Ejemplos reales:
- **Micrófonos colgados del techo (Juny 2026)**: techo a 7 m, micrófonos en (x, y) con cables de 1, 2, 3 m → coordenadas z = 7 − cable; (a)[1] plano por los 3 micrófonos; (b)[1] cuarto micrófono = proyección ortogonal del músico P(4,3,0) sobre el plano.
- **Satélites (Juliol 2026)**: puntos en decenas de miles de km; "forman un plano orbital si son coplanarios con el centro de la Tierra" → (a)[1] ¿A, B, C forman plano orbital? (determinante/producto mixto con O); (b)[1] proponer un punto F para que D, E, F formen plano orbital (respuesta abierta).
- **Nave a la Luna (Model 2026)**: dirección (2,3,6) (módulo 7) y distancia 384 400 km → coordenadas escalando el unitario; plano perpendicular a la trayectoria por la Luna; dirección de reajuste = diferencia de vectores; intersección recta–plano z = 0. 4 × [0.5].
- **Contenedor (Juliol 2025)**: el alumno elige el sistema de referencia, vértices de un prisma 3×2×2.5, longitud de vigas diagonales y plano que las contiene, ¿cabe una lámina 2.75×2.75 por la puerta 2×2.5? (diagonal).
- **Dispositivo submarino (Juny 2025)**: bajar 315 m, desplazarse 37 m sobre una recta dada para llegar a −350 m, plano z = −350, ¿choca con un objeto que sigue una recta paramétrica? (intersección recta–plano + coherencia).

Repertorio no contextual (2019–2024), útil como apartados o para exámenes solo de geometría: vértice D de un paralelogramo; punto E con AE ⟂ plano ABC y |AE| = 1; plano paralelo a distancia 1; posición relativa de dos planos con parámetros a, b (coincidentes/paralelos/secantes/perpendiculares); posición relativa de dos rectas (se cortan/se cruzan, perpendicularidad); plano paralelo a dos rectas por un punto; triángulo rectángulo y ¿se puede completar un cuadrado con un vértice?; coplanaridad con parámetro; triángulo del plano con los ejes y su área; recta perpendicular/paralela/contenida en plano según parámetros, distancia recta–plano; punto que divide un segmento en 3/4–1/4; recta perpendicular a un plano en forma implícita; ángulo recta–plano; área del paralelogramo; proyección ortogonal de recta sobre plano.

## Bloque B — Análisis (Problema 2 y Problema 4)

**Problema 2 (obligatorio)**, ejemplos:
- [2] Límite con L'Hôpital tipo 0·∞: lím x→0⁺ (4x³/(x²+1))·ln x (Juny 2026).
- Límites en los extremos del dominio de f(x) = (x⁴ − 6x³ + eˣ)/√x con gráfica dada + área entre f, y = −1, x = 2, x = 4 (Juliol 2026).
- Área entre x² y |x| [1]; razonar sin calcular el signo de ∫₁² x eˣ dx [0.5]; calcularla por partes [0.5] (Model 2026).

**Problema 4 (opción)**, ejemplos:
- Señal eléctrica I(t) = 50 t e^(−0.2t): instante e intensidad máxima [1]; primitiva por partes [1].
- Dron y(t) = (t³ + t² + 2t − 1)/(t⁴ + 2): demostrar que pasa por la altura de referencia (Bolzano) [2].
- f(x) = (x³+1)/(x+2): demostrar ≥ 1 punto crítico en tres intervalos (Bolzano sobre f′) [1.25]; clasificarlos [0.75].
- Delfín d(t) = 140(1 − e^(−0.05t)): límite en el infinito [0.5]; estudio de la velocidad d′(t), máxima y mínima [1.5].
- f(x) = arctg(x + π): concavidad e inflexión [1]; lím f(x)/sin x en −π y qué pasa si cambiamos el denominador por g con g(−π)=2 [1].
- Optimización: perímetros de cuadrado + triángulo equilátero = 100 m, área mínima [1.5]; ¿existe máximo? (extremos del intervalo) [0.5].
- Altitud A(x) cúbica en [0, 500]: Bolzano para altitud 0 [1.5]; puntos críticos y monotonía para unicidad [1].
- f(x) = 1/(x ln 2x): dominio y comportamiento en los extremos [1]; área con cambio de variable [1.5].
- Concentración H(t) = 20/(1 + e^(−t)): valor inicial, siempre creciente, límite.
- Recta tangente a y = x² − 4 en (2,0) + área entre curva, eje OY y tangente.

Repertorio anterior: continuidad/derivabilidad de funciones a trozos con parámetros a, b; Rolle y su "contradicción" con funciones no derivables (1 − ∛x², 1/x⁴); integral racional (x⁴+2x−6)/(x²+x−2); área entre 6x − x² y x² − 2x; modelos e^(−x)(2x+1) y e^(−x) + 0.15x + 1 (valor inicial, límite, mínimo/máximo, "¿hay algún momento en que…?"); optimización de valla con costes por lado; determinar a, b de f(x) = ax + b√x con máximo en x=100.

## Bloque E — Probabilidad (Problema 3)

- Árbol + Bayes con decisión: plataforma de videojuegos 40 % competitivos, 30 % / 20 % torneos; (a)[0.5] probabilidad condicionada directa; (b)[1.5] "sabiendo que participa en torneos, ¿qué es más probable…?" (Juny 2026).
- Tabla de contingencia con recuentos: instituto de 60 alumnos, 60 % básquet, 35 % federados, 25 % ambos; (a)[1] ¿hay federados que no juegan? ¿cuántos?; (b)[1] P(federado | básquet) (Juliol 2026).
- Dos personas sin reemplazamiento: natación 38 %, ciclismo 21 %; una de cada deporte [1]; condicionada [1] (Model 2026, 2024).
- Drones averiados 45 %, mal uso 40 % / 55 %: tres apartados (complementario, condicionada, Bayes) (2025).
- Álgebra de sucesos: P(A) = 0.75, P(B′) = 0.45, P(A − B) = 0.3 → P(A∩B), P(B − A), P(A′∩B′) (2025); independencia; leyes de De Morgan.
- Prueba diagnóstica (tuberculosis 0.0005, sensibilidad/especificidad 99 %) (2025); urnas con extracción sin reemplazamiento (2022); alumnado STEM por sexo.

## Bloque A+D — Álgebra (Problema 5)

- Ecuación matricial con identidad: AB + A + I = 2A → A⁻¹ = I − B (o similar) [1]; con B dada, resolver Ax = b usando la inversa obtenida [1] (Juny 2026). Variante 2025: AB + I = A con A y A⁻¹ dadas, calcular B y ver si es invertible.
- Sistema con parámetro en contexto: mezclas químicas, m ≥ 0, "¿se pueden determinar las cantidades?" [2] (Juny 2026).
- Dimensiones: A 2×3, B 1×3, C 2×3, D 2×3; ¿se puede AC, D⁻¹A, B(A+C)ᵀ? [2] (Juliol 2026).
- Costes de servicios con 3 eventos; ¿se determinan de forma única? (sistema compatible indeterminado) [2] (Juliol 2026).
- Matriz de datos (fábrica de fármacos, 4 clientes × 3 fármacos con devoluciones negativas y fila de ceros): interpretar filas/columnas [0.5]; precios unitarios con un sistema 3×3 (sobra un dato) [1.5] (Model 2026).
- AX − X = B y AZ = O con A 2×2 (Model 2026, 2023).
- Puesto de comida (frankfurts, hamburguesas, refrescos): con 2 ecuaciones no se puede; con un dato más sí (2025). Discusión de sistema con parámetro k y resolución (2025).
- Repertorio anterior: rango con parámetro, inversa con parámetro, Aᵀ A − B Bᵀ, matrices que cumplen A² = 3A + I, X tal que XM + A = C.

## Contextos que funcionan

Islas Baleares y la UIB (Escola Politècnica Superior, vino de Mallorca, Palma), tecnología (drones, satélites, streaming, señales), ciencia (química, biología marina, medicina), deportes y vida escolar, economía cotidiana (puestos de comida, alquiler de material). Las magnitudes llevan unidades y su interpretación cuenta.
