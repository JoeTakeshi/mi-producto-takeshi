# Hoja de aporte: la constancia del colaborador en la retroalimentación
created: 2026-12-20 22:04

Oportunidad: [evaluacion-sin-evidencia](../../opportunities/evaluacion-sin-evidencia/brief.md) · alternativa A2 `constancia-propia`
Insumo: T1, la conversación con el patrocinador ([material](../../opportunities/evaluacion-sin-evidencia/materials/t1-constancia-propia/) y [datos capturados](../../opportunities/evaluacion-sin-evidencia/materials/t1-constancia-propia/data-capturada.md))

> **Borrador.** Pasa a spec por decisión de negocio del 2026-12-20, con T1 `inconclusive` y sin haber corrido T2. Nadie ha usado todavía una hoja de aporte: esta spec es una apuesta, no una solución probada.

## Problema

Cuando un colaborador pregunta por su nota, el líder no tiene qué mostrarle sobre el trabajo que no vio: el de otra sede, el de campo, la ayuda, la enseñanza y la prevención. Ninguno de los 15 colaboradores que reclamaron recibió hechos concretos. Los hechos muchas veces existen, pero los tiene el colaborador y llegan tarde: cuatro de los 6 colaboradores entrevistados guardan fotos, capturas o notas con fecha, y las usan solo para defenderse. Importa ahora porque el patrocinador medirá en el mes 4 cuántas retroalimentaciones del piloto se hacen con una hoja de aporte.

> Evidencia:
> - «Y él me dijo "¿y lo demás?". Y yo no sabía qué era lo demás, la verdad. No tenía nada que mostrarle, salvo el correo del gerente.» — L3, líder de mantenimiento, [entrevista](../../evidence/interview-guides/2027-01-08-giovanna-rios.md)
> - «Todo lo que hago le tomo foto, aunque no la mande. Por si acaso.» — C6, técnico en otra sede, [entrevista](../../evidence/interview-guides/2027-01-21-luis-montoya.md)
> - 15 reclamos sin hechos concretos (B-Q9) — [insight 2 de la encuesta](../../evidence/insights/2026-12-12-0442-evaluacion-sin-evidencia-encuesta.md)

**Lo más parecido que ya pasó.** Una analista llegó por su cuenta donde su jefa con una lista de lo que había hecho en el semestre. La jefa solo tenía el correo de una multa: «Ella tenía más cosas que yo». La nota no cambió: «No se pudo cambiar, el sistema ya había cerrado» (L1, [entrevista](../../evidence/interview-guides/2027-01-06-rosa-huaman.md)). Es un solo caso, en un reclamo y sin invitación, pero muestra las dos cosas que este feature necesita: que la gente lleve sus hechos y que lleguen a tiempo.

## Para quién

- **[Mónica Salinas](../../personas/monica-salinas.md)** (primary): recibe la hoja. Evalúa a gente que casi no ve y no tiene con qué responder un reclamo.
- **[Julio César Paredes](../../personas/julio-cesar-paredes.md)** (secondary): arma la hoja y la manda. Trabaja lejos de su jefa y ya guarda sus propias fotos.
- **[Jorge Benavides](../../personas/jorge-benavides.md)** (tertiary): es el patrocinador. Recibe la medida del mes 4, no las hojas.

[Carmen Villanueva](../../personas/carmen-villanueva.md) y [Valeria Chumpitaz](../../personas/valeria-chumpitaz.md) también la usarían. El recorrido se escribe para Mónica y Julio porque ahí la distancia es mayor.

## Qué es

Una plantilla de una página y una regla del proceso, sin software nuevo. El colaborador arma su hoja con lo que ya guarda y decide qué muestra. El líder la recibe antes de poner la nota, puede usar sus hechos como ejemplos en la evaluación y la responde punto por punto en la conversación.

## Recorrido de Mónica

1. **Disparador.** Se acerca la evaluación semestral. Tiene gente en sedes que visita una o dos veces al año, y de ellos sabe lo que llega al WhatsApp o lo que le cuenta el administrador.
2. **Invita.** Antes de que abra el sistema, manda a todo su equipo un mensaje ya redactado, con la plantilla y una fecha de entrega. Dos días antes de esa fecha manda un solo recordatorio.
3. **Mientras tanto, Julio arma su hoja.** Abre su álbum de fotos en el celular, elige qué mostrar y anota cada hecho con su fecha. Se la manda a ella por mensaje directo, no al grupo.
4. **Lee y pone la nota.** Encuentra hechos de meses que no recordaba y trabajo que no sabía que existía, con el sistema todavía abierto. Usa algunos como ejemplos en el formato, que pide uno por competencia.
5. **Conversa.** Llama a Julio, los dos con la hoja a la vista, y responde cada hecho. **Aquí llega el valor:** cuando él pregunta «¿y lo demás?», lo demás está sobre la mesa.
6. **Cierra.** Marca si la conversación se hizo con hoja: sí o no. RR.HH. recibe esa proporción por área.
7. **Resultado.** La nota se apoya en hechos con fecha de todo el semestre, y Julio sabe cuáles se tomaron en cuenta y por qué.

De las entrevistas salen el paso 1 (L3), el álbum del paso 3 (C6) y que la conversación con otra sede es una llamada de unos diez minutos (C6). Todo lo demás es el cambio que propone el feature: nadie lo ha vivido todavía.

## Historias críticas

### 1. Armar la hoja con lo que ya guardo

Como Julio, quiero armar mi hoja desde el celular con las fotos que ya tengo, para mostrar lo que hice sin llevar un registro nuevo.

Criterios de aceptación:
- [ ] La plantilla ocupa una página y tiene cuatro columnas: fecha, qué hice, qué lo prueba y quién lo vio.
- [ ] Trae tres preguntas guía: a quién ayudé, enseñé o cubrí; qué evité que fallara; y qué hice fuera de la sede o del horario.
- [ ] Se puede llenar y mandar desde un celular, sin computadora, o llenar a mano y mandar en foto.
- [ ] Un hecho sin foto ni documento se puede incluir: la columna «qué lo prueba» puede quedar vacía.
- [ ] En ningún momento del semestre se pide registrar actividades.

Se apoya en: insights 1 y 4 de las [entrevistas](../../evidence/insights/2026-12-12-0457-evaluacion-sin-evidencia-entrevistas.md); insight 3 de la [encuesta](../../evidence/insights/2026-12-12-0442-evaluacion-sin-evidencia-encuesta.md). Las preguntas guía hacen falta porque la gente no lo cuenta sola: quien cubrió a una compañera de caja durante una licencia de tres meses no se lo dijo a su jefa (L5).

### 2. Decidir qué muestro y quién lo ve

Como Julio, quiero que mi constancia sea mía hasta que yo decida mostrarla, para contar lo que hice sin sentir que me controlan.

Criterios de aceptación:
- [ ] La invitación dice que la hoja es opcional, que cada persona decide qué pone y que solo la recibe su líder.
- [ ] La invitación avisa que el líder puede usar un hecho de la hoja como ejemplo en la evaluación, que la evaluación llega a RR.HH., y que lo que la persona no quiera ver ahí no debe ponerlo.
- [ ] La invitación pide mandar la hoja por mensaje directo al líder, no al grupo del equipo.
- [ ] RR.HH. no recibe la hoja ni una copia para el legajo, y no hay una carpeta compartida donde alguien vea la constancia antes de que la persona la mande.
- [ ] La invitación incluye el aviso de datos personales aprobado por Legal.
- [ ] Quien no manda hoja tiene su conversación igual, y solo se anota «sin hoja».

Se apoya en: insight 4 de las entrevistas («Si la viera mi jefa, ya no sería lo mismo, creo», C4; «¿esto lo va a escuchar mi jefa?», C6); T1 («Yo no necesito leer lo que pone cada uno, eso que se quede con su jefe», P01).

### 3. Recibir las hojas antes de poner la nota

Como Mónica, quiero mandar a tiempo una invitación ya redactada a todo mi equipo, para tener las hojas cuando califico y no cuando me reclaman.

Criterios de aceptación:
- [ ] Hay un texto listo para WhatsApp y otro para correo, cada uno con su recordatorio.
- [ ] La invitación llega a todas las personas del equipo, no a una selección.
- [ ] La invitación sale al menos 5 días hábiles antes de la fecha de entrega, y esa fecha es anterior al día en que abre el sistema de evaluación.
- [ ] El líder manda un solo recordatorio, 2 días antes de la fecha de entrega.
- [ ] Ningún mensaje menciona la meta del 50 % ni promete cambiar la nota.
- [ ] Una hoja que llega con la nota ya puesta se responde igual en la conversación, y el líder dice que ya no puede cambiar la nota.

Se apoya en: insight 2 de las entrevistas (el líder se entera con el sistema cerrado); L1, que tuvo una semana para evaluar («El sistema abrió el siete de diciembre y cerraba el catorce»).

### 4. Usar la hoja en la evaluación y responderla

Como Mónica, quiero usar los hechos de la hoja al evaluar y responderlos en la conversación, para sustentar la nota con algo más que mi memoria y la última queja.

Criterios de aceptación:
- [ ] El líder puede copiar un hecho de la hoja como ejemplo en el formato de evaluación; la hoja completa no se adjunta.
- [ ] Cada hecho de la hoja recibe una respuesta en la conversación: si se tomó en cuenta, si aparece en la evaluación y por qué.
- [ ] La conversación se puede hacer por teléfono: los dos tienen la hoja a la vista y la persona anota las respuestas en la suya.
- [ ] Si el líder no puede confirmar un hecho, lo dice y acuerda con la persona cómo verificarlo; no lo descarta sin explicación.
- [ ] La plantilla no tiene puntajes ni un total de hechos.

Se apoya en: insight 1 de las entrevistas (las competencias donde cabría la ayuda se llenan igual para todos); insight 3 de las entrevistas («Ella tenía más cosas que yo», L1); insight 2 de la encuesta. Los ejemplos son lo que más le costó a L1: «Once personas por cinco competencias son cincuenta y cinco ejemplos».

### 5. Ver la medida del mes 4 sin ver las hojas

Como Jorge, quiero saber qué parte de las retroalimentaciones del piloto se hizo con hoja, para mostrarle un número al comité sin perseguir a nadie por un registro.

Criterios de aceptación:
- [ ] Por cada retroalimentación, el líder marca un solo dato: con hoja o sin hoja. «Con hoja» significa que la persona la mandó antes de la conversación, traiga los hechos que traiga.
- [ ] RR.HH. recibe por área cuántas retroalimentaciones se hicieron y qué parte fue con hoja, sin nombres ni contenido.
- [ ] El reporte muestra la meta referencial de 50 % sobre todas las retroalimentaciones del piloto.
- [ ] Un área que aún no tuvo retroalimentaciones aparece como «sin retroalimentaciones», no como 0 %.
- [ ] El reporte no cuenta hechos ni compara personas.

Se apoya en: T1 («Que tenga una meta, algo que yo pueda mostrar», P01).

## Fuera de alcance

- Una aplicación, una carpeta compartida o un registro durante el semestre.
- El consolidado de lo registrado y cualquier conteo de hechos por persona.
- Las constancias de terceros: son A3 `testimonio-de-terceros`, que sigue su propia ruta.
- La bolsa por área, la calibración y la distribución forzada. Pueden anular lo que la hoja sustenta («entonces lo que tú pongas no sirve», le dijo a L5 su analista), y este feature no lo corrige.
- Cualquier promesa de menor rotación.

## Hipótesis

Creemos que los colaboradores cuyo trabajo el jefe ve poco mandarán a su líder, antes de la conversación, una hoja con hechos con fecha de su semestre, si el proceso los invita, porque ya guardan esa constancia y hoy solo les sirve para defenderse.

Nos equivocamos si, entre quienes trabajan lejos de la vista de su líder, menos de la mitad manda una hoja con al menos 3 hechos con fecha; o si en menos de la mitad de las hojas aparece algún hecho que el líder no conocía.

Son los umbrales de T2. Lo que el líder conocía se fija antes de invitar: anota hasta 5 hechos que recuerda de cada persona. Estos umbrales no son la meta del patrocinador: el 50 % del mes 4 cuenta todas las retroalimentaciones del piloto, sin mirar qué trae la hoja.

## Alternativas consideradas

Exploradas en: [solutions.md](../../opportunities/evaluacion-sin-evidencia/solutions.md)

- A1 `evidencia-desde-sistemas` — discarded: el aporte que no se reconoce no tiene categoría en los sistemas.
- A3 `testimonio-de-terceros` — sigue en prueba, en paralelo; cubre lo que vio otra persona.
- A4 `ritual-trimestral` — parked: vuelve si la gente lleva su hoja pero los líderes no preguntan.
- A5 `registro-movil` — parked: los registros que otros revisan se llenan con una parte elegida.

## Probado antes de la spec

Pruebas en: [solution-tests.md](../../opportunities/evaluacion-sin-evidencia/solution-tests.md)

- T1, conversación con el patrocinador — `inconclusive` (real, declarada por el usuario; 1 persona que decide) · #8. Dijo que el consolidado no es condición y confirmó la medida con meta de 50 % y reporte por área. No quedó claro si la copia al legajo es condición.
- T2, hoja de aporte en la retroalimentación — `not run` · #7. **Riskiest belief not tested (declared).**

Lo que esta spec cambia frente a esas pruebas:

- **Frente a T1:** al patrocinador se le dijo que RR.HH. no ve el contenido de las hojas. Desde la decisión del 2026-12-20, el líder puede copiar hechos de la hoja en la evaluación, y esos hechos sí llegan a RR.HH. La medida que se le propuso no cambia, pero hay que contárselo.
- **Frente a T2:** está pensada para enero, con la nota del semestre ya puesta. Probaría si la gente lleva la hoja, pero no esta versión, en la que llega antes de la nota y puede usarse en la evaluación. Su invitación y su plantilla tampoco son las de esta spec: falta el aviso sobre el uso en la evaluación y la pregunta por a quién cubrió.

Métricas: docs/product/features/constancia-propia/metrics.md

## Supuestos

Registrados en [overview.md](../../overview.md):

- #7 [feature: constancia-propia] [value] Si el proceso los invita, los colaboradores cuyo trabajo el jefe ve poco llevan a la conversación de retroalimentación una constancia con fecha de su aporte del semestre, aunque hoy les dé vergüenza «venderse». Se cae si la mayoría de los invitados no la lleva, o si lleva solo lo que el líder ya conocía.
  - **Es la más riesgosa.** En contra: a C4 le da vergüenza «venderse», ninguno de los 4 que guardan constancia la usó para pedir reconocimiento, y 14 personas quisieron reclamar y no lo hicieron. A favor: el caso de L1.
- #8 [feature: constancia-propia] [viability] El patrocinador acepta medir la adopción como la parte de las retroalimentaciones que se hacen con una hoja de aporte, en lugar de «más del 80 % de adopción del registro y consolidados validados». Se cae si el patrocinador mantiene el consolidado como condición para seguir financiando.
- #11 [feature: constancia-propia] [value] Con la hoja en la mano, el líder cambia su calificación o la sustenta con hechos que antes no tenía. Se cae si las notas y las explicaciones salen igual con hoja que sin ella.
- #12 [feature: constancia-propia] [value] La hoja no amplía la brecha entre quienes se promueven y quienes no. Se cae si la llevan sobre todo quienes trabajan a la vista de su líder.
- #13 [feature: constancia-propia] [viability] La meta del 50 % no lleva a los líderes a presionar a su equipo para llegar al número. Se cae si una parte relevante de quienes llevan la hoja dice que lo hizo porque su líder insistió.
- #14 [feature: constancia-propia] [feasibility] El calendario de la evaluación permite que la hoja llegue antes de la nota. Se cae si RR.HH. no puede mover la invitación o el cierre del sistema. — owner: RR.HH.
- #15 [feature: constancia-propia] [usability] Un colaborador que solo usa el celular llena la hoja sin ayuda. Se cae si necesita que otra persona se la llene.

También la tocan dos creencias de producto:

- **La #1, que está `weakened`.** Dice que la gente registra con honestidad aun sabiendo que alimenta la evaluación. Al avisar que un hecho puede llegar a RR.HH., la hoja depende más de ella: algunos pueden poner menos, o solo lo que conviene.
- **La #3.** Leer y responder hojas le pide tiempo al líder; a cambio, le da los ejemplos que hoy busca de memoria.

## Por confirmar antes de salir

| Pregunta | Quién responde | Qué cambia |
|---|---|---|
| ¿La hoja puede llegar antes de la nota? Según L1, el sistema abrió el 7 de diciembre y cerraba el 14 | RR.HH. | Si no puede, la hoja sirve para sustentar o reclamar, no para calificar, y la propuesta de valor se reduce |
| ¿Qué retroalimentaciones caen dentro del piloto? Las de este semestre ya tienen nota, y la siguiente evaluación semestral puede quedar después del mes 4 | Gerente de RR.HH. | La medida del mes 4 podría contar solo hojas que llegaron después de la nota |
| ¿La copia de la hoja al legajo es condición para seguir financiando? | Gerente de RR.HH. | Si lo es, cambia la historia 2 y lo que promete la invitación |
| ¿Qué aviso de datos personales lleva la invitación? La investigación indica que el deber de informar del DS 016-2024-JUS aplica a cualquier registro que alimente la evaluación, y aquí un hecho puede llegar a RR.HH. | Legal | El texto de la invitación. La consulta T3 no lo cubre: deja a A2 fuera |
| ¿Está de acuerdo con que el líder copie hechos de la hoja en la evaluación? En T1 se le dijo que RR.HH. no vería el contenido | Gerente de RR.HH. | Si no está de acuerdo, cambian las historias 2 y 4 |
| ¿El comité tiene que aprobar la meta del 50 %? ¿Qué más trae la versión 2 del texto de la medida? | Gerente de RR.HH. | La historia 5 |
