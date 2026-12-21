# Modelo de gestión del trabajo — Grupo ABC

mode: new · internal

Modelo con el que Grupo ABC (sector finanzas, Lima, desde 1991; 600 colaboradores en 30 áreas; trabajo presencial, virtual e híbrido) planifica, prioriza, asigna, monitorea y evalúa el trabajo de sus equipos. Hoy no existe: las tareas se asignan por correo, WhatsApp, reuniones y Excel compartido; el seguimiento se hace en reuniones semanales y consultas directas, sin sistema; la carga de cada persona se estima de memoria, y la evaluación semestral se basa en la percepción del líder, sin metas anuales ni indicadores del área. La dirección encargó explorar la oportunidad de mejorar la visibilidad y el control sobre actividades, responsabilidades, carga, avances y resultados de los equipos; no está decidido que la respuesta sea una plataforma. La organización ya tiene licencias de Microsoft 365, Teams y Excel.

## Para quién

Líderes y mandos medios con equipos de 6 a 25 colaboradores directos, en áreas con trabajo variado (actividades recurrentes, proyectos y solicitudes imprevistas), y los colaboradores de esos equipos. Los líderes sufren el problema directamente: asignan y hacen seguimiento sin una vista consolidada. Ganan la capacidad de decidir con datos; arriesgan tiempo si el modelo les exige reportar más.

- Tamaño declarado: 30 líderes y 600 colaboradores. Equipos por tamaño: 50 % de 6 a 10 personas, 35 % de más de 10 y 15 % de 1 a 5.
- Según lo declarado, el seguimiento "de memoria" deja de funcionar a partir de seis personas.
- Fuera de foco en esta etapa: los equipos de cinco personas o menos. Sirven como grupo de comparación: si ellos no tienen el problema, se aprende qué los diferencia.
- Por verificar: como el 15 % de los equipos (de 1 a 5 personas) queda fuera de foco, el segmento real sería de unos 25 líderes, no 30.
- Las áreas que ya usan una herramienta de gestión con disciplina están en foco (decidido el 2026-12-12; ver `docs/product/corrections.md`). Usar una herramienta no garantiza que todo el trabajo quede registrado. En TI, Jira cubre los requerimientos de proyecto, pero las incidencias y las mejoras puntuales quedan fuera del registro y de las métricas (declarado el 2026-12-11). En la encuesta y las entrevistas, los líderes con un sistema de tickets o de almacén tienen el mismo punto ciego (enseñar, prevenir, lo que no pasa por el sistema) y no lo perciben. La oportunidad `evaluacion-sin-evidencia` define su segmento por el trabajo que el líder no observa, no por la falta de herramienta; ver `docs/product/opportunities/evaluacion-sin-evidencia/brief.md`.

## Patrocinador

**Gerente de RR.HH.** No le basta con ver la carga: necesita información objetiva, histórica y trazable para evaluar el desempeño desde dos perspectivas.

- **Jefe directo:** evaluación trimestral con cierre semestral, para retroalimentación, redistribución de carga y propuestas de bono.
- **RR.HH.:** evaluación semestral y anual, para aumentos, renovaciones, promociones y equidad interna.

Lo que necesita ver para seguir financiando:

- **Semana 6:** un diagnóstico con línea base de carga, rotación, horas extra y de cómo se sustentan hoy las decisiones salariales.
- **Mes 4 (fin del piloto):** al menos el 50 % de las retroalimentaciones del piloto hechas con una hoja de aporte (meta referencial), reportado por cada líder a RR.HH. por área. Desde el 2026-12-20 reemplaza a «más del 80 % de adopción del registro y consolidados validados por los colaboradores» (ver `docs/product/corrections.md`).
- **Primer semestre:** una evaluación "en sombra" comparada con la actual: dónde coincide, dónde difiere y por qué, y si los colaboradores la perciben como justa.
- **Segundo semestre:** el primer uso formal del modelo para bonos. Para aumentos, renovaciones y promociones hacen falta al menos dos ciclos calibrados, es decir, entre 12 y 18 meses.

Riesgos a conversar: que se presione para usar el modelo en aumentos o promociones este mismo semestre, sin historial ni calibración que lo respalden; y el uso de datos de desempeño individual frente a la normativa peruana de protección de datos personales y la laboral, que hay que verificar con el área legal.

## Creencias no verificadas

Ordenadas por impacto × incertidumbre: la primera es la siguiente a atacar.

La encuesta y las 12 entrevistas del 2026-12-12 se tratan como reales desde el 2026-12-20, por decisión del usuario. Lo que no cuadra en su origen está en `docs/product/corrections.md`.

1. [product] [value] Los colaboradores que cargan más trabajo, o cuyo trabajo es poco visible, verán el registro como una protección (evidencia de su aporte frente a decisiones arbitrarias) y lo llevarán con honestidad aun sabiendo que alimenta la evaluación. Se cae si en las entrevistas la mayoría lo percibe como control o como carga extra y anticipa que registraría para cubrirse.
   — weakened by [2026-12-12-0457-evaluacion-sin-evidencia-entrevistas](evidence/insights/2026-12-12-0457-evaluacion-sin-evidencia-entrevistas.md) (2026-12-12) · la constancia propia es privada y se usa para defenderse; 5 de 6 registros que otros veían se llenaban solo con una parte
2. [opportunity: evaluacion-sin-evidencia] [value] En los equipos del segmento, la evaluación semestral favorece el trabajo que el líder observa. Los colaboradores cuyo trabajo ocurre mayormente fuera de su vista (en otra sede, en campo o fuera de horario, o como ayuda, enseñanza y prevención que ningún sistema registra) reciben calificaciones y bonos por debajo de lo que su propio líder reconoce como su aporte cuando revisa los hechos, y el líder no puede sustentar esas decisiones ante un reclamo. Se cae si, al reconstruir un semestre de evaluaciones con datos de RR.HH. y entrevistas, no hay diferencia sistemática entre colaboradores con poca y mucha visibilidad para su jefe (aproximada por el lugar de trabajo: otra sede o campo frente a la sede del jefe), o si los líderes sí sustentan sus calificaciones con hechos de todo el semestre.
   — reformulada el 2026-12-13 (ver `docs/product/corrections.md`). La versión anterior decía que se perjudica a quienes tienen trabajo «mayormente reactivo y no registrado». La debilitaron dos análisis del 2026-12-12: [2026-12-12-0442-evaluacion-sin-evidencia-encuesta](evidence/insights/2026-12-12-0442-evaluacion-sin-evidencia-encuesta.md) (el reconocimiento percibido sigue a cuánto ve el jefe, B-Q5, no a lo reactivo, B-Q1) y [2026-12-12-0457-evaluacion-sin-evidencia-entrevistas](evidence/insights/2026-12-12-0457-evaluacion-sin-evidencia-entrevistas.md) (lo reactivo que el jefe ve se premia en 11 de 12 entrevistas; lo que se pierde es la prevención y la ayuda a compañeros). Esa evidencia apunta a favor de esta versión, que sigue sin verificar: su criterio de caída pide reconstruir un semestre de evaluaciones con datos de RR.HH., que todavía no se tienen.
3. [product] [value] Los líderes dejarán el correo, WhatsApp y Excel para asignar y hacer seguimiento solo si el nuevo modelo les quita menos tiempo que las reuniones semanales y las consultas directas de hoy; si les exige más reporte, volverán a los canales informales aunque sea obligatorio. Se cae si los líderes aceptan dedicar más tiempo que hoy a cambio de tener una vista consolidada.
4. [product] [value] A partir de seis personas, los líderes de áreas con trabajo variado ya no pueden decir sin preguntar qué tiene en curso cada persona ni quién está sobrecargado, mientras que los líderes del grupo de comparación sí pueden. Se cae si los líderes en foco estiman bien la carga de su equipo, o si el grupo de comparación tiene el mismo problema.
   — weakened by [2026-12-12-0442-evaluacion-sin-evidencia-encuesta](evidence/insights/2026-12-12-0442-evaluacion-sin-evidencia-encuesta.md) (2026-12-12) · el grupo de comparación muestra la misma brecha (4 de 5 pares, anecdótico)
5. [product] [viability] El Gerente de RR.HH. seguirá financiando aunque el modelo solo respalde bonos desde el segundo semestre, y aumentos o promociones recién entre los 12 y 18 meses. Se cae si RR.HH. o la dirección necesitan usarlo para aumentos o promociones este mismo semestre.
6. [opportunity: evaluacion-sin-evidencia] [viability] Una parte relevante de las salidas voluntarias de colaboradores con alta carga se explica porque su aporte no se reconoce en la evaluación y los bonos, y no solo por el salario o por el líder; sustentar la evaluación con evidencia reduciría esa rotación. Se cae si, en las entrevistas de salida de los últimos dos años y en entrevistas con colaboradores de alta carga, la falta de reconocimiento no aparece entre las principales causas de salida, o si la rotación de quienes más cargan (aproximada por horas extra) no es mayor que la del resto.
   — weakened by [2026-12-12-0442-evaluacion-sin-evidencia-encuesta](evidence/insights/2026-12-12-0442-evaluacion-sin-evidencia-encuesta.md) (2026-12-12) · postulan por igual quienes se sienten reconocidos y quienes no (21 % y 21 %)
   — weakened by [2026-12-12-0457-evaluacion-sin-evidencia-entrevistas](evidence/insights/2026-12-12-0457-evaluacion-sin-evidencia-entrevistas.md) (2026-12-12) · el reconocimiento aparece sin sugerirlo en 1 de 6 colaboradores; a 5 de 6 los retiene la estabilidad
7. [feature: constancia-propia] [value] Si el proceso los invita, los colaboradores cuyo trabajo el jefe ve poco llevan a la conversación de retroalimentación una constancia con fecha de su aporte del semestre, aunque hoy les dé vergüenza «venderse». Se cae si la mayoría de los invitados no la lleva, o si lleva solo lo que el líder ya conocía.
   — propuesta el 2026-12-13 en [solutions.md](opportunities/evaluacion-sin-evidencia/solutions.md) (A2, en prueba). Va al final del registro para no mover los números que ya se citan; no está ordenada por impacto × incertidumbre.
8. [feature: constancia-propia] [viability] El patrocinador acepta medir la adopción como la parte de las retroalimentaciones que se hacen con una hoja de aporte, en lugar de «más del 80 % de adopción del registro y consolidados validados». Se cae si el patrocinador mantiene el consolidado como condición para seguir financiando.
   — propuesta el 2026-12-13 en [solutions.md](opportunities/evaluacion-sin-evidencia/solutions.md) (A2, en prueba).
   — T1 `inconclusive` ([solution-tests.md](opportunities/evaluacion-sin-evidencia/solution-tests.md)): el patrocinador dijo que el consolidado no es condición y confirmó la medida con meta de 50 % y reporte por área. El 2026-12-20 el usuario decidió seguir con esos cambios. Sigue sin verificar hasta saber si la copia de la hoja al legajo es condición.
9. [feature: testimonio-de-terceros] [value] Quienes ven el trabajo sin evaluarlo (el compañero ayudado, el administrador de sede, la coordinadora) dejan durante el semestre constancias concretas y con fecha, repartidas entre las personas del equipo y no solo sobre las más cercanas. Se cae si, en un mes de prueba en dos áreas, las constancias son pocas, genéricas o se concentran en unas pocas personas.
   — propuesta el 2026-12-13 en [solutions.md](opportunities/evaluacion-sin-evidencia/solutions.md) (A3, en prueba).
10. [feature: testimonio-de-terceros] [feasibility] Legal permite que un tercero deje constancias sobre el trabajo de una persona que alimenten su evaluación, con el aviso que exige el DS 016-2024-JUS. Se cae si Legal lo prohíbe o lo condiciona a un consentimiento que impide recogerlas en el momento.
    — propuesta el 2026-12-13 en [solutions.md](opportunities/evaluacion-sin-evidencia/solutions.md) (A3, en prueba).
11. [feature: constancia-propia] [value] Con la hoja en la mano, el líder cambia su calificación o la sustenta con hechos que antes no tenía. Se cae si las notas y las explicaciones salen igual con hoja que sin ella.
    — registrada el 2026-12-20 desde la [spec](features/constancia-propia/spec.md). Las #11 a #15 van al final para no mover los números que ya se citan; no están ordenadas por impacto × incertidumbre.
12. [feature: constancia-propia] [value] La hoja no amplía la brecha entre quienes se promueven y quienes no. Se cae si la llevan sobre todo quienes trabajan a la vista de su líder.
    — registrada el 2026-12-20 desde la [spec](features/constancia-propia/spec.md).
13. [feature: constancia-propia] [viability] La meta del 50 % no lleva a los líderes a presionar a su equipo para llegar al número. Se cae si una parte relevante de quienes llevan la hoja dice que lo hizo porque su líder insistió.
    — registrada el 2026-12-20 desde la [spec](features/constancia-propia/spec.md).
14. [feature: constancia-propia] [feasibility] El calendario de la evaluación permite que la hoja llegue antes de la nota. Se cae si RR.HH. no puede mover la invitación o el cierre del sistema. — owner: RR.HH.
    — registrada el 2026-12-20 desde la [spec](features/constancia-propia/spec.md).
15. [feature: constancia-propia] [usability] Un colaborador que solo usa el celular llena la hoja sin ayuda. Se cae si necesita que otra persona se la llene.
    — registrada el 2026-12-20 desde la [spec](features/constancia-propia/spec.md).
    — weakened by [2026-12-21-0312-feedback](features/constancia-propia/reviews/2026-12-21-0312-feedback.md) (2026-12-21) · 11 de 16 personas que trabajan lejos reportan problemas en el celular; una hija escribió la hoja de su familiar y dos técnicos llamaron a su jefa; las 3 hojas incompletas son de usuarios de Android
