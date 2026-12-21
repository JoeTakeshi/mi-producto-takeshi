# Hoja de captura: T1 constancia-propia

Prueba T1 de [solution-tests.md](../../solution-tests.md) · creencia #8 [viability] · una hoja por conversación. Se anotan las palabras del patrocinador tal cual, no un resumen.

## Datos de la conversación

| Campo | Valor |
|---|---|
| Fecha de la conversación | |
| Quién condujo | |
| Con quién habló | Gerente de RR.HH. ☐ · otra persona ☐ (rol: ) |
| Procedencia | `real` si habló el Gerente de RR.HH., que decide si se sigue financiando. Si habló otra persona (stand-in), anotar quién: su respuesta no es el compromiso de quien decide. |
| ¿En el mismo espacio que la conversación sobre el resultado? | sí ☐ · no ☐ (si es sí, aquí se anota solo el bloque de T1) |
| Plazo para la confirmación escrita (5 días hábiles) | |

## A. Su respuesta en la conversación

1. **Su respuesta a la pregunta de compromiso, literal:**

   >

2. **En la reunión:** acepta ☐ · acepta con una condición ☐ · no acepta ☐ · no decide ☐

3. **La condición que pone, literal (si pone alguna):**

   >

4. **Tipo de condición** (se puede marcar más de una):
   - ☐ Ninguna
   - ☐ Toca el contenido de las hojas (por ejemplo, que una copia llegue a RR.HH. con el consentimiento del colaborador)
   - ☐ Mantiene el consolidado como condición para seguir financiando
   - ☐ Otra que la regla no prevé (otro texto, una meta, un plazo…): la lee /analyze-solution-tests

5. **Si habló del consolidado:** sus palabras literales y su respuesta a «¿Eso es una condición para seguir financiando?»

   >

## B. Confirmación por escrito

| Campo | Valor |
|---|---|
| Fecha en que se mandó el correo con el texto exacto | |
| ¿Respondió por correo dentro del plazo? | sí ☐ · no ☐ |
| Fecha de su respuesta | |
| Su respuesta, literal | |
| ¿Confirma el texto tal cual? | sí ☐ · con cambios ☐ (cuáles: ) · no ☐ |

## C. Caso según la regla de decisión

Se marca al vencer el plazo. La regla es la del diseño y no se cambia aquí.

| | Lo que pasó | Según el diseño |
|---|---|---|
| ☐ | Aceptó la medida propuesta y la confirmó por correo dentro del plazo | `passed` · continue: arranca T2 |
| ☐ | La acepta solo con una condición que toca el contenido de las hojas | change: A2 cambia de versión y T2 vuelve a diseño con esa condición |
| ☐ | Mantiene el consolidado como condición para seguir financiando | `failed` · discard: A2 sale, vuelven A4 o A5 y T2 no corre |
| ☐ | Aceptó de palabra, pero no llegó la confirmación por correo dentro del plazo | `inconclusive` · T2 no arranca |
| ☐ | Otra respuesta que la regla no prevé | la decide /analyze-solution-tests |

## D. Paso 5 (no forma parte de la señal)

| Campo | Valor |
|---|---|
| ¿Visto bueno para correr T2 en las retroalimentaciones de diciembre? | sí ☐ · no ☐ · con condición ☐ (cuál: ) |
| Líderes propuestos para T2 (2 o 3) | código · área · ¿gente en otra sede o en campo? (cuántos, aprox.) |
| Líder propuesto para T4 | código · área · ¿gente en otra sede o en campo? (cuántos, aprox.) |

Aquí van solo códigos. La clave con los nombres la guarda quien condujo.
