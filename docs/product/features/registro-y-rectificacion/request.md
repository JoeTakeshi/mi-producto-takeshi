---
created: 2026-12-20 23:56
status: open
requested by: directores, a través del Gerente de RR.HH.
starts: 2026-12-28 (decidido por el usuario el 2026-12-20)
due: 2027-01-25 (fixed)
trigger: unknown
opportunity: evaluacion-sin-evidencia
solutions: docs/product/opportunities/evaluacion-sin-evidencia/solutions.md (A6 y A7, ronda del 2026-12-20)
checked before the date: ensayo del 11 al 15 de enero con un líder y 5 o 6 personas (propuesto)
---

# Pedido: registro y rectificación de aportes, versión mínima

> **Borrador para revisar.** La implementación empieza el 28 de diciembre, por decisión del usuario. El uso empieza el 25 de enero, fecha fija desde el 2026-12-21, también por decisión del usuario. Los tiempos y las horas son estimaciones, no compromisos de las áreas.

## Como llegó

El usuario trajo dos textos el 2026-12-20: la propuesta del sistema (registro a cargo del jefe, reporte individual, códigos, rectificación e investigación) y lo acordado después con el Gerente de RR.HH.:

1. RR.HH. determina los aumentos con la información del sistema. Los jefes no ven esas decisiones.
2. Un tercero imparcial evalúa las discrepancias.
3. Los directores piden una fecha concreta. Hace falta un MVP viable, funcional y rápido, y lo demás se suma después.

No consta la fecha de la conversación ni qué vieron los directores que los hizo pedirlo.

## El problema detrás

Los líderes evalúan con lo que recuerdan y con lo que ven. Pierden las personas cuyo trabajo el jefe ve poco, sobre todo quienes están en otra sede o en campo: el 21 % siente reconocido su aporte, frente al 88 % de quienes dicen que el jefe ve casi todo, y recibió bono el 44 % frente al 84 % ([encuesta](../../evidence/insights/2026-12-12-0442-evaluacion-sin-evidencia-encuesta.md)). Hoy varias guardan fotos y notas «por si acaso», y casi la mitad de quienes tienen un reclamo se lo guarda (14 de 29).

## La apuesta

La primera es la que tumbaría el pedido. Ninguna está registrada todavía en el [overview](../../overview.md).

- [feature: registro-y-rectificacion] [value] Si cada mes se les invita a completar su reporte, las personas cuyo trabajo el jefe ve poco agregan lo que falta. Se cae si, en los dos primeros cierres, menos de la mitad de ellas agrega algún hecho.
- [feature: registro-y-rectificacion] [value] El registro del jefe, completado por la persona, recoge la mayor parte del aporte. Se cae si, en el ensayo, la mayor parte de lo que anota la persona sigue sin aparecer en el reporte.
- [feature: registro-y-rectificacion] [feasibility] El revisor puede resolver un caso sin que el jefe sepa quién lo pidió. Se cae si la comprobación lo revela en la mayoría de los casos.

También la toca la #5 del overview: el patrocinador seguirá financiando aunque el modelo no respalde aumentos hasta los 12 a 18 meses. Se cae si RR.HH. necesita usarlo para aumentos este mismo semestre. El primer acuerdo apunta en esa dirección, pero no dice desde cuándo.

## Qué sale en la fecha

### Incluido

| Pieza | Cómo funciona en la primera versión |
|---|---|
| **Registro del jefe** | Una vez al mes, hasta 5 aportes principales por persona: fecha, qué hizo y quién lo pidió. No es una lista de tareas diarias |
| **Aporte de la persona** | Antes de cerrar el reporte, todos reciben la invitación a completar lo que falta. Un solo formulario desde el celular, con las cuatro columnas de la hoja de aporte: fecha, qué hice, qué lo prueba y quién lo vio |
| **Dos destinos** | En el formulario, la persona elige: «mi jefe puede verlo» o «solo RR.HH. y el revisor» |
| **Reporte mensual** | Uno por persona, para ella y para RR.HH. El jefe ve lo que él registró y lo que la persona aceptó mostrarle |
| **Revisor imparcial** | Recibe los casos con código, sin nombre. Responde en 10 días hábiles: procede, falta información o no procede, siempre con el motivo |
| **Reglas escritas** | Aviso de datos personales, regla contra represalias, quién ve qué y para qué se usa |

Se arma con Microsoft 365 (Lists, Forms y Power Automate), que la empresa ya tiene. Falta que TI confirme los permisos y si el personal de campo tiene cuenta.

### Por qué cambia algo de la propuesta original

- **La persona completa su reporte, no solo reclama.** El jefe no puede registrar lo que no ve. Si para corregirlo hay que presentar un reclamo, muchos no lo harán. Una invitación mensual para todos lo vuelve parte del proceso.
- **El código se usa con el revisor.** Frente al jefe no protege, porque él conoce la equivalencia. Frente a un tercero, sí.
- **El jefe no recibe el reporte corregido si la persona no quiere.** Si lo recibiera, vería el cambio y sabría quién lo pidió. El costo es que el jefe sigue evaluando sin ese dato.

### Queda para después

- Usar los datos para aumentos, bonos o promociones (ver la primera decisión, abajo).
- Investigar favoritismo u hostigamiento. Va por una vía aparte, definida con Legal.
- Una aplicación propia, la conexión con Jira, GLPI o el WMS, y los tableros.
- Conteos, puntajes o comparaciones entre personas.
- Las demás áreas.

### Recursos (estimados, por confirmar con cada área)

| Quién | Para qué | Cuánto |
|---|---|---|
| Responsable del producto | Coordinar, armar plantillas, acompañar | Medio tiempo del 28 de diciembre al 22 de enero; luego 1 día por semana |
| TI | Lista, formulario, permisos y reporte | 5 a 8 días entre el 28 de diciembre y el 8 de enero |
| RR.HH. | Una persona responsable de reportes y casos | 2 días al mes |
| Revisor imparcial y un suplente | Resolver los casos | Con 30 a 35 personas, unos 10 casos si se repite la proporción de la encuesta (29 de 91 reclamaron o quisieron hacerlo); 1 a 2 horas cada uno |
| Líderes | Registrar cada mes | 3 minutos por persona: cerca de 1 hora con 18 personas |
| Legal | Opinión escrita y texto del aviso | 10 días hábiles |

No se prevé comprar licencias, pero TI tiene que confirmarlo. No hay presupuesto declarado.

### Cronograma

| Fechas | Qué pasa | Qué tiene que quedar listo |
|---|---|---|
| 21 o 22 de diciembre | Enviar por correo la consulta a Legal y las decisiones pendientes. Sin reuniones: es semana de cierre | Consulta enviada |
| **Lunes 28 de diciembre** | **Empieza la implementación:** reunión con el Gerente de RR.HH. (28 al 30) y TI comienza a armar la herramienta | Áreas, revisor y uso de los datos decididos antes del 31 |
| 4 al 8 de enero | TI termina la herramienta; Legal responde | **Control del 8 de enero:** opinión de Legal y revisor nombrado |
| 11 al 15 de enero | Ensayo: el líder y cada persona anotan la misma semana por separado, y se comparan las listas | Saber cuánto se le escapa al jefe |
| 18 al 22 de enero | Ajustes, aviso a los equipos y una hora con los líderes | Personas informadas antes de empezar |
| **Lunes 25 de enero** | **Las dos áreas empiezan a usarlo** | |
| 1 al 5 de marzo | Primer cierre; casos hasta el 19 de marzo | Primer reporte |
| 1 al 7 de abril | Segundo cierre; casos hasta el 21 de abril | Segundo reporte |
| **Viernes 23 de abril** | **Resultados a los directores** | Seguir, cambiar o parar |

**El 25 de enero no se mueve; se ajusta el alcance.** Si el 8 de enero falta algo:

- **La opinión de Legal:** el 25 empiezan la capacitación y la práctica con casos ficticios, y los datos reales entran cuando Legal responda. El jefe anota una vez al mes, así que el primer cierre se mantiene si la respuesta llega antes de que termine febrero. El ensayo también se hace con casos ficticios: prueba la herramienta, pero no dice cuánto se le escapa al jefe.
- **El revisor:** se nombra uno interino. Los casos llegan desde marzo, con el primer cierre.

Sin la opinión de Legal no se registran datos reales de nadie, ni en el ensayo.

**Lo que puede romper estas fechas:**

- **La consulta a Legal no puede esperar al 28.** Con 10 días hábiles, si sale el 21 o 22 de diciembre, la respuesta llega el 6 o 7 de enero. Si sale el 28, llega el 12 y ya no alcanza para el control.
- **La semana del 28 tiene cuatro días hábiles** y gente de vacaciones. Hay que confirmar antes que el Gerente de RR.HH. y TI estén.
- **Los resultados no se adelantan.** Siguen el 23 de abril, porque hacen falta dos meses completos de registro, febrero y marzo.

Áreas sugeridas: Mantenimiento de Sedes y Mesa de Ayuda, las dos que ya había propuesto RR.HH. y donde hay gente lejos de su jefe.

## Decisiones para empezar el 25 de enero (2026-12-21)

El usuario pidió avanzar dentro del plazo, sin alternativas que lo posterguen. Solo la fecha está decidida; las demás son propuestas que cierra cada responsable.

### Estratégicas

| Decisión | Quién la cierra | Hasta | Estado |
|---|---|---|---|
| **Fecha:** el 25 de enero queda fijo y se retira el 8 de febrero como alternativa | Usuario | 22 de diciembre | Decidida |
| **Áreas:** Mantenimiento de Sedes y Mesa de Ayuda | Gerente de RR.HH. | 30 de diciembre | Propuesta |
| **Aumentos y bonos:** los bonos, desde el segundo semestre; los aumentos, tras dos ciclos calibrados. Quita presión y reduce la resistencia | Gerente de RR.HH. | 30 de diciembre | Propuesta |
| **Hoja de aporte:** en esas dos áreas va solo el registro, y se vuelve a acordar la meta del 50 % | Usuario y Gerente de RR.HH. | 30 de diciembre | Propuesta |
| **Revisor:** alguien de Cumplimiento o Auditoría Interna. Si no hay titular, uno interino | Directorio | 8 de enero | Propuesta |

### Operativas

1. **Legal, 21 o 22 de diciembre:** enviar la consulta y pedir primero lo que condiciona el inicio: aviso o consentimiento, revisor, fotos de terceros, uso para aumentos, plazo de guardado y ensayo. Si el 30 no hay avance, el Directorio pide prioridad o se contrata a un abogado externo.
2. **TI y RR.HH., antes del 28 de diciembre:** confirmar quién estará esa semana, con un delegado que pueda decidir, y si el personal de campo tiene cuenta.
3. **Formulario, hasta el 8 de enero:** corregir lo que falló en la [prueba de la hoja](../constancia-propia/reviews/2026-12-21-0312-feedback.md). Una pregunta por pantalla en el celular, aceptar el mes si no se recuerda el día, confirmar la recepción y usar un enlace personal.
4. **Casos abiertos, antes de comunicar:** responder los tres pendientes de esa prueba, entre ellos una queja formal por una lista con nombres.
5. **Comunicación, del 18 al 22 de enero:** primero los jefes y después los equipos. Los del ensayo reciben su aviso antes del 11.

### Comunicación

- **Borradores:** [a los jefes de área](../../coms/2026-12-21-0430-jefes-de-area-registro-de-aportes.md) y [a los colaboradores](../../coms/2026-12-21-0430-colaboradores-registro-de-aportes.md). Dependen de lo que decidan RR.HH. y Legal, así que no se envían antes.
- **El motivo de la prioridad es reservado y no se escribe aquí.** Si preguntan «¿por qué ahora?»: «La empresa lo definió como prioridad. Los detalles de esa decisión son internos. Lo que sí puedo explicarle es cómo funciona y quién ve su información».
- **El uso de los datos no es reservado.** Si ese motivo implica otro uso, como una investigación o decisiones sobre puestos, el aviso debe decirlo.
- **Los tres casos de información mal enviada** no van en el comunicado masivo. Se tratan con las personas afectadas, según lo que indique Legal.
- **La objetividad y la equidad se presentan como lo que se busca,** porque la prueba todavía no las demuestra.

## Decisiones que faltan

1. **¿Desde cuándo se usa para aumentos?** (Gerente de RR.HH.) Recomendación: que RR.HH. decida los aumentos con reserva desde ya, pero que estos datos no cuenten hasta tener dos ciclos calibrados, como dice el plan. Los primeros reportes vendrán incompletos justo para la gente de campo. Además, si hay dinero de por medio desde el primer día, se registrará lo que conviene.
2. **¿Quién es el tercero imparcial?** (Gerente de RR.HH. y directores) Recomendación: alguien de Cumplimiento o de Auditoría Interna, con un suplente. No debería ser de RR.HH., que decide los aumentos, ni del área de la persona.
3. **¿Quién le explica el aumento a la persona?** (Gerente de RR.HH.) Si el jefe no conoce la decisión, no podrá responder.
4. **¿Qué pasa con la hoja de aporte?** (usuario y Gerente de RR.HH.) Las dos se contradicen: la [spec de la hoja](../constancia-propia/spec.md) promete que RR.HH. no la recibe y que no se registra nada durante el semestre. Recomendación: en estas dos áreas va solo esta versión, y la medida del mes 4 (50 % de retroalimentaciones con hoja) se vuelve a acordar.
5. **¿Qué áreas entran?** (Gerente de RR.HH.)

## Lo que Legal tiene que revisar

- **Los montos pueden ser reservados, los criterios no.** El empleador debe informar a los trabajadores la política salarial y los criterios de las evaluaciones que afecten su remuneración, aunque no los montos. No hacerlo es una infracción muy grave (artículo 10 del DS 002-98-TR y numeral 25.23 del DS 019-2006-TR, incorporados por el [DS 002-2018-TR](https://busquedas.elperuano.pe/normaslegales/aprueban-reglamento-de-la-ley-n-30709-ley-que-prohibe-la-d-decreto-supremo-n-002-2018-tr-1623699-7/), leído el 2026-12-20; no se revisó si hubo cambios posteriores).
- **Las licencias no pueden perjudicar un aumento.** Un reporte con meses vacíos por licencia o lactancia necesita una regla (artículo 10.2 del mismo reglamento).
- **El aviso de datos personales** (DS 016-2024-JUS): finalidad, plazo y quién accede, incluido el revisor.

Esto no es opinión legal. La consulta T3, sobre constancias de terceros, tampoco consta como enviada: pueden ir juntas.

## Cómo sabremos si funcionó

El 23 de abril, sobre los dos primeros cierres. Hoy no se mide nada de esto.

- **La gente completa:** al menos la mitad de quienes trabajan lejos de su jefe agrega un hecho o más.
- **El canal responde:** todos los casos tienen respuesta con motivo en 10 días hábiles.
- **Es seguro:** ningún caso reportado de represalia, y una pregunta anónima: «¿Pudo pedir una corrección sin temor?».
- **Es sostenible:** el líder no pasa de 1 hora al mes.

Si no se cumple la primera, no conviene ampliar a más áreas.

## Respuesta

Borrador para los directores. No se envía hasta cerrar las decisiones 1, 2 y 5.

> **Registro y rectificación de aportes: fecha y alcance de la primera versión**
>
> **Lo que entendimos.** Piden poner en marcha pronto un sistema que registre el aporte de cada colaborador, permita corregirlo y le dé a RR.HH. información objetiva.
>
> **El problema que resuelve.** Hoy se evalúa con lo que el jefe recuerda y alcanza a ver. Cuando el jefe ve poco del trabajo de una persona, dos de cada diez sienten reconocido su aporte; cuando lo ve casi todo, casi nueve de cada diez.
>
> **Cuándo empezamos.** La implementación empieza el lunes 28 de diciembre de 2026.
>
> **Lo que tendrán el lunes 25 de enero de 2027.** Una primera versión en uso en dos áreas, con las herramientas de Microsoft que ya tenemos:
> - un reporte mensual por persona, con lo que registra su jefe y lo que ella agrega;
> - un canal confidencial para pedir correcciones;
> - un revisor imparcial que responde en 10 días hábiles;
> - reglas escritas de confidencialidad y contra represalias.
>
> **Lo que viene después.** El uso para aumentos, más áreas y las automatizaciones, según los resultados.
>
> **Nuestra apuesta.** Que las personas completen su reporte cuando se les invita. Sin eso, el sistema solo mostraría lo que el jefe ya veía.
>
> **Cómo sabremos si funcionó.** El viernes 23 de abril les traemos los resultados de dos meses y una recomendación: seguir, cambiar o parar.
>
> **Lo que necesitamos de ustedes.** Antes del 8 de enero: nombrar al revisor imparcial, aunque sea interino, y tener la opinión de Legal. El 25 de enero se mantiene: si falta la opinión de Legal, ese día empezamos con capacitación y casos ficticios, y los datos reales entran cuando responda.

## Correos por enviar el 21 o 22 de diciembre

Borradores. Los envía el usuario.

### A Legal

> **Asunto:** Consulta: registro de aportes y hoja de aporte, respuesta hasta el jueves 7 de enero
>
> [Nombre]:
>
> Con RR.HH. vamos a implementar una primera versión de un registro de aportes en dos áreas, unas 30 a 35 personas. La implementación empieza el 28 de diciembre. Además, probamos una hoja de aporte en otras áreas y encontramos fallas de privacidad que tenemos que corregir. No registraremos datos de nadie sin su opinión. La necesitamos por escrito hasta el jueves 7 de enero.
>
> **1. Registro de aportes**
>
> **Qué se registra.** Cada mes, el jefe anota hasta 5 aportes por persona, y la persona puede agregar lo que falta, con fotos o capturas si quiere. Si pide una corrección, puede hacerlo sin que su jefe lo sepa.
>
> **Quién accede.** La persona, RR.HH. y su jefe, que solo ve lo que él anotó y lo que ella acepta mostrarle. Los casos los resuelve un revisor imparcial, que los recibe con código y sin nombre.
>
> **Para qué se usa.** Para sustentar la evaluación. Más adelante sustentará también aumentos y bonos; todavía no se decide desde cuándo.
>
> **Nuestras preguntas:**
> 1. ¿Basta un aviso al inicio, o hace falta el consentimiento de cada persona?
> 2. ¿El revisor puede ser alguien de otra área? ¿Qué tendría que firmar? ¿Cambia algo si es externo?
> 3. Para comprobar un hecho, ¿el revisor puede consultar a un tercero, como el administrador de una sede?
> 4. ¿Qué hacemos si una foto o captura muestra datos de clientes o de otras personas?
> 5. Si los datos se usan para aumentos o bonos, ¿qué debemos informar a los colaboradores, y cuándo? ¿Cómo tratamos los meses de licencia? Leímos el DS 002-2018-TR, pero no sabemos si tuvo cambios.
> 6. ¿Cuánto tiempo se guardan los datos?
> 7. Si un caso muestra indicios de hostigamiento o discriminación, ¿a qué canal debe pasar y qué pasa con la confidencialidad?
> 8. ¿Podemos hacer un ensayo con 5 o 6 personas del 11 al 15 de enero, con el mismo aviso?
>
> **2. Hoja de aporte**
>
> **Qué es.** Una página opcional que cada persona puede mandarle a su líder con lo que hizo en el semestre: fecha, qué hizo, qué lo prueba y quién lo vio. La probamos con tres equipos de otras áreas: invitamos a 21 personas y 16 la mandaron. [Fechas de la prueba: por confirmar.]
>
> **Quién accede.** La invitación prometía que solo el líder, por mensaje directo. RR.HH. no la recibe.
>
> **Para qué se usa.** Para que el líder y la persona conversen sobre el semestre. La nota ya estaba puesta y no cambia.
>
> **Qué datos recogimos para medir si funciona:**
> - Antes de invitar, el líder anotó hasta 5 hechos que recordaba de cada persona.
> - Una planilla con códigos, sin el contenido de las hojas: si la persona vio la invitación, cuántos hechos mandó y, si no la mandó, por qué.
> - Una encuesta a quien la mandó: qué tan satisfecho está con la hoja, y si la mandó por decisión propia o por insistencia de su líder.
>
> **Qué falló:**
> - **La información llegó a quien no debía en tres casos.** Una hoja se mandó al grupo del equipo, otra se vio en un celular compartido y en el tercero se envió un archivo equivocado.
> - **La encuesta que prometimos anónima no lo fue.** Cada respuesta lleva un código que se puede unir con el correo de la persona.
> - **No nos consta que ustedes aprobaran el aviso de datos personales antes de la invitación.**
>
> **Nuestras preguntas sobre la hoja** (las preguntas 4 y 6 de arriba también valen para ella):
>
> 9. ¿Podemos seguir usando los datos que ya recogimos? ¿Qué tenemos que corregir o eliminar?
> 10. ¿Qué debemos informar, y a quién, por los tres casos y por la encuesta?
> 11. Para volver a invitar, ¿basta el aviso de abajo, o hace falta el consentimiento de cada persona?
> 12. ¿Hay que informarle a la persona que su líder anotó antes lo que recuerda de su trabajo? ¿Esa lista la puede guardar el equipo de producto, o debe quedarse con el líder?
> 13. Los resultados se leen sobre un grupo pequeño, de 16 personas, y alguien podría deducir quién respondió. ¿Qué condiciones tiene que cumplir una encuesta para que podamos llamarla anónima?
> 14. Hacia junio, el líder podría copiar un hecho de una hoja nueva en la evaluación, que sí llega a RR.HH. ¿Basta con un aviso nuevo en ese momento?
>
> Abajo van los borradores de los dos avisos para que los corrija.
>
> Gracias,
> [Firma]

**Borrador del aviso del registro** (Legal lo corrige; los corchetes dependen de su respuesta y de RR.HH.):

> Desde el [fecha], su área participa en una primera versión del registro de aportes.
>
> - **Qué se registra:** hasta 5 aportes suyos por mes que anota su jefe, y lo que usted quiera agregar.
> - **Para qué:** para sustentar su evaluación con hechos. [Uso para aumentos y bonos: por definir.]
> - **Quién lo ve:** usted y RR.HH. Su jefe ve lo que él anotó y lo que usted acepte mostrarle. Si pide una corrección, la resuelve un revisor imparcial que no recibe su nombre.
> - **Lo que no podemos asegurar:** por el tipo de trabajo, alguien podría deducir de quién se trata.
> - **Agregar información es opcional.** No hacerlo no lo perjudica. Nadie puede tomar represalias por pedir una corrección; si pasa, avise a [canal].
> - **No suba** datos de clientes ni fotos de otras personas.
> - **Cuánto se guarda:** [plazo]. Puede pedir ver, corregir o eliminar sus datos en [contacto].

**Borrador del aviso de la hoja de aporte** (va dentro de la [invitación](../constancia-propia/spec.md); mismos corchetes):

> Su líder lo invita a contarle, en una hoja de una página, lo que usted hizo en el semestre.
>
> - **Es opcional.** Usted decide si la manda y qué pone. No mandarla no lo perjudica.
> - **Para qué:** para conversar con su líder. La nota de este semestre ya está puesta y no cambia.
> - **Quién la ve:** solo su líder. Mándesela por mensaje directo, no al grupo. RR.HH. no la recibe. [Por confirmar con RR.HH.: copia al legajo.]
> - **Cómo sabremos si sirve:** contamos cuántas personas la mandan y cuántos hechos trae cada hoja, con códigos, sin nombres ni contenido. [Antes de invitarlo, su líder anotó hasta 5 hechos que recuerda de su trabajo.] Si la manda, le haremos dos preguntas anónimas. [Mantener «anónimas» solo si la encuesta cumple lo que responda Legal a la pregunta 13.] Si no la manda, le preguntaremos el motivo; responder es opcional.
> - **Lo que no podemos asegurar:** los equipos son pequeños, y alguien podría deducir de quién es una respuesta.
> - **No incluya** datos de clientes ni fotos de otras personas.
> - **Cuánto se guarda:** [plazo]. Puede pedir ver, corregir o eliminar sus datos en [contacto].

### Al Gerente de RR.HH.

> **Asunto:** Cinco decisiones para empezar el 28 de diciembre
>
> [Nombre]:
>
> La implementación empieza el lunes 28 de diciembre, y las dos áreas usarían el sistema desde el 25 de enero. Para llegar necesitamos cerrar cinco puntos antes del 31. ¿Podemos vernos 45 minutos entre el 28 y el 30?
>
> 1. **Desde cuándo cuentan los datos para aumentos.** Proponemos que RR.HH. decida los aumentos con reserva desde ya, pero sin usar estos datos hasta tener dos ciclos calibrados. Los primeros reportes vendrán incompletos, sobre todo los de la gente de campo.
> 2. **Quién es el revisor imparcial.** Proponemos a alguien de Cumplimiento o de Auditoría Interna, con un suplente. Hay que nombrarlo antes del 8 de enero.
> 3. **Quién le explica el aumento a la persona,** si su jefe no conoce la decisión.
> 4. **Qué áreas entran.** Proponemos Mantenimiento de Sedes y Mesa de Ayuda.
> 5. **Qué pasa con la hoja de aporte y la meta del 50 %.** En la hoja, RR.HH. no ve el contenido; en este sistema, sí. Proponemos que en esas dos áreas vaya solo el sistema y que acordemos de nuevo la medida del mes 4.
>
> También necesitamos el nombre de quien llevará esto en su equipo, unos 2 días al mes.
>
> La consulta a Legal sale en paralelo. El 25 de enero se mantiene: si falta su opinión, ese día empezamos con capacitación y casos ficticios, y los datos reales entran cuando responda. Si falta el revisor, pedimos uno interino.
>
> Gracias,
> [Firma]

## Qué pasó

