# Modelo de gestión del trabajo — Grupo ABC — árbol de producto
generated: 2026-12-21 04:30 · reconstruido desde los archivos, nunca editado a mano

**Resultado:** mejorar la visibilidad y el control sobre actividades, responsabilidades, carga, avances y resultados de los equipos (encargo de la dirección). El patrocinador necesita ver: diagnóstico con línea base en la semana 6, al menos el 50 % de las retroalimentaciones del piloto con hoja de aporte al fin del piloto (mes 4, meta referencial), una evaluación en sombra en el primer semestre y el primer uso formal para bonos en el segundo.

## Oportunidades

- **Evaluación sin evidencia del aporte** · `framed` · [brief](opportunities/evaluacion-sin-evidencia/brief.md)
  - Creencias: 0 confirmadas · 1 contradicha o debilitada · 1 sin verificar
  - Soluciones: `testing-several` · [solutions](opportunities/evaluacion-sin-evidencia/solutions.md) · 7 alternativas comparadas en 2 rondas: 3 en prueba, 1 discarded, 3 parked
    - A2 `constancia-propia` · en prueba · creencias #7 [value] y #8 [viability] sin verificar · pruebas T1 (#8) `inconclusive` (real, declarada por el usuario; decisión `continue`) y T2 (#7) `not run`, reemplazada por el nivel 1 del plan de exposición
    - A3 `testimonio-de-terceros` · en prueba · creencias #9 [value] y #10 [feasibility] sin verificar · pruebas T3 (#10) y T4 (#9) `designed`
    - A6 `rectificacion-rrhh` · en prueba · 3 creencias propuestas, sin registrar en el overview · sin prueba diseñada
  - Pruebas: `designed` · [solution-tests](opportunities/evaluacion-sin-evidencia/solution-tests.md) · 4 pruebas diseñadas, 1 con material, 1 analizada (T1), 1 reemplazada (T2)
  - Features:
    - **Hoja de aporte: la constancia del colaborador en la retroalimentación** (`constancia-propia`, A2) · metrics analyzed (nivel 1) · creencias #7, #8 y #11 a #14 sin verificar, #15 debilitada; la #7, la más riesgosa, probada solo en parte · [spec](features/constancia-propia/spec.md) · [exposure plan](features/constancia-propia/exposure-plan.md) · [metrics](features/constancia-propia/metrics.md) · última lectura: activación `on target`, 56 % (9 de 16) frente a 50 %; satisfacción `below target`, 13 % frente a 33 %; falta medir el segundo criterio de avance (real, declarada por el usuario) — [análisis](features/constancia-propia/reviews/2026-12-21-0243-metrics.md) · feedback: 103 entradas en 11 temas, con el celular, la falta de acuse y la nota ya puesta como los más frecuentes (real) — [análisis](features/constancia-propia/reviews/2026-12-21-0312-feedback.md)
    - **Registro y rectificación de aportes, versión mínima** (`registro-y-rectificacion`, A6 y A7) · request · borrador, implementación desde el 2026-12-28 y uso desde el 2027-01-25 (fecha fija) · 3 creencias por registrar · [request](features/registro-y-rectificacion/request.md)

## Lo que muestra el árbol

- 2 features: 2 cuelgan de una oportunidad framed, 0 de una minimal, 0 de ninguna
- 1 feature construida sobre una creencia más riesgosa que nadie probó antes de la spec (`constancia-propia`, #7; el nivel 1 la probó solo en parte)
- 0 requests vencidos sin registro de lo que pasó
- 0 oportunidades con evidencia detrás y sin soluciones comparadas
- 1 oportunidad con una alternativa elegida para probar y sin prueba diseñada (A6 `rectificacion-rrhh`)
- 1 oportunidad con pruebas diseñadas que todavía no tienen material
