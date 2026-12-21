# Plan de exposición: Hoja de aporte
created: 2026-12-21 00:21

Spec: [spec.md](spec.md) · Mecanismo: incremental

## Hipótesis

> Creemos que los colaboradores cuyo trabajo el jefe ve poco mandarán a su líder, antes de la conversación, una hoja con hechos con fecha de su semestre, si el proceso los invita, porque ya guardan esa constancia y hoy solo les sirve para defenderse.

El nivel 1 la prueba con la nota cerrada, y el nivel 3 la repite con la nota abierta, que es la versión de la spec. Los niveles 2 y 3 prueban además lo que la spec promete y la hipótesis no dice: que la hoja cambia la conversación y la nota.

## Creencias, en orden

Los números son los del [overview](../../overview.md).

1. **La mandan.** Las personas cuyo trabajo su líder ve poco, si se las invita, le mandan hechos con fecha que él no conocía (#7). Si falla, no hay nada que responder.
2. **Sirve para responder.** Con la hoja a la vista, los líderes contestan con hechos lo que hoy contestan con una apreciación general (#11, sustentar). Si falla, nadie tiene motivo para armar otra hoja.
3. **Sirve para calificar.** Con la hoja antes de la nota, los líderes ponen otra nota o la apoyan en hechos que no tenían (#11, calificar).

Los umbrales del nivel 1 salen de la spec. Los de los niveles 2 y 3 se fijaron en este plan.

## Nivel 1. «Mi hoja llega a mi líder»

- **Qué se ve:** la invitación para WhatsApp y correo, la plantilla de una página, un recordatorio y el envío directo al líder. La invitación aclara que la nota de este semestre ya está puesta.
- **Sigue oculto:** el uso en la evaluación, el reporte a RR.HH. y la meta del 50 %, que tampoco se les menciona a los líderes.
- **Creencia:** la 1.
- **Audiencia:** los equipos completos de 2 o 3 líderes con gente en otra sede o en campo, en áreas sin el [MVP de registro y rectificación](../registro-y-rectificacion/request.md). Se invita a todos, pero el resultado se lee sobre quienes trabajan lejos de su líder: al menos 12 personas.
- **Duración:** 2 semanas, del 11 al 22 de enero de 2027, con entrega el 20.
- **Validación:** antes de invitar, cada líder anota hasta 5 hechos que recuerda de cada persona.
  - **Se avanza si** al menos la mitad manda una hoja con 3 o más hechos con fecha, y al menos la mitad de esas hojas trae algo que el líder no había anotado.
  - **Se detiene si** menos de la mitad manda una hoja con 3 o más hechos con fecha. Hay dos excepciones: si el motivo principal es «la nota ya estaba puesta», se vuelve a probar en el nivel 3; y si menos del 90 % vio la invitación, pero la mandó al menos la mitad de quienes la vieron, se repite la invitación.
  - **Se repite si** la mandan pero no trae nada nuevo; la plantilla pasa a pedir solo lo que el líder no vio. Con menos de 10 personas lejos no se concluye, y se suma un equipo.
  - Quien mandó su hoja recibe respuesta aunque el plan se detenga.

## Nivel 2. «Cada hecho tiene respuesta»

- **Qué se ve:** todo lo anterior, más la conversación hecho por hecho, con una guía de una página para el líder. También la marca «con hoja / sin hoja» y el primer reporte por área a RR.HH.
- **Sigue oculto:** copiar hechos en la evaluación. El líder dice que esta nota ya no cambia.
- **Creencia:** la 2.
- **Audiencia:** los mismos equipos completos. Quien no mandó hoja conversa igual, y el resultado se lee sobre quienes la mandaron.
- **Duración:** 2 semanas de conversaciones, del 25 de enero al 5 de febrero de 2027, y una más para preguntar.
- **Validación:** alguien que no es el líder pregunta «¿Su líder le respondió lo que usted puso en su hoja?» y pide un ejemplo. Hoy, ninguno de los 15 que reclamaron recibió hechos.
  - **Se avanza si** al menos 3 de cada 4 dicen que les respondió todo o casi todo y cuentan una respuesta concreta.
  - **Se detiene si** lo dice menos de la mitad.
  - **Entre ambos,** se corrige la guía y se repite en la siguiente retroalimentación.

## Nivel 3. «La hoja llega antes de la nota»

- **Qué se ve:** todo lo anterior, con una hoja nueva que se pide antes de que abra el sistema. La invitación avisa que un hecho puede usarse como ejemplo y llegar a RR.HH., y el líder ya puede copiarlo.
- **Sigue fuera:** adjuntar la hoja completa, la copia al legajo y contar hechos por persona.
- **Creencia:** la 3.
- **Audiencia:** los mismos equipos completos. Se lee sobre quienes trabajan lejos de su líder y mandaron hoja.
- **Duración:** 3 semanas, en la primera evaluación con la nota abierta. La fecha la da RR.HH.; si solo hay evaluación semestral, se estima hacia junio de 2027.
- **Validación:** antes de leer las hojas, el líder vuelve a anotar los hechos que recuerda y la nota que pondría.
  - **Se avanza si** en al menos la mitad de esas evaluaciones cambia la nota o usa un hecho que no había anotado, y al menos la mitad de quienes trabajan lejos sigue mandando 3 o más hechos con el aviso nuevo.
  - **Se detiene si** eso pasa en menos de una cuarta parte, o si la manda menos de la mitad. En el segundo caso, lo más probable es que el problema sea el aviso.
  - **Entre ambos,** se corrige la guía y se repite antes de ampliar.

## Mecanismo: incremental

Encaja bien: no hay software y cada nivel llega a equipos completos. Tiene dos límites:

- **Lo que se promete no se puede retirar.** Cada hoja se usa solo bajo el aviso con el que se pidió: las de enero no se copian en ninguna evaluación.
- **El nivel 3 depende del calendario de RR.HH.,** no de tener listo el material.

## Validaciones en paralelo

**Antes del nivel 1**

- **Aviso de Legal:** sin su aprobación no sale la invitación. El [correo a Legal](../registro-y-rectificacion/request.md) previsto para el 21 o 22 de diciembre ya incluye la hoja, los datos de su [medición](metrics.md) y un borrador del aviso. Si sale en esas fechas, la respuesta llegaría hacia el 7 de enero.
- **Copia al legajo (#8):** si es condición del Gerente de RR.HH., cambia lo que promete la invitación.
- **Llenado en el celular (#15):** 5 personas que solo usan celular la llenan sin ayuda. Si 2 o más la necesitan, se simplifica.

**Durante los niveles**

- **Presión por la meta (#13):** una pregunta anónima a quienes la mandaron: ¿fue decisión suya o insistencia de su líder?
- **Brecha (#12):** comparar cuántos la mandan entre quienes trabajan lejos y quienes trabajan a la vista.
- **Tiempo del líder (#3):** anotar los minutos que toma leer y conversar.

**Antes del nivel 3**

- **Calendario (#14):** RR.HH. confirma que la invitación puede salir antes de que abra el sistema.
- **Calibración:** acordar qué dice el líder si la calibración cambia una nota que él ya sustentó.

## Preguntas abiertas

1. **¿En qué áreas va?** El MVP empieza el 25 de enero en Mantenimiento de Sedes y Mesa de Ayuda, y ahí RR.HH. sí ve el contenido; la hoja promete lo contrario. Se proponen Operaciones de Campo, Seguridad Patrimonial y Distribución Regional: 15 de sus 21 respuestas en la [encuesta](../../evidence/surveys/respuestas_encuesta.xlsx) dicen que el jefe ve poco o casi nada. Son pocas respuestas por área. Si RR.HH. no acepta otras áreas, conviene esperar a los resultados del MVP, el 23 de abril.
2. **¿Quién lo conduce en enero?** El responsable del producto está a medio tiempo en el MVP hasta el 22 de enero, justo durante el nivel 1.
3. **¿Cuándo empezó el piloto?** No consta, y de eso depende qué conversaciones entran en el mes 4. Es probable que ese número solo cuente conversaciones con la nota ya puesta.
4. **¿Qué medida va al comité?** Hoy hay dos: el 50 % con hoja y los reportes del MVP.
