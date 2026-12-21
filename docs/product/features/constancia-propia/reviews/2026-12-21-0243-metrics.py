"""Métricas AARS de la Hoja de aporte (constancia-propia), nivel 1.

Uso, desde la raíz del repositorio:
    python docs/product/features/constancia-propia/reviews/2026-12-21-0243-metrics.py docs/product/evidence/data

La carpeta debe tener eventos-real.csv, satisfaccion-real.csv y usuarios-real.csv.
Solo lee los archivos. No imprime nombres ni correos, y la satisfacción sale solo en total,
porque metrics.md promete que la encuesta es anónima y que nunca se reporta por equipo.
"""
import csv
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
LIMA = timezone(timedelta(hours=-5))
INICIO, ENTREGA, FIN = date(2027, 1, 11), date(2027, 1, 20), date(2027, 1, 22)
UMBRAL_HECHOS, CORTE_CSAT = 3, 4
METAS = {"acquisition": 90, "activation": 50, "satisfaction": 33}
# Cuatro cuentas con otro dominio. Cuentan en la audiencia por decisión del usuario (2026-12-21);
# la lectura sin ellas se imprime como sensibilidad.
DOMINIO_APARTE = "serviandina.example"


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def pct(n, d):
    return f"{n}/{d} = {100 * n / d:.1f} %" if d else f"{n}/0"


def habiles(desde, hasta):
    """Días hábiles después de `desde`, hasta `hasta` inclusive."""
    return sum((desde + timedelta(d)).weekday() < 5 for d in range(1, (hasta - desde).days + 1))


datos = Path(sys.argv[1])
eventos = leer(datos / "eventos-real.csv")
encuesta = leer(datos / "satisfaccion-real.csv")
usuarios = {u["user_id"]: u for u in leer(datos / "usuarios-real.csv")}
for e in eventos:
    e["t"] = datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).astimezone(LIMA)
    e["dia"] = e["t"].date()

lugar = {e["user_id"]: e["lugar"] for e in eventos if e["lugar"]}
lideres = {u for u, r in usuarios.items() if r["rol_en_feature"] == "inicia"}
aparte = {u for u, r in usuarios.items() if r["email"].endswith(DOMINIO_APARTE)}
equipo = {u: r["cuenta_id"] for u, r in usuarios.items()}

print("== 1. Cobertura ==")
print("Periodo (hora de Lima):", min(e["t"] for e in eventos), "->", max(e["t"] for e in eventos))
print("Eventos:", dict(Counter(e["event"] for e in eventos)))
print("event_id repetidos:", len(eventos) - len({e["event_id"] for e in eventos}))
print("Usuarios en eventos sin ficha:", {e["user_id"] for e in eventos} - set(usuarios))
print("Filas con hechos_no_en_lista:", sum(bool(e["hechos_no_en_lista"]) for e in eventos))
por_dia = defaultdict(set)
for e in eventos:
    if e["event"].startswith("hoja_"):
        por_dia[e["event"]].add(e["dia"])
for k, v in por_dia.items():
    print(f"{k}: del {min(v)} al {max(v)}")
env = {e["user_id"] for e in eventos if e["event"] == "hoja_enviada"}
rec = {e["user_id"] for e in eventos if e["event"] == "hoja_recibida"}
print("Personas con los dos nombres de evento:", env & rec)
vistos, dup = {}, 0
for e in eventos:
    k = (e["user_id"], e["event"], e["hechos_con_fecha"], e["como_se_supo"])
    if k in vistos and (e["t"] - vistos[k]).total_seconds() <= 5:
        dup += 1
    vistos[k] = e["t"]
print("Duplicados a 5 s o menos:", dup)

print("\n== 2. Cuentas con otro dominio ==")
for q in sorted(set(equipo.values())):
    m = {u for u in equipo if equipo[u] == q}
    declarado = {usuarios[u]["tamano_cuenta"] for u in m}
    print(q, "tamaño declarado", declarado, "| con ellas", len(m), "| sin ellas", len(m - aparte))
primera_inv, primera_hoja = {}, {}
for e in eventos:
    if e["event"] == "invitacion_enviada":
        primera_inv.setdefault(e["user_id"], e["t"])
    if e["event"].startswith("hoja_"):
        primera_hoja.setdefault(e["user_id"], e["t"])
demora = {u: (primera_hoja[u] - primera_inv[u]).total_seconds() / 3600 for u in primera_hoja}
print("Horas de invitación a primera hoja, con otro dominio:", sorted(round(demora[u], 2) for u in demora if u in aparte))
print("Horas de invitación a primera hoja, resto:", sorted(round(demora[u], 1) for u in demora if u not in aparte))
print("Roles:", Counter(usuarios[u]["rol"] for u in aparte))


def calcular(nombre, base, eventos_hoja):
    print(f"\n-- {nombre} | audiencia = {len(base)} --")
    vio, vio_20 = set(), set()
    mejor, primera_ok = {}, {}
    for e in eventos:
        u = e["user_id"]
        if u not in base or not INICIO <= e["dia"] <= FIN:
            continue
        if e["event"] == "invitacion_vista" or e["event"] in eventos_hoja:
            vio.add(u)
            if e["dia"] <= ENTREGA:
                vio_20.add(u)
        if e["event"] in eventos_hoja:
            n = int(e["hechos_con_fecha"] or 0)
            mejor[u] = max(mejor.get(u, 0), n)
            if n >= UMBRAL_HECHOS:
                primera_ok.setdefault(u, e["dia"])
    activo = set(primera_ok)
    sat = [r for r in encuesta if r["user_id"] in base]
    resp = {r["user_id"]: int(r["puntaje"]) for r in sat if r["respondida"] == "sí"}
    ok = {u for u, p in resp.items() if p >= CORTE_CSAT}
    n = len(base)
    print("acquisition:", pct(len(vio), n), "| registro fechado hasta el 20:", pct(len(vio_20), n), "| meta", METAS["acquisition"])
    print("activation:", pct(len(activo), n), "| tardías:", sum(d > ENTREGA for d in primera_ok.values()), "| meta", METAS["activation"])
    print("satisfaction:", pct(len(ok), n), "| meta", METAS["satisfaction"],
          "| tasa de respuesta", pct(len(resp), len({r['user_id'] for r in sat})), "| entre quienes respondieron", pct(len(ok), len(resp)))
    print("embudo: vio", len(vio), "-> mandó algo", pct(len(mejor), len(vio)), "-> 3+ hechos", pct(len(activo), len(mejor)),
          "| vio -> 3+", pct(len(activo), len(vio)))
    print("hechos con fecha en la mejor hoja:", sorted(mejor.values()))
    return vio, mejor, activo


print("\n== 3. Métricas ==")
AMBOS = {"hoja_enviada", "hoja_recibida"}
lejos = {u for u, l in lugar.items() if l == "lejos"} - lideres
cerca = {u for u, l in lugar.items() if l == "a la vista"} - lideres
base = lejos
vio, mejor, activo = calcular("LECTURA PRINCIPAL: con las cuatro cuentas, los dos nombres de evento", base, AMBOS)
calcular("Con las cuatro cuentas, solo hoja_enviada", base, {"hoja_enviada"})
calcular("Sin las cuatro cuentas, los dos nombres", base - aparte, AMBOS)
calcular("Sin las cuatro cuentas, solo hoja_enviada", base - aparte, {"hoja_enviada"})
_, mejor_c, activo_c = calcular("CONTRASTE: a la vista de su líder", cerca, AMBOS)
print("\nCualquier hoja, todo el equipo sin líderes:", pct(len(mejor) + len(mejor_c), len(base | cerca)))
print("Hojas válidas que son de las cuatro cuentas:", pct(len(activo & aparte), len(activo)))
print("Sensibilidad del umbral (lejos):", {k: pct(sum(v >= k for v in mejor.values()), len(base)) for k in (1, 2, 3, 4)})
print("retention: not computable (una sola evaluación en los datos)")

print("\n== 4. Dónde se cae (lejos) ==")
for q in sorted({equipo[u] for u in base}):
    m = {u for u in base if equipo[u] == q}
    plazo = sorted(habiles(primera_inv[u].date(), ENTREGA) for u in m)
    print(q, "| 3+:", pct(len(m & activo), len(m)), "| mandó algo:", len(m & set(mejor)), "| vio:", len(m & vio),
          "| días hábiles de plazo:", plazo, "| dispositivos:", dict(Counter(usuarios[u]["plataforma"] for u in m)))
cel = {u for u in base if usuarios[u]["plataforma"] in ("android", "ios")}
print("Celular:", pct(len(cel & activo), len(cel)), "| web:", pct(len((base - cel) & activo), len(base - cel)))
largo = {u for u in base if habiles(primera_inv[u].date(), ENTREGA) >= 5}
print("Con 5 o más días hábiles, 3+:", pct(len(largo & activo), len(largo)), "| con menos de 5:", pct(len((base - largo) & activo), len(base - largo)))
print("Celular con 5 o más días hábiles, 3+:", pct(len(cel & largo & activo), len(cel & largo)))
print("Con menos de 5 días hábiles, por equipo:", dict(Counter(equipo[u] for u in base - largo)), "| en celular:", len((base - largo) & cel))
valida = {}
for e in eventos:
    if e["user_id"] in activo and e["event"] in AMBOS and int(e["hechos_con_fecha"] or 0) >= UMBRAL_HECHOS:
        valida.setdefault(e["user_id"], e["t"])
print("Días de invitación a hoja válida:", sorted(round((valida[u] - primera_inv[u]).total_seconds() / 86400, 1) for u in activo))
inc = {u for u in mejor if mejor[u] < UMBRAL_HECHOS}
print("Hojas incompletas:", len(inc), dict(Counter((equipo[u], usuarios[u]["plataforma"]) for u in inc)))
motivos = [e for e in eventos if e["event"] == "motivo_no_envio"]
print("Motivos de quienes no mandaron hoja (lejos):", dict(Counter(e["opcion_elegida"] for e in motivos if e["user_id"] in base - set(mejor))))
print("Motivos de quienes sí la mandaron después (lejos):", dict(Counter(e["opcion_elegida"] for e in motivos if e["user_id"] in base & set(mejor))))
print("Motivos de no envío (a la vista):", dict(Counter(e["opcion_elegida"] for e in motivos if e["user_id"] in cerca)))
respuestas = [e for e in eventos if e["event"] == "satisfaccion_respondida" and e["user_id"] in base]
print("Decisión propia o insistencia (lejos):", dict(Counter(e["decision"] for e in respuestas)))
print("Satisfechos por decisión:", {d: pct(sum(int(e["puntaje"]) >= CORTE_CSAT for e in respuestas if e["decision"] == d), sum(e["decision"] == d for e in respuestas)) for d in sorted({e["decision"] for e in respuestas})})
print("Máximo posible de satisfaction con esas respuestas:", pct(len(respuestas), len(base)))
lista = {e["user_id"]: e["t"] for e in eventos if e["event"] == "lista_previa_cerrada"}
print("Listas previas cerradas después de invitar:", sum(lista[u] > primera_inv[u] for u in base if u in lista), "| sin lista:", len(base - set(lista)))
print("Hojas válidas con lista previa cerrada antes de invitar:", pct(sum(u in lista and lista[u] < primera_inv[u] for u in activo), len(activo)))

print("\n== 5. Excepciones de la regla de detención ==")
vio_20 = {e["user_id"] for e in eventos if e["user_id"] in base and e["dia"] <= ENTREGA and (e["event"] == "invitacion_vista" or e["event"] in AMBOS)}
print("Con registro hasta el 20: 3+ hechos", pct(len(vio_20 & activo), len(vio_20)), "| cualquier hoja", pct(len(vio_20 & set(mejor)), len(vio_20)))
print("Celular entre quienes no llegaron a 3 hechos:", pct(len((base - activo) & cel), len(base - activo)))
print("EQ-19 entre quienes no llegaron a 3 hechos:", pct(len({u for u in base - activo if equipo[u] == "EQ-19"}), len(base - activo)))
print("Resto de equipos, 3+:", pct(len({u for u in activo if equipo[u] != "EQ-19"}), len({u for u in base if equipo[u] != "EQ-19"})))