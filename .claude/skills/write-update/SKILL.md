---
name: write-update
description: Escribe un update corto para una persona de la empresa que construye el producto (CEO, Legal, Marketing, Ingeniería, RR.HH., el patrocinador) a partir de lo guardado en docs/product. Hace tres preguntas, una por una, muestra el borrador completo y lo guarda solo con el OK del usuario. Úsalo siempre que pidan un update, un reporte de avance, un resumen para un directivo o un área, o "qué le cuento a X" sobre el producto, aunque no digan la palabra "update". No sirve para simular cómo reaccionaría esa persona a un documento.
argument-hint: "[para quién y sobre qué, si ya lo sabes]"
---

# /write-update

Escribe un update para alguien de la empresa que no siguió el trabajo de cerca y que, después de leerlo, tiene que decidir algo o quedarse tranquilo. Todo sale de lo guardado en el repositorio: lo que no está ahí, o no lo dijo el usuario, no se escribe.

Entrada: $ARGUMENTS

El orden es ubicar el tema, preguntar, leer, escribir, mostrar y, con el OK, guardar.

## 1. Ubica el tema

Mira qué carpetas hay en `docs/product/opportunities/` y `docs/product/features/`. El tema es una oportunidad con las features que cuelgan de ella.

- **Una sola oportunidad:** es esa. Dilo en una línea.
- **Varias, y el pedido no aclara cuál:** pregúntalo junto con la primera pregunta.

## 2. Haz las tres preguntas

Son tres, **una por mensaje**. Espera cada respuesta antes de seguir: la primera cambia lo que ofreces en la segunda. Si el usuario ya respondió alguna al invocar el skill, di en una línea lo que entendiste y pasa a la siguiente.

1. **¿Para quién es el update, y qué decisión toma o qué le preocupa?** Sin las dos mitades no se puede elegir qué contar. Si solo te dan el cargo, propón la preocupación más probable según el repo y pide que la confirmen.
2. **¿Qué le vas a pedir, y para cuándo?** Una decisión, un recurso, una aprobación, o nada. Lee antes los archivos del paso 3: si hay algo pendiente que le toca a esa persona, ofrécelo como opción. «No pedirle nada» siempre es una opción.
3. **¿Qué tan largo?** Por defecto se lee en 2 minutos y no pasa de 250 palabras. Puede ser más corto o más largo: lo decide el usuario.

## 3. Lee el repositorio

Léelo después de la primera respuesta, porque el lector decide qué buscar.

| Qué | Dónde |
|---|---|
| Contexto y creencias | `docs/product/overview.md` |
| La oportunidad | `opportunities/{tema}/brief.md` |
| Las soluciones posibles | `opportunities/{tema}/solutions.md` |
| Las pruebas y sus resultados | `opportunities/{tema}/solution-tests.md` |
| La especificación | `features/{feature}/spec.md` |
| El plan de exposición | `features/{feature}/exposure-plan.md` |
| Las métricas y su análisis | `features/{feature}/metrics.md` y el `reviews/*-metrics.md` más reciente |
| El feedback | el `reviews/*-feedback.md` más reciente |
| Un pedido recibido, con sus fechas y decisiones | `features/{feature}/request.md` |
| Decisiones que corrigieron algo | `docs/product/corrections.md` |

- **Si algo no existe, omítelo.** No lo inventes ni lo rellenes. Menciónaselo al usuario en las notas del paso 5, no en el update.
- **Si dos archivos se contradicen, vale el más reciente,** y `corrections.md` explica por qué cambió.
- **Usa los análisis, no los datos crudos** (`evidence/data/`). Ahí hay datos personales, y un número que cuentes tú no lo revisó nadie. Si el análisis no trae el número, no lo pongas.
- **No son evidencia:** `tree.md` (es una vista generada), las críticas (`reviews/*-critique.md`) y las personas (`personas/`). Suelen ser reacciones simuladas; no las cites como si alguien las hubiera dicho.

## 4. Escribe el update

```markdown
# {Titular: lo más importante que esta persona tiene que saber}

**Para:** {cargo} · **Fecha:** {fecha}

## Lo que creíamos
{La apuesta, en 1 o 2 líneas, como estaba antes de ver resultados.}

## Qué aprendimos
{De 2 a 4 resultados que le importan a esta persona. Cada uno con su número, si lo hay, y su origen.}

## Qué decidimos
{Qué hacemos ahora y por qué.}

## Qué pedimos
{Un pedido concreto: qué, a quién y para qué fecha. Si no hay: «No hay pedido».}
```

**Qué decidimos.** Una recomendación o una propuesta no es una decisión. Si el repo dice que está pendiente, escribe que todavía no se decide y qué falta para hacerlo.

**Qué pedimos.** El plazo es una fecha de calendario. Si el usuario no la dio, propón una que salga del repo y avísale en las notas que es propuesta tuya. Si no hay de dónde sacarla, escribe `[plazo por definir]` y pregúntale.

### El origen de cada dato

Quien lee va a decidir con esos números, así que cada uno dice de dónde viene:

- **real:** viene de personas o de uso reales.
- **sintético:** es simulado. La primera vez explícalo: «sintético, es decir, simulado; no viene de personas reales».
- **sin verificar:** alguien lo declaró, o el archivo no dice su origen.

Usa la etiqueta que trae el archivo. Si un dato figura como real pero el archivo o `corrections.md` deja dudas abiertas sobre su origen, dilo junto al dato: «real, con el origen por confirmar». Si vale para todos los datos, basta con decirlo una vez al inicio de la sección. Una estimación se llama estimación, no resultado.

### Las cinco reglas

1. **Escribe para quien lee.** Comunica lo que necesita para decidir, no todo lo que hicimos. Prueba cada frase: si la quitas y su decisión no cambia, sobra. El mismo trabajo da updates distintos: al CEO le importa si seguimos y qué cuesta; a Legal, qué datos se usan y qué se le promete a la gente; a Marketing, qué se puede decir y qué todavía no; a Ingeniería, qué se construye, qué falla y para cuándo.
2. **No maquilles los resultados.** Lo que no funcionó va con la misma claridad que lo que funcionó, seguido de lo que hacemos con eso. Si se cumplió una meta pero falta otra condición para avanzar, van juntas. Con grupos pequeños escribe «9 de 16 personas», no solo «56 %».
3. **Sin jerga.** Los nombres internos no salen del equipo: códigos de pruebas, alternativas o creencias (T1, A2, #7), nombres de carpetas, estados en inglés y términos como «activación» o «nivel 1». Di lo que significan. Si una palabra técnica es inevitable, explícala antes de usarla.
4. **Muestra el borrador completo y espera el OK antes de guardar** (paso 5).
5. **Escribe en el idioma de la conversación,** también los títulos de las cuatro partes.

No incluyas nombres ni citas que permitan identificar a quienes participaron en pruebas, encuestas o entrevistas: el update puede circular más allá de su destinatario.

**El largo** se cuenta sobre las cuatro partes, sin el titular ni la línea «Para». Cuéntalo con una herramienta si tienes una, sin escribir nada en el repo. Si te pasas, quita un resultado entero en vez de recortar todos.

## 5. Muestra el borrador y espera

En un solo mensaje:

1. **El borrador completo,** tal como quedaría.
2. **Notas para ti (no van en el update).** Más cortas que el update, para que no lo tapen; si hay mucho, deja lo que podría cambiar el OK:
   - cuántas palabras tiene;
   - las dudas que conviene resolver antes de enviarlo;
   - lo que dejaste fuera y el usuario podría querer, sobre todo las malas noticias;
   - de qué archivo sale cada número, y qué archivos no existen.
3. **La pregunta:** si lo guardas en la ruta que indicas o si quiere cambiar algo.

Guarda solo con un OK claro. «Está bien, pero cambia X» no lo es: haz el cambio, muestra otra vez el borrador completo y vuelve a esperar. Si no hay OK, no hay archivo.

## 6. Guarda

Ruta: `docs/product/coms/{AAAA-MM-DD-HHMM}-{destinatario}-{tema}.md`, con destinatario y tema en minúsculas y con guiones. Ejemplo: `docs/product/coms/2026-12-21-1015-ceo-hoja-de-aporte.md`. Crea la carpeta si no existe. Cada update es un archivo nuevo: no sobrescribas uno anterior.

El archivo lleva este encabezado y después el texto aprobado, sin cambiarle nada:

```markdown
---
created: {AAAA-MM-DD HH:MM}
para: {cargo}
pedido: {el pedido en una línea, o "ninguno"}
fuentes: {rutas de los archivos usados, separadas por comas}
---
```

Las notas del paso 5 no se guardan. Al terminar, da el enlace al archivo. Enviarlo es cosa del usuario.
