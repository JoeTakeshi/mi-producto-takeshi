---
created: 2026-12-21 02:27
spec: docs/product/features/constancia-propia/spec.md
exposure-plan: docs/product/features/constancia-propia/exposure-plan.md
level: 1 · «Mi hoja llega a mi líder» · 11 al 22 de enero de 2027
status: analyzed
---

# Métricas de: Hoja de aporte

## Audiencia objetivo

Colaboradores que trabajan lejos de su líder (otra sede o campo), en los equipos completos de 2 o 3 líderes de áreas sin el MVP de registro y rectificación. Sale del segmento del overview y de la audiencia del nivel 1.

- **Tamaño:** al menos 12 personas. Con menos de 10 no se concluye. Con 10 u 11 se lee, pero se avisa. Con 12, cada persona pesa 8 puntos.
- **Lista:** se cierra antes de invitar y por lugar de trabajo, no por la opinión del líder. Sale quien esté de vacaciones o licencia durante las dos semanas completas, y quien no trabajó en el semestre evaluado.
- **Aparte:** quienes trabajan a la vista de su líder reciben la invitación, pero se leen como contraste (#12). Los líderes invitan y no entran en el porcentaje.

## Frecuencia esperada

Una vez por semestre, con la evaluación semestral que declara el [overview](../../overview.md). El overview también menciona una evaluación trimestral del jefe directo, pero no consta que funcione.

## Cómo se registra

No hay software: cada «evento» es una fila en una hoja de captura que llena el líder con el equipo de producto. Lleva códigos, sin nombres ni contenido de los hechos, porque la invitación promete que la hoja solo la recibe el líder. Cada fila tiene código de persona, código de equipo, lugar (lejos o a la vista), nivel y fecha.

## Adquisición (`acquisition`)

- **Señal:** vio la invitación con la plantilla a más tardar el 20 de enero.
- **Definición ampliada:** cuenta quien mandó una hoja, respondió a la invitación, tiene el mensaje de WhatsApp como leído o confirma que la vio cuando se le pregunta por qué no mandó hoja. No cuenta que el líder la haya enviado.
- **Cálculo:** personas que la vieron / audiencia objetivo, del 11 al 20 de enero.
- **Meta:** 90 % (11 de 12) · **Por qué:** la manda su propio líder por el canal de siempre. `assumption`
- **Eventos:** `invitacion_enviada` (canal) · `invitacion_vista` (cómo se supo) · `motivo_no_envio` (opción elegida, incluida «no vi la invitación»)

## Activación (`activation`)

- **Señal:** le mandó a su líder una hoja con 3 o más hechos con fecha.
- **Definición ampliada:** hojas recibidas del 11 al 22 de enero. Las que llegan después del 20 cuentan y se reportan como tardías. Un hecho sin foto ni documento cuenta.
- **Umbral:** 3 hechos con fecha · **Por qué:** es la cláusula con la que la spec se da por equivocada (#7). La spec no explica el número; aquí se entiende que uno o dos hechos no muestran un semestre · **Excluye:** hojas con 1 o 2 hechos, hechos sin fecha, lo contado por teléfono y hojas llenadas por el líder.
- **Cálculo:** personas que mandaron esa hoja / audiencia objetivo.
- **Meta:** 50 % (6 de 12) · **Por qué:** es el criterio de avance del plan.
- **Lectura complementaria:** en al menos la mitad de esas hojas hay un hecho que el líder no había anotado. Sin ella, llegar al 50 % no basta para avanzar. La marca el propio líder, así que su lista previa se entrega antes de invitar.
- **Eventos:** `lista_previa_cerrada` (cuántos hechos) · `hoja_enviada` (cuántos hechos con fecha) · `hechos_revisados` (cuántos no estaban en la lista)

En este nivel todavía no llega el valor completo, que es la respuesta del líder. Esa se mide en el nivel 2.

## Retención (`retention`)

- **Señal:** mandó una hoja con 3 o más hechos con fecha en dos evaluaciones semestrales seguidas.
- **Definición ampliada:** personas de la audiencia de enero que siguen en el equipo en la siguiente evaluación, hacia junio de 2027 (nivel 3).
- **Curva:** cohortes por evaluación en que se activaron; la primera es la de enero de 2027. Hacen falta al menos tres evaluaciones para ver si se aplana.
- **Cálculo:** personas que la mandaron las dos veces / audiencia objetivo. En el nivel 1 es `not computable`.
- **Meta:** 40 % (5 de 12) · **Por qué:** si en enero la manda la mitad, equivale a que vuelvan 4 de cada 5. Se revisa al preparar el nivel 3. `assumption`
- **Eventos:** `hoja_enviada` con el mismo código de persona en las dos evaluaciones.

En junio cambia el aviso: un hecho podrá llegar a RR.HH. Si alguien no vuelve, puede ser por eso.

## Satisfacción (`satisfaction`)

- **Instrumento:** CSAT anónimo por enlace de WhatsApp. Lo manda el responsable del producto, no el líder ni RR.HH.
- **Pregunta:** «¿Qué tan satisfecho o satisfecha está con la hoja como forma de mostrarle a su líder lo que hizo en el semestre?», de 1 (nada) a 5 (muy) · **Corte:** 4 o 5.
- **Cuándo:** el 21 y 22 de enero, antes de la conversación con el líder.
- **Definición ampliada:** se pregunta a quien mandó cualquier hoja. El formulario pregunta si trabaja lejos de su líder, no de qué equipo es.
- **Cálculo:** respuestas de 4 o 5 / audiencia objetivo. Quien no responde no cuenta como satisfecho. Aparte van la tasa de respuesta y la proporción entre quienes respondieron.
- **Meta:** 33 % (4 de 12) · **Por qué:** si manda hoja la mitad, son 2 de cada 3. `assumption`
- **Eventos:** `satisfaccion_respondida` (puntaje, lugar, si fue decisión propia o insistencia del líder). Se reporta solo en total, nunca por equipo.

## Métricas de negocio

- **Mes 4, declarada por el patrocinador:** al menos el 50 % de las retroalimentaciones del piloto hechas con hoja de aporte, por área (meta referencial, #8). No se mide en el nivel 1, porque la marca «con hoja / sin hoja» empieza en el nivel 2.
- **No es el 50 % de `activation`:** la del patrocinador cuenta todas las conversaciones, sin mirar qué trae la hoja. La de aquí cuenta solo a quienes trabajan lejos y pide 3 hechos con fecha.
- **Presión por la meta (#13):** en el nivel 1 los líderes no conocen la meta. La pregunta sobre insistencia da una línea base, no prueba la creencia.
- **Por acordar:** qué medida va al comité, el 50 % con hoja o los reportes del MVP.

## Conciliación con el plan de exposición

- **Avanza si** la mitad manda 3 o más hechos con fecha → `activation`, 50 %.
- **Avanza si** la mitad de esas hojas trae algo nuevo → lectura complementaria; no la lee ninguna de las cuatro métricas.
- **Se detiene si** la manda menos de la mitad → `activation` por debajo de 50 %. Una hoja con menos de 3 hechos con fecha no cuenta.
- **Excepción,** el motivo principal es «la nota ya estaba puesta» → `motivo_no_envio`; se prueba otra vez en el nivel 3.
- **Excepción nueva,** `acquisition` por debajo de 90 % → si la mandó al menos la mitad de quienes vieron la invitación, se repite la invitación en vez de detenerse.
- **Se repite si** la mandan sin nada nuevo → `activation` cumplida y lectura complementaria no.
- **No concluye** con menos de 10 personas lejos → tamaño de la audiencia.
- `retention` y `satisfaction` no deciden nada en este nivel.
