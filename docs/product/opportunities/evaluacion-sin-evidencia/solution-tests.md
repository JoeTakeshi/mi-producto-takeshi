---
created: 2026-12-13 10:27
opportunity: evaluacion-sin-evidencia
solutions: docs/product/opportunities/evaluacion-sin-evidencia/solutions.md
status: designed
---

# Pruebas de solución para: Evaluación sin evidencia del aporte

## Por qué probar

En prueba están A2 `constancia-propia` y A3 `testimonio-de-terceros`. La evidencia muestra el dolor, pero nadie ha reaccionado a ninguna de las dos soluciones: nadie llevó una hoja de aporte a una retroalimentación, y ningún tercero dejó una constancia con fecha porque un mecanismo se la pidiera. Cada alternativa depende además de alguien de fuera del equipo, el patrocinador en A2 y Legal en A3. Esa condición se prueba primero porque es más barata y puede descartar la alternativa por sí sola.

Orden: T1 y T3 corren esta semana, en paralelo. T2 arranca solo si T1 pasa, y T4 solo si T3 pasa. Si los datos agregados de RR.HH. tumban la #2, se detienen todas. A los líderes se los recluta a través del patrocinador o de RR.HH.: quienes dejaron su contacto en la encuesta aceptaron una entrevista, no una prueba.

## T1. constancia-propia: conversación con el patrocinador sobre la medida de adopción

- **Estado de la prueba:** analyzed
- **Diseñada:** 2026-12-13
- **Creencia en prueba:** #8 [feature: constancia-propia] [viability] “El patrocinador acepta medir la adopción como la parte de las retroalimentaciones que se hacen con una hoja de aporte, en lugar de «más del 80 % de adopción del registro y consolidados validados». Se cae si el patrocinador mantiene el consolidado como condición para seguir financiando.”
- **Riesgo:** [viability]
- **Tipo de prueba:** buyer-conversation
- **Qué hacemos:**
  1. Agendar 30 minutos con el Gerente de RR.HH. esta semana. Puede ser el mismo espacio de la conversación sobre el resultado que está en la agenda de investigación, pero lo de esta prueba se anota aparte.
  2. Presentar A2 en una página: qué es, lo que deliberadamente no hace (RR.HH. no ve el contenido de las hojas, no hay consolidado ni conteo de registros) y por qué no lo hace.
  3. Proponer la medida del mes 4 tal como quedaría escrita en el plan: «parte de las retroalimentaciones del piloto que se hacen con una hoja de aporte».
  4. Pedir el compromiso: que confirme la medida por correo, como quedaría ante el comité, o que diga qué condición pone.
  5. Si acepta, pedir su visto bueno para correr T2 en las retroalimentaciones de diciembre, y que proponga 2 o 3 líderes para T2 y uno para T4 con gente en otra sede o en campo. Este paso no forma parte de la señal.
- **Con quién:** el Gerente de RR.HH., que decide si se sigue financiando. Una persona; conduce quien lleva la iniciativa.
- **Material necesario:** una página para la conversación con cinco cosas: A2 en tres líneas, lo que deliberadamente no hace, la medida propuesta redactada como quedaría en el plan, la evidencia que la motiva marcada como simulada (5 de 6 registros que otros revisan se llenan con una parte elegida) y la pregunta de compromiso. También una hoja de captura con su respuesta literal, la condición que ponga, si confirmó por escrito y la fecha. Queda fuera a propósito: pantallas, costos, cronograma, A3 (tiene su propia ruta) y cualquier promesa sobre la rotación.
- **Material:** [materials/t1-constancia-propia/](materials/t1-constancia-propia/): la [página para la conversación](materials/t1-constancia-propia/pagina-conversacion.md), la [guía de quien conduce](materials/t1-constancia-propia/guia-conversacion.md), la [hoja de captura](materials/t1-constancia-propia/hoja-captura.md), la [invitación](materials/t1-constancia-propia/invitacion.md) y el [correo de confirmación](materials/t1-constancia-propia/correo-confirmacion.md).
- **Duración:** 30 minutos de conversación y hasta 5 días hábiles para la confirmación escrita.
- **Señal y umbral:** el compromiso explícito del patrocinador sobre la medida del mes 4. Pasa si acepta la medida propuesta y la confirma por correo dentro del plazo. Falla si mantiene como condición para seguir financiando un consolidado de lo registrado. Un «me parece bien» sin confirmación escrita no es compromiso: en ese caso la prueba es `inconclusive` y T2 no arranca.
- **Regla de decisión:** continue si la confirma por escrito: arranca T2. · change si acepta solo con una condición que toca el contenido de las hojas (por ejemplo, que una copia llegue a RR.HH. con el consentimiento del colaborador): A2 cambia de versión y T2 vuelve a diseño con esa condición antes de correr. · discard si mantiene el consolidado como condición: A2 sale, vuelven A4 o A5 según el archivo de soluciones y T2 no corre.
- **Procedencia esperada:** real
- **Siguiente paso si pasa:** T2.

## T2. constancia-propia: hoja de aporte en la retroalimentación de diciembre

> **Reemplazada el 2026-12-21 por el nivel 1 del [plan de exposición](../../features/constancia-propia/exposure-plan.md).** No se corre por separado. El diseño queda como referencia; ver el resultado de T2.

- **Estado de la prueba:** designed
- **Diseñada:** 2026-12-13
- **Creencia en prueba:** #7 [feature: constancia-propia] [value] “Si el proceso los invita, los colaboradores cuyo trabajo el jefe ve poco llevan a la conversación de retroalimentación una constancia con fecha de su aporte del semestre, aunque hoy les dé vergüenza «venderse». Se cae si la mayoría de los invitados no la lleva, o si lleva solo lo que el líder ya conocía.”
- **Riesgo:** [value]
- **Tipo de prueba:** concierge
- **Qué hacemos:**
  1. Arranca solo si T1 pasa. Si T1 no tiene respuesta antes de las retroalimentaciones de diciembre, la prueba pasa a una conversación dedicada en enero sobre el semestre cerrado, con el mismo diseño.
  2. Se hace con 2 o 3 líderes del segmento, propuestos por el patrocinador en T1, cuyos equipos tengan gente en otra sede o en campo.
  3. Antes de invitar a nadie, cada líder escribe para cada persona del equipo hasta 5 hechos del semestre que recuerda de su aporte (la lista previa, unos 3 minutos por persona). La guarda el equipo de producto.
  4. Al menos 5 días hábiles antes de las conversaciones, el líder manda a todo su equipo la invitación con la plantilla, por el canal que ya usa (WhatsApp o correo). La invitación dice que la hoja es opcional, que la persona decide qué pone y que no va a RR.HH. El líder manda un solo recordatorio, 2 días antes.
  5. El equipo de producto no ayuda a llenar la hoja ni la comenta: hace a mano lo que haría el proceso (la invitación, el recordatorio, la captura), nada más.
  6. Después de cada conversación, el líder llena la hoja de captura con el equipo de producto: si la persona llevó la hoja, cuántos hechos con fecha tenía, cuántos no estaban en su lista previa, de qué tipo era cada uno, y si la nota ya estaba puesta en el sistema.
  7. Dentro de la semana siguiente, alguien del equipo de producto, no el líder, les pregunta a quienes no la llevaron por qué no, con opciones cerradas y un campo abierto.
- **Con quién:** la invitación llega a todo el equipo de cada líder, porque el proceso no puede invitar solo a algunos. La prueba se lee sobre quienes trabajan lejos de su vista (otra sede o campo, la aproximación de la #2): al menos 12 entre los 2 o 3 equipos. Con menos de 10, el resultado es `inconclusive`. Quienes trabajan a la vista del líder se anotan como contraste, pero no deciden.
- **Material necesario:**
  - La invitación y el recordatorio del líder, en versión para WhatsApp y para correo.
  - Una plantilla de una página con cuatro columnas: fecha, qué hice, qué lo prueba (foto, captura, correo) y quién lo vio. Lleva tres preguntas guía: a quién ayudé o enseñé, qué evité que fallara y qué hice fuera de la sede o del horario. Se puede llenar a mano y mandar en foto, o en el celular (Julio no usa computadora).
  - El formato de la lista previa del líder: por persona, hasta 5 hechos.
  - La hoja de captura, con códigos y sin nombres ni contenido de los hechos (la clave de códigos la guarda el líder). Por persona: dónde trabaja, si llevó la hoja, cuántos hechos con fecha, cuántos no estaban en la lista previa, el tipo de cada hecho, si la nota ya estaba puesta y el motivo si no la llevó. Los motivos cerrados son «la nota ya estaba puesta», «me da vergüenza, parece que me vendo», «temo que me perjudique», «no tuve tiempo», «no supe qué poner» y «no me pareció útil».
  - Queda fuera a propósito: software, carpetas compartidas, ejemplos llenados con hechos reales, cualquier promesa de cambiar la nota, ayuda para redactar y cualquier cosa que llegue a RR.HH.
- **Material:** pendiente; lo agrega /build-solution-test.
- **Duración:** hasta 3 semanas desde la invitación hasta la última conversación, más una semana para los motivos.
- **Señal y umbral:** dos líneas, medidas solo sobre quienes trabajan lejos de la vista del líder. Para pasar se cumplen las dos.
  - **La llevan:** al menos la mitad (6 de 12, o la misma proporción) llega a la conversación con una hoja que tiene al menos 3 hechos con fecha.
  - **Trae algo nuevo:** en al menos la mitad de las hojas llevadas, al menos un hecho no estaba en la lista previa del líder.
- **Regla de decisión:** continue si se cumplen las dos líneas. · change en dos casos. Si la llevan pero no trae algo nuevo, la plantilla pasa a pedir solo lo que el líder no vio y se prueba de nuevo. Si la lleva menos de la mitad y el motivo más frecuente entre quienes no la llevaron es «la nota ya estaba puesta», se repite antes de la nota, en el siguiente corte. · discard si la lleva menos de la mitad por cualquier otro motivo.
- **Procedencia esperada:** real
- **Siguiente paso si pasa:** la misma prueba antes de la nota, en el siguiente corte de evaluación y con más líderes. Ese paso suma la creencia #11, «Con la hoja en la mano, el líder cambia su calificación o la sustenta con hechos que antes no tenía». El contraste anotado aquí alimenta la #12, la de la brecha. Las dos se registraron el 2026-12-20. La evaluación en sombra del primer semestre es el paso grande.

## T3. testimonio-de-terceros: consulta a Legal

- **Estado de la prueba:** designed
- **Diseñada:** 2026-12-13
- **Creencia en prueba:** #10 [feature: testimonio-de-terceros] [feasibility] “Legal permite que un tercero deje constancias sobre el trabajo de una persona que alimenten su evaluación, con el aviso que exige el DS 016-2024-JUS. Se cae si Legal lo prohíbe o lo condiciona a un consentimiento que impide recogerlas en el momento.”
- **Riesgo:** [feasibility]
- **Tipo de prueba:** legal-review
- **Qué hacemos:**
  1. Enviar al área legal un caso de una página y pedir una respuesta escrita a dos preguntas.
  2. Pregunta 1, sobre el mecanismo: un tercero sin rol en la evaluación deja una constancia (quién, qué, cuándo) sobre el trabajo de una persona, que llega solo a su líder y se usa en la evaluación y en la retroalimentación. ¿Está permitido? ¿Con qué aviso, quién lo da y cuándo: una vez al inicio o en cada constancia? ¿La persona tiene que poder ver lo que escribieron sobre ella? ¿Cuánto tiempo se guarda?
  3. Pregunta 2, sobre la prueba T4: dos semanas en un área, con el equipo de producto leyendo y codificando las constancias. ¿Qué condiciones pone?
  4. Reunión de 30 minutos solo si Legal la pide.
- **Con quién:** el área legal, que es dueña del juicio y firma la opinión. La consulta la envía quien lleva la iniciativa.
- **Material necesario:** el caso en una página: qué se recoge, quién escribe, sobre quién, a quién llega, para qué se usa, cuánto se guarda y qué ve la persona, más un borrador del aviso. Las dos preguntas, con opciones de respuesta: permitido con aviso general, permitido con consentimiento previo de la persona en cada constancia, no permitido u otra condición. Queda fuera a propósito: el diseño del formulario, nombres de áreas o de personas, y A2, que es la constancia del propio colaborador y no está en consulta.
- **Material:** pendiente; lo agrega /build-solution-test.
- **Duración:** hasta 10 días hábiles para la respuesta escrita.
- **Señal y umbral:** la respuesta escrita de Legal. Pasa si permite el mecanismo con un aviso que se da una vez al inicio, al equipo y a los terceros, sin consentimiento previo por constancia. Falla si lo prohíbe o si exige el consentimiento de la persona antes de cada constancia. Sin respuesta escrita en el plazo, la prueba es `inconclusive` y T4 no arranca. Las condiciones que Legal ponga para T4 se aplican a T4 antes de correr; si impiden que el equipo lea las constancias, T4 vuelve a diseño.
- **Regla de decisión:** continue si pasa: arranca T4. · change si lo permite con condiciones que no impiden recogerlas en el momento pero cambian el mecanismo (por ejemplo, la persona ve cada constancia que dejan sobre ella, o solo valen constancias con nombre): A3 sigue en esa versión y T4 vuelve a diseño con la condición antes de correr. · discard si falla: A3 sale y vuelve A4 `ritual-trimestral`, según el archivo de soluciones.
- **Procedencia esperada:** real
- **Siguiente paso si pasa:** T4.

## T4. testimonio-de-terceros: dos semanas de constancias de terceros en un área

- **Estado de la prueba:** designed
- **Diseñada:** 2026-12-13
- **Creencia en prueba:** #9 [feature: testimonio-de-terceros] [value] “Quienes ven el trabajo sin evaluarlo (el compañero ayudado, el administrador de sede, la coordinadora) dejan durante el semestre constancias concretas y con fecha, repartidas entre las personas del equipo y no solo sobre las más cercanas. Se cae si, en un mes de prueba en dos áreas, las constancias son pocas, genéricas o se concentran en unas pocas personas.”
- **Riesgo:** [value]
- **Tipo de prueba:** concierge
- **Qué hacemos:**
  1. Arranca solo si T3 pasa, con las condiciones que Legal ponga.
  2. Se hace en un área del segmento con gente en otra sede o en campo (por ejemplo, Mantenimiento de Sedes, o Mesa de Ayuda con sedes en provincia), con un líder que acepte, propuesto por el patrocinador.
  3. Con el líder, listar a los terceros que ven el trabajo sin evaluarlo: administradores de sede, coordinadoras, encargados de turno y compañeros de otras áreas a los que el equipo atiende.
  4. Dar el aviso que pida Legal, al equipo y a los terceros, antes de empezar.
  5. El líder manda a los terceros la invitación con el enlace, por el canal que ya usan. Durante dos semanas, el líder manda un recordatorio por semana, en un día fijo. Nadie pide constancias de ninguna otra forma.
  6. Las constancias llegan solo al líder y al equipo de producto; nadie más del equipo las ve.
  7. Al cierre, el equipo de producto codifica cada constancia con la regla fijada antes. Es **concreta** si nombra a una persona del equipo, un hecho específico y un día o una fecha. Si no, es **genérica** («siempre ayuda», «es muy responsable»).
- **Con quién:** un área de 12 a 20 personas en la que al menos un tercio trabaja en otra sede o en campo, y los 10 a 15 terceros que se identifiquen con el líder.
- **Material necesario:**
  - Un formulario de cuatro campos que se abra en el celular sin cuenta de Microsoft 365 (los terceros de campo pueden no tenerla): sobre quién (lista del equipo), qué hizo (texto corto), cuándo (fecha) y quién lo deja (nombre y rol).
  - La invitación y el recordatorio del líder, y el texto del aviso que pida Legal.
  - La regla de codificación.
  - Una hoja de captura con códigos en lugar de nombres. Por constancia: sobre quién, si es concreta o genérica, el tipo (ayuda, enseñanza, prevención, cobertura u otro), el día y el rol de quien la deja. Por persona del equipo: cuántas constancias concretas tiene y si trabaja lejos de la vista del líder.
  - Queda fuera a propósito: una publicación en Teams o cualquier vista para el equipo (A3 no es visible para el resto), puntajes, ranking o conteos visibles, campos de calificación, y pedirle al líder que valore las constancias, que es otra creencia.
- **Material:** pendiente; lo agrega /build-solution-test.
- **Duración:** 2 semanas (10 días hábiles) desde la invitación, y 2 días para codificar.
- **Señal y umbral:** se cumplen las tres.
  - **No son pocas:** al menos una constancia concreta por cada dos personas del equipo (8 con 16 personas). Una constancia por persona por trimestre es lo mínimo para que el líder llegue a la evaluación con algo de cada uno; con unas 15 personas, en régimen, son unas 2 o 3 cada dos semanas. Se pide el triple porque estas dos semanas tienen la novedad y un recordatorio a favor.
  - **Son concretas:** al menos el 70 % de todas las constancias.
  - **Están repartidas:** las concretas nombran al menos a un tercio de las personas del equipo, y ninguna persona concentra más del 30 % de ellas.
- **Regla de decisión:** continue si se cumplen las tres. · change si alcanza la cantidad pero fallan la concreción o el reparto. Si fallan por genéricas, el formulario exige un hecho y una fecha. Si están concentradas, la invitación nombra a todo el equipo. Con el cambio, se prueba de nuevo. · discard si no alcanza la cantidad de constancias concretas, aun con la novedad y el recordatorio.
- **Procedencia esperada:** real
- **Siguiente paso si pasa:** el mes en dos áreas, tal como está registrada la #9 (un área de campo y una de sede), con los mismos umbrales en proporción. Después, probar la creencia todavía sin registrar «El líder usa las constancias en la evaluación y en la retroalimentación».

## Resultados

### T1. constancia-propia: conversación con el patrocinador · `inconclusive` · `real` (declarada por el usuario)

- **Procedencia:** `real`, por decisión del usuario del 2026-12-20 (ver `docs/product/corrections.md`). Antes figuraba como `synthetic`. Quedan dos datos de la hoja de captura que no cuadran y que hay que aclarar: los participantes figuran en Distribuidora Norandina S.A., no en Grupo ABC, y la respuesta escrita tiene fecha 2026-12-22, posterior al día en que se tomó esta decisión.
- **Con quién:** el Gerente de RR.HH. (P01) y la Jefa de Desarrollo Organizacional (P02), que le reporta y llegó sin invitación. La conversación duró 19 minutos, dentro del espacio de la conversación sobre el resultado. La confirmación escrita llegó el último día del plazo.
- **Lo observado:**
  - En la reunión, P01 aceptó «en principio» y pidió el texto por escrito. Puso una condición que la regla no prevé: «Que tenga una meta, algo que yo pueda mostrar». Sobre el consolidado dijo «Condición, condición, no. Pero algo tengo que llevar», y contó que lo había pedido el comité.
  - Por escrito confirmó un texto con cambios: la medida propuesta «con meta referencial de 50 %, reportada por cada líder a RR.HH. por área». El adjunto lo editó P02.
  - P02 propuso que una copia de la hoja llegue a RR.HH., con el consentimiento del colaborador, «para el legajo». P01 respondió «eso lo vemos».
- **Resultado:** `inconclusive`. No es `failed`: P01 dijo que el consolidado no es condición, y el texto confirmado no lo incluye. Tampoco es `passed`, por dos razones. P01 confirmó una medida con cambios, no la propuesta. Y la prueba no corrió como se diseñó en tres puntos que tocan la señal:
  1. Quien condujo propuso la meta del 50 %, aunque la guía dice que no se propone una meta numérica. Ese número quedó en el texto confirmado.
  2. Se mandó un recordatorio que el diseño excluye. La confirmación llegó al día siguiente, el último del plazo.
  3. La copia de la hoja al legajo es el caso `change` de la regla, y nadie le preguntó a P01 si era condición. Su respuesta remite a «los ajustes que vi con Carla», y no consta qué más trae la versión 2.

  Hubo dos desviaciones más que no cambian la lectura: el bloque duró 19 de los 30 minutos, y la evidencia se mostró en pantalla sin decir en voz alta que es simulada.
- **Decisión (2026-12-20, del usuario):** `continue`, aunque la regla escrita antes de la prueba no lo daba con un resultado `inconclusive`. Se aceptan los dos cambios del patrocinador y T1 no se repite. La medida del mes 4 queda así: «parte de las retroalimentaciones del piloto que se hacen con una hoja de aporte, con meta referencial de 50 %, reportada por cada líder a RR.HH. por área». La #8 no se marca `confirmed`, porque el resultado sigue siendo `inconclusive` y falta saber si la copia al legajo es condición.

### T2. constancia-propia: hoja de aporte en la retroalimentación · `not run`

**Reemplazada el 2026-12-21 (decisión del usuario).** La #7 se prueba en el nivel 1 del [plan de exposición](../../features/constancia-propia/exposure-plan.md), con los mismos umbrales. Cambian dos cosas: usa la invitación y la plantilla de la spec, y va en áreas distintas de Mantenimiento de Sedes y Mesa de Ayuda, donde empieza el MVP de registro y rectificación. Los dos líderes propuestos en T1 ya no aplican. La lista previa, la hoja de captura y los motivos cerrados de T2 siguen sirviendo.

Lo que sigue es el estado anterior a esa decisión.

Habilitada el 2026-12-20 por la decisión sobre T1; todavía no corre. P01 dio el visto bueno, pero «no la semana del 21, hay cierre», así que pasa a enero sobre el semestre cerrado, como prevé el paso 1. Propuso dos líderes (Mantenimiento de Sedes y Mesa de Ayuda) con unas 13 personas lejos de su vista, apenas por encima de las 12 que pide la prueba. Falta confirmarlos.

Antes de correr:

1. Saber si la copia de la hoja al legajo es condición. La invitación de T2 promete que la hoja no va a RR.HH.
2. Revisar la señal con la meta en cuenta: al líder ahora le conviene que su equipo lleve la hoja, y la señal supone una invitación sin presión.
3. Construir el material.

La meta del 50 % no es el umbral de T2. La meta cuenta todas las retroalimentaciones del piloto; T2 se lee solo sobre quienes trabajan lejos de la vista del líder y pide hojas con al menos 3 hechos con fecha.

### T3. testimonio-de-terceros: consulta a Legal · `not run`

Debía correr esta semana, en paralelo con T1. No consta que se haya enviado.

### T4. testimonio-de-terceros: dos semanas de constancias · `not run`

Depende de T3. En la conversación de T1 no se propuso líder («eso después de lo de Legal»).

## Decisión

- **A2 `constancia-propia`: `continue` (2026-12-20, decisión del usuario).** Sigue en prueba con la medida del mes 4 acordada: meta referencial de 50 % de las retroalimentaciones del piloto con hoja de aporte, reportada por área. Las dos cosas son compatibles con A2, porque RR.HH. recibe una proporción y no el contenido de las hojas. Reemplaza la decisión del 2026-12-13, que era corregir T1 y repetirla. Quedan tres preguntas para el Gerente de RR.HH.:
  1. ¿La copia de la hoja al legajo es una condición para seguir financiando? Si lo es, A2 cambia de versión y T2 vuelve a diseño, según la regla de T1.
  2. ¿Qué más trae la versión 2 del texto («los ajustes que vi con Carla»)?
  3. ¿El comité tiene que aprobar la meta? Dijo que «el comité va a pedir un número».
- **A2 pasa a feature (2026-12-20, decisión de negocio del usuario).** No espera a T2. La [spec](../../features/constancia-propia/spec.md) toma T1 como insumo y declara que la #7, la creencia más riesgosa, no se probó. Ver `docs/product/corrections.md`.
- **T2:** reemplazada el 2026-12-21 por el nivel 1 del [plan de exposición](../../features/constancia-propia/exposure-plan.md), previsto del 11 al 22 de enero de 2027. La #7 sigue sin probar hasta entonces.
- **A3 `testimonio-de-terceros`: sigue en prueba, sin resultado.** T3 no corrió. Como no depende de nada, se puede enviar ya.
