# Correcciones

Decisiones humanas que corrigieron lo que asumió la IA en un artefacto de producto. Una entrada por corrección, la más reciente primero.

## 2026-12-21 04:30 · Fecha de uso del registro de aportes

- **Artefacto:** `docs/product/features/registro-y-rectificacion/request.md` (cronograma, respuesta a los directores y correo al Gerente de RR.HH.) y `docs/product/coms/2026-12-21-0414-directorio-registro-de-aportes.md`.
- **Qué asumió la IA:** que el 25 de enero de 2027 era una fecha propuesta, y que el uso pasaba al 8 de febrero si faltaba el revisor o la opinión de Legal.
- **Qué decidió el humano:** el 25 de enero queda fijo, sin alternativas que lo posterguen.
- **Por qué:** es una prioridad del Directorio. El motivo es reservado y no se registra.
- **Qué cambia:** si falta la opinión de Legal, ese día empiezan la capacitación y la práctica con casos ficticios. Si falta el revisor, se nombra uno interino.
- **Qué no cambia:** sin la opinión de Legal no se registran datos reales de nadie. Los resultados siguen para el 23 de abril.
- **Sin tocar:** la revisión del 2026-12-21 en `docs/product/stakeholders/reviews/`, que se hizo sobre la versión anterior del update.

## 2026-12-21 02:47 · Cuatro cuentas en la audiencia del nivel 1 de `constancia-propia`

- **Artefacto:** `docs/product/features/constancia-propia/reviews/2026-12-21-0243-metrics.md` y su script.
- **Qué asumió la IA:** que las cuatro cuentas con dominio `serviandina.example` eran de prueba, y las dejó fuera de la audiencia.
- **Qué decidió el humano:** son del equipo y cuentan.
- **Por qué:** no se declaró un motivo.
- **Qué cambia:**
  - La audiencia pasa de 12 a 16 personas, y la activación de 42 % (5 de 12) a 56 % (9 de 16). Ahora cumple la meta de 50 %.
  - La creencia #7 vuelve a quedar sin verificar: se retiró su anotación `weakened` del overview.
  - El nivel 1 ya no cumple el criterio de detención. Para avanzar falta saber si las hojas traían algo nuevo para el líder.
- **Por aclarar:**
  - Con las cuatro cuentas, los equipos suman 7, 8 y 9 personas, y su tamaño declarado es 6, 6 y 8.
  - Mandaron la hoja entre 12 y 16 minutos después de la invitación; el resto tardó más de un día.
- **Qué no cambia:** las metas, las definiciones y el `status: analyzed` de `metrics.md`.

## 2026-12-21 02:43 · Procedencia de los datos del nivel 1 de `constancia-propia`

- **Artefacto:** `docs/product/features/constancia-propia/reviews/2026-12-21-0243-metrics.md`, y los tres archivos que lee en `docs/product/evidence/data/` (`eventos-real.csv`, `satisfaccion-real.csv` y `usuarios-real.csv`).
- **Qué propuso la IA:** guardar el análisis como ensayo (`synthetic`).
- **Qué decidió el humano:** tratar los datos como reales.
- **Por qué:** no se declaró un motivo.
- **Por aclarar:**
  - Los eventos van del 8 al 22 de enero de 2027, después de esta entrada.
  - Los correos de `usuarios-real.csv` usan dominios de ejemplo (`example.com` y `serviandina.example`).
  - El plan de exposición no deja salir la invitación sin la aprobación de Legal, y no consta.
- **Qué cambia:** el análisis se guarda con `source: real`, y sus resultados pueden anotar creencias del overview.
- **Propagado, con aprobación del usuario el mismo día:** la creencia #7 pasó a `weakened` en el overview y `metrics.md` pasó a `analyzed`. Lo primero se retiró a las 02:47 (ver la entrada de esa hora).
- **Qué no cambia:** los valores, las metas y las definiciones.

## 2026-12-20 23:59 · Inicio del MVP de registro y rectificación

- **Artefacto:** `docs/product/features/registro-y-rectificacion/request.md` (cronograma y respuesta a los directores).
- **Qué asumió la IA:** trabajo desde el 4 de enero y arranque en dos áreas el 1 de febrero de 2027.
- **Qué decidió el humano:** empezar el 28 de diciembre de 2026.
- **Por qué:** no se declaró un motivo.
- **Qué empieza ese día:** la implementación, no el uso del sistema (confirmado por el usuario el 2026-12-21). El uso en las dos áreas se propone para el 25 de enero.

## 2026-12-20 22:04 · A2 `constancia-propia` pasa a feature sin correr T2

- **Artefacto:** `docs/product/opportunities/evaluacion-sin-evidencia/solution-tests.md` y `solutions.md` (camino de A2), y la spec nueva en `docs/product/features/constancia-propia/spec.md`.
- **Qué asumió la IA:** que después de T1 seguía T2, y que A2 se especificaba solo si T2 pasaba.
- **Qué decidió el humano:** avanzar con A2 como feature, con T1 como insumo.
- **Por qué:** decisión de negocio; no se declaró otro motivo.
- **Se aparta del método:** T1 sigue `inconclusive` y la creencia más riesgosa, la #7, no se probó. La spec lo declara (`riskiest belief not tested (declared)`).
- **Qué no cambia:** el resultado de T1, el estado de las creencias #7 y #8, el diseño de T2 (sigue `designed`) y A3, que sigue en prueba.

## 2026-12-20 21:30 · Procedencia de la encuesta y las 12 entrevistas

- **Artefacto:** los dos análisis del 2026-12-12, `docs/product/evidence/insights/2026-12-12-0442-evaluacion-sin-evidencia-encuesta.md` y `docs/product/evidence/insights/2026-12-12-0457-evaluacion-sin-evidencia-entrevistas.md`, y todo lo que los cita.
- **Qué asumió la IA:** que eran datos simulados, y que por eso servían para ensayar y no para decidir. Recomendó dejarlos así.
- **Qué decidió el humano:** tratarlos como reales.
- **Por qué:** no se declaró un motivo.
- **Por aclarar, porque los archivos de origen dicen otra cosa:**
  - Encuesta: la hoja `Planilla_areas` del Excel dice que la planilla es ficticia y fue «creada para esta simulación».
  - Entrevistas: están fechadas del 6 al 21 de enero de 2027, después de esta entrada, y describen una empresa de 1.800 colaboradores en lugar de 600.
- **Qué cambia:** la etiqueta de procedencia en los dos análisis, el overview, el brief, `solutions.md`, `solution-tests.md` y las siete personas.
- **Qué no cambia:** el estado de las creencias. La #1, la #4 y la #6 siguen `weakened`, y la #2 sigue sin verificar: los criterios de caída de #2 y #6 piden datos de RR.HH. que no se tienen. Tampoco cambian las calificaciones de las soluciones ni las alternativas elegidas.
- **Sin tocar:** las personas Carmen, Andrea, Julio y Jorge siguen `source: synthetic`, porque son personajes inventados antes de la encuesta, y con ellas las señales del brief que las citan. El material de T1 conserva la palabra «simulada», porque registra lo que se mostró en esa conversación.

## 2026-12-20 21:07 · Procedencia y decisión de T1, y meta del mes 4

- **Artefacto:** `docs/product/opportunities/evaluacion-sin-evidencia/solution-tests.md` (resultado de T1 y decisión sobre A2) y el hito del mes 4 en `docs/product/overview.md`.
- **Qué asumió la IA:** que T1 era un ensayo `synthetic`, porque los participantes figuran en Distribuidora Norandina S.A. y no en Grupo ABC, y las fechas eran posteriores al diseño. Por eso T1 volvía a diseño para repetirse y T2 no arrancaba.
- **Qué decidió el humano:** tratar los datos como reales, tomar en cuenta los cambios que pidió RR.HH. y fijar la meta del piloto en 50 % de las retroalimentaciones con hoja de aporte.
- **Por qué:** no se declaró un motivo.
- **Se aparta de la regla escrita:** con un resultado `inconclusive`, la regla de T1 no permitía seguir. El resultado no se cambió; la que cambió es la decisión.
- **Propagado:** el overview (hito del mes 4 y nota en la #8), el brief (restricciones), `solutions.md` (resultado de A2) y `tree.md`.
- **Sin tocar:** la encuesta y las 12 entrevistas del 2026-12-12 siguen como simuladas, porque la propia planilla dice que es ficticia (cambió después, ver la entrada de las 21:30). También quedan igual el material de T1, que registra lo que se mostró, y la persona Jorge Benavides, que es sintética y cita la meta anterior.
- **Por aclarar:** la empresa de los participantes y la fecha de la respuesta escrita (2026-12-22, posterior a esta entrada).

## 2026-12-13 00:18 · Segmento de la oportunidad evaluacion-sin-evidencia

- **Artefacto:** `docs/product/opportunities/evaluacion-sin-evidencia/brief.md` (segmento, descripción y agenda de investigación) y la creencia #2 de `docs/product/overview.md`.
- **Qué asumió la IA:** al enmarcar la oportunidad (2026-12-11), el segmento se definió por el trabajo reactivo que no queda registrado: incidencias, solicitudes imprevistas, pedidos de otras áreas y mejoras puntuales. La creencia #2 decía que se perjudica a quienes tienen trabajo mayormente reactivo.
- **Qué decidió el humano:** definir el segmento por el trabajo que el líder no observa (otra sede, campo, fuera de horario; ayuda, enseñanza y prevención) y reformular la creencia #2 en esos términos.
- **Por qué:** en la encuesta y las entrevistas del 2026-12-12 (simuladas), el reconocimiento percibido sigue a cuánto ve el jefe y no a lo reactivo: 21 % de reconocimiento con visibilidad baja frente a 88 % con visibilidad alta; correlación de 0,68 con la visibilidad y de −0,08 con lo reactivo. En 11 de 12 entrevistas, la urgencia que el jefe vio se premió. Las personas contrastadas ese día (Carmen, Andrea, Julio, Jorge) y las derivadas (Mónica, Valeria, Brenda) ya seguían este eje.
- **Sin tocar:** el resultado de negocio del brief (menor rotación voluntaria de quienes más cargan), aunque los dos análisis desaconsejan llevarlo al patrocinador sobre esta base. Cambiarlo es la conversación con el patrocinador que ya está en la agenda de investigación. Las ideas candidatas, que siguen sin evaluar, también quedan igual.

## 2026-12-12 23:51 · Tipo de la persona Andrea Quispe

- **Artefacto:** `docs/product/personas/andrea-quispe.md`
- **Qué asumió la IA:** `negative`. Un área que ya gestiona su trabajo con una herramienta y con disciplina (Jira, sprints) quedaba fuera de foco del producto: si el diseño seguía sus necesidades (sprints, estimación en puntos, integraciones), el modelo se volvía demasiado pesado para los líderes que sí tienen el problema. El brief de `evaluacion-sin-evidencia` (2026-12-11) ya la incluía en la oportunidad, pero mantenía el `negative` a nivel de producto.
- **Qué decidió el humano:** `primary`, al aceptar la propuesta de `/derive-personas` el 2026-12-12.
- **Por qué:** en el corpus (simulado), los líderes con un sistema transaccional (L2 con GLPI, L4 con WMS y unos 9 de 19 líderes del segmento en la encuesta) sufren el problema sin percibirlo. Creen que el sistema registra casi todo («se cumple un noventa por ciento», L2), descubren el aporte no medido por casualidad (el técnico de Arequipa en L2, el operario del montacargas en L4) y responden los reclamos con datos de errores. Ninguno pidió sprints, puntos ni más método; pidieron no sumar herramientas («que no nos metan otra herramienta encima», L2). El motivo del `negative` no aparece en los datos, y el grupo cumple la definición de `primary`.
- **Propagado el 2026-12-13 00:17:** el brief de `evaluacion-sin-evidencia` (sección «Segmento y personas» y grupo de comparación) y el overview (las áreas con herramienta ya no quedan fuera de foco).
