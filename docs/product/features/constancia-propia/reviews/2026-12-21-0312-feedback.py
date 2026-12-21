"""Conteo del feedback de la Hoja de aporte (constancia-propia), nivel 1.

Uso, desde la raíz del repositorio:
    python docs/product/features/constancia-propia/reviews/2026-12-21-0312-feedback.py docs/product/evidence/data

Las etiquetas se pusieron a mano, entrada por entrada; el script solo cuenta.
Lee feedback-real.csv, eventos-real.csv y usuarios-real.csv. No imprime nombres ni correos.
Los comentarios de la encuesta (in-app) no se cuentan por equipo ni por persona,
porque metrics.md promete que la encuesta es anónima.
"""
import csv
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
LIMA = timezone(timedelta(hours=-5))
CORTE_SEMANA = date(2027, 1, 18)  # semana 1: 11 al 17 de enero; semana 2: 18 al 22

TEMAS = {
    "CEL": "La hoja no se deja llenar ni mandar bien desde el celular",
    "RESP": "La mandaron y no saben si su líder la recibió",
    "NOTA": "La nota ya estaba puesta: ¿para qué?",
    "VALOR": "Armarla o leerla les sirvió",
    "FECHA": "Tienen el hecho, pero no el día",
    "PRES": "Opcional en el papel, exigida en la práctica",
    "SENC": "La hoja y la invitación son cortas y claras",
    "ANTES": "Piden que llegue antes",
    "PRIV": "La hoja o sus datos llegan a quien no debían",
    "PERD": "Se perdió lo escrito y hubo que rehacerlo",
    "AYUDA": "Otra persona tuvo que ayudar a llenarla",
    "INV": "La invitación llegó tarde, a deshora o no llegó",
}

# número: (temas, tipo, parte de la feature). Una entrada cuenta en un tema si lo describe, no si lo roza.
# Sin temas = señal débil. Las que no están aquí deben estar en FUERA.
E = {
    1: ("CEL", "usability", "plantilla"), 2: ("SENC", "praise", "preguntas guía"),
    3: ("CEL", "bug", "plantilla"), 5: ("CEL", "usability", "plantilla"),
    6: ("SENC", "praise", "invitación"), 7: ("CEL", "usability", "plantilla"),
    8: ("NOTA", "complaint", "momento"), 11: ("CEL AYUDA", "usability", "plantilla"),
    12: ("CEL", "bug", "plantilla"), 13: ("FECHA", "usability", "columna de fecha"),
    14: ("SENC", "praise", "plantilla"), 16: ("SENC", "praise", "invitación"),
    17: ("VALOR ANTES", "praise", "hoja en general"), 18: ("CEL", "usability", "envío"),
    20: ("NOTA", "complaint", "momento"), 21: ("CEL", "usability", "plantilla"),
    22: ("FECHA", "usability", "columna de fecha"), 24: ("RESP", "complaint", "respuesta del líder"),
    25: ("CEL", "bug", "plantilla"), 26: ("PERD", "bug", "plantilla"),
    27: ("SENC", "praise", "invitación"), 28: ("NOTA INV", "usability", "invitación"),
    29: ("FECHA", "usability", "columna de fecha"), 31: ("CEL", "bug", "plantilla"),
    33: ("RESP", "complaint", "respuesta del líder"), 34: ("FECHA", "usability", "columna de fecha"),
    35: ("VALOR ANTES", "praise", "hoja en general"), 36: ("VALOR", "praise", "hoja en general"),
    37: ("NOTA", "complaint", "momento"), 38: ("CEL", "usability", "plantilla"),
    39: ("VALOR", "praise", "hoja en general"), 40: ("RESP", "complaint", "respuesta del líder"),
    41: ("VALOR", "praise", "hoja en general"), 42: ("", "bug", "columna de fecha"),
    45: ("NOTA", "complaint", "momento"), 46: ("CEL", "bug", "plantilla"),
    48: ("CEL", "usability", "plantilla"), 49: ("RESP", "complaint", "respuesta del líder"),
    50: ("FECHA", "usability", "columna de fecha"), 51: ("CEL", "usability", "plantilla"),
    52: ("RESP", "complaint", "respuesta del líder"), 53: ("FECHA", "usability", "columna de fecha"),
    55: ("VALOR", "praise", "hoja en general"), 56: ("NOTA", "complaint", "momento"),
    57: ("CEL", "usability", "plantilla"), 58: ("INV", "request", "recordatorio"),
    59: ("RESP", "request", "respuesta del líder"), 60: ("NOTA", "complaint", "momento"),
    61: ("PRES", "complaint", "recordatorio"), 62: ("CEL PERD", "bug", "plantilla"),
    63: ("RESP", "complaint", "respuesta del líder"), 64: ("FECHA", "usability", "columna de fecha"),
    65: ("SENC", "request", "plantilla"), 66: ("PRES", "complaint", "recordatorio"),
    67: ("RESP", "request", "respuesta del líder"), 68: ("NOTA", "complaint", "momento"),
    69: ("PRIV", "complaint", "envío"), 70: ("FECHA", "usability", "columna de fecha"),
    71: ("CEL PERD", "bug", "plantilla"), 72: ("RESP", "complaint", "respuesta del líder"),
    74: ("CEL", "usability", "plantilla"), 75: ("VALOR", "praise", "hoja en general"),
    76: ("RESP", "complaint", "respuesta del líder"), 77: ("FECHA", "usability", "columna de fecha"),
    78: ("CEL", "bug", "plantilla"), 79: ("NOTA", "complaint", "momento"),
    81: ("RESP", "complaint", "respuesta del líder"), 82: ("RESP", "complaint", "respuesta del líder"),
    83: ("CEL AYUDA", "usability", "plantilla"), 84: ("VALOR", "praise", "hoja en general"),
    85: ("NOTA", "complaint", "momento"), 86: ("CEL AYUDA", "usability", "plantilla"),
    87: ("PRES", "complaint", "recordatorio"), 88: ("RESP", "complaint", "respuesta del líder"),
    90: ("VALOR", "praise", "hoja en general"), 91: ("RESP", "complaint", "respuesta del líder"),
    92: ("PRIV PERD", "complaint", "plantilla"), 93: ("PRES", "complaint", "recordatorio"),
    94: ("NOTA ANTES", "complaint", "momento"), 95: ("CEL", "usability", "plantilla"),
    96: ("VALOR", "praise", "hoja en general"), 97: ("CEL FECHA", "usability", "plantilla"),
    98: ("FECHA", "usability", "columna de fecha"), 99: ("NOTA ANTES", "request", "momento"),
    100: ("RESP", "complaint", "respuesta del líder"), 101: ("PRIV", "usability", "plantilla"),
    102: ("FECHA", "usability", "columna de fecha"), 103: ("PRES", "complaint", "recordatorio"),
    105: ("RESP", "complaint", "respuesta del líder"), 106: ("SENC", "praise", "plantilla"),
    107: ("RESP", "complaint", "respuesta del líder"), 108: ("NOTA", "complaint", "momento"),
    109: ("VALOR", "praise", "hoja en general"), 110: ("PRES", "complaint", "recordatorio"),
    111: ("", "praise", "hoja en general"), 113: ("PRIV", "complaint", "envío"),
    114: ("RESP NOTA", "complaint", "respuesta del líder"), 115: ("NOTA ANTES", "complaint", "momento"),
    116: ("CEL INV", "bug", "plantilla"), 117: ("PRES", "complaint", "recordatorio"),
    118: ("RESP", "request", "respuesta del líder"), 119: ("VALOR", "praise", "hoja en general"),
    120: ("VALOR", "praise", "hoja en general"),
}
# Fuera de alcance: portal, app, otros trámites. La 15 es de registro-y-rectificacion; la 73 no tiene texto.
FUERA = {4, 9, 10, 15, 19, 23, 30, 32, 43, 44, 47, 54, 73, 80, 89, 104, 112}
# Redes que no nombran la hoja y se cuentan por el contexto: se imprime el resultado sin ellas.
DUDOSAS = {36, 87, 88, 108, 111}


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def pct(n, d):
    return f"{n}/{d} = {100 * n / d:.0f} %" if d else f"{n}/0"


datos = Path(sys.argv[1])
filas = leer(datos / "feedback-real.csv")
eventos = leer(datos / "eventos-real.csv")
usuarios = {u["user_id"]: u for u in leer(datos / "usuarios-real.csv")}
lugar = {e["user_id"]: e["lugar"] for e in eventos if e["lugar"]}
lideres = {u for u, r in usuarios.items() if r["rol_en_feature"] == "inicia"}
aparte = {u for u, r in usuarios.items() if r["email"].endswith("serviandina.example")}
lejos = {u for u, l in lugar.items() if l == "lejos"} - lideres
vista = {u for u, l in lugar.items() if l == "a la vista"} - lideres

for r in filas:
    r["n"] = int(r["id"][3:])
    r["dia"] = datetime.fromisoformat(r["fecha"].replace("Z", "+00:00")).astimezone(LIMA).date()
    r["sem"] = 1 if r["dia"] < CORTE_SEMANA else 2
    r["encuesta"] = r["fuente"] == "comentario in-app"
    u = r["user_id"]
    r["quien"] = ("encuesta" if r["encuesta"] else "líder" if u in lideres else "lejos" if u in lejos else
                  "a la vista" if u in vista else "RR.HH." if "RR.HH." in r["autor"] else "sin identificar")

ids = {r["n"] for r in filas}
assert ids == set(E) | FUERA and not set(E) & FUERA, (ids ^ (set(E) | FUERA), set(E) & FUERA)
dentro = [r for r in filas if r["n"] in E]
for r in dentro:
    t, r["tipo"], r["parte"] = E[r["n"]]
    r["temas"] = t.split()
N = len(dentro)

print("== 1. Corpus ==")
print("Entradas:", len(filas), "| dentro:", N, "| fuera:", len(FUERA))
print("Periodo (Lima):", min(r["dia"] for r in filas), "->", max(r["dia"] for r in filas))
print("Por fuente, total:", dict(Counter(r["fuente"] for r in filas)))
print("Por fuente, dentro:", {k: pct(v, N) for k, v in Counter(r["fuente"] for r in dentro).most_common()})
print("Quién habla, dentro:", {k: pct(v, N) for k, v in Counter(r["quien"] for r in dentro).most_common()})
print("Por semana, dentro:", dict(Counter(r["sem"] for r in dentro)))
print("Tipos:", {k: pct(v, N) for k, v in Counter(r["tipo"] for r in dentro).most_common()})
print("Partes:", dict(Counter(r["parte"] for r in dentro).most_common()))
print("Por equipo, dentro (sin encuesta):", dict(Counter(r["cuenta"] or "-" for r in dentro if not r["encuesta"])))
incoh = [r["id"] for r in filas if r["user_id"] and (usuarios.get(r["user_id"], {}).get("cuenta_id") != r["cuenta"]
                                                   or usuarios[r["user_id"]]["rol"] != r["autor"])]
print("Con código que no cuadra con usuarios-real.csv:", incoh)
pers = Counter(r["user_id"] for r in dentro if r["user_id"] and not r["encuesta"])
print("Lejos que escribieron algo:", pct(len(set(pers) & lejos), len(lejos)), "| a la vista:", pct(len(set(pers) & vista), len(vista)),
      "| líderes:", pct(len(set(pers) & lideres), len(lideres)))
print("Lejos sin ninguna entrada:", len(lejos - set(pers)))
print("Las 5 personas que más escriben:", pct(sum(v for _, v in pers.most_common(5)), N), [v for _, v in pers.most_common(5)])
print("Entradas de las cuatro cuentas con otro dominio:", sum(v for u, v in pers.items() if u in aparte))

print("\n== 2. Temas ==")
s1, s2 = (sum(r["sem"] == k for r in dentro) for k in (1, 2))
for t, nombre in TEMAS.items():
    m = [r for r in dentro if t in r["temas"]]
    p = {r["user_id"] for r in m if r["user_id"] and not r["encuesta"]}
    a, b = (sum(r["sem"] == k for r in m) for k in (1, 2))
    pa, pb = a / s1, b / s2
    tend = "new" if a == 0 else "growing" if pb >= 1.5 * pa else "stable"
    baja = " (BAJA)" if pb <= pa / 1.5 else ""
    d = [r for r in m if r["n"] not in DUDOSAS]
    print(f"\n{t} · {nombre}: {pct(len(m), N)} | sin dudosas {len(d)}")
    print("   fuentes", dict(Counter(r["fuente"] for r in m).most_common()))
    print("   quién", dict(Counter(r["quien"] for r in m).most_common()), "| personas: lejos", len(p & lejos), "vista", len(p & vista), "líderes", len(p & lideres))
    print("   equipos", dict(Counter(r["cuenta"] for r in m if r["cuenta"] and not r["encuesta"])),
          "| plataforma de esas personas (sin líderes)", dict(Counter(usuarios[u]["plataforma"] for u in p - lideres)))
    print("   tipos", dict(Counter(r["tipo"] for r in m).most_common()))
    print(f"   semana 1: {a} ({100*pa:.0f} %) semana 2: {b} ({100*pb:.0f} %) -> {tend}{baja}")
    print("   ids", [r["n"] for r in m])
print("\nSin tema:", [r["id"] for r in dentro if not r["temas"]], "| en dos temas:", sum(len(r["temas"]) > 1 for r in dentro))

print("\n== 3. Cruces con las métricas (solo totales) ==")
mejor = defaultdict(int)
for e in eventos:
    if e["event"] in ("hoja_enviada", "hoja_recibida"):
        mejor[e["user_id"]] = max(mejor[e["user_id"]], int(e["hechos_con_fecha"] or 0))


def gente(t, base):
    return {r["user_id"] for r in dentro if t in r["temas"] and not r["encuesta"]} & base


mando = {u for u in lejos if u in mejor}
inc = {u for u in mando if mejor[u] < 3}
nada = lejos - mando
print("Lejos: mandaron", len(mando), "| incompletas", len(inc), "| no mandaron", len(nada))
for nombre, base in (("mandaron", mando), ("incompletas", inc), ("no mandaron", nada), ("menos de 3 hechos", inc | nada), ("3 o más", mando - inc)):
    print(f"  {nombre} ({len(base)}):", {t: len(gente(t, base)) for t in TEMAS if gente(t, base)}, "| sin entradas:", len(base - set(pers)))
inv = {}
for e in eventos:
    if e["event"] == "invitacion_enviada":
        inv.setdefault(e["user_id"], datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).astimezone(LIMA).date())


def habiles(d, h):
    return sum((d + timedelta(k)).weekday() < 5 for k in range(1, (h - d).days + 1))


corto = {u for u in lejos if habiles(inv[u], date(2027, 1, 20)) < 5}
print(f"  menos de 5 días hábiles ({len(corto)}):", {t: len(gente(t, corto)) for t in TEMAS if gente(t, corto)})
print("Motivos de quienes no mandaron:", [(e["opcion_elegida"], sorted(set().union(*[r["temas"] for r in dentro if r["user_id"] == e["user_id"]] or [set()])))
                                         for e in eventos if e["event"] == "motivo_no_envio" and e["user_id"] in nada])
print("Mandaron alguna hoja (lejos y a la vista):", len(set(mejor) - lideres), "| de ellas, sin saber si llegó:", len(gente("RESP", set(mejor) - lideres)))
print("\n== 4. Comprobaciones ==")
primera = {}
for e in eventos:
    if e["event"] in ("hoja_enviada", "hoja_recibida") and e["user_id"] not in lideres:
        d = datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).astimezone(LIMA).date()
        primera[e["user_id"]] = min(d, primera.get(e["user_id"], d))
print("Primera hoja por semana:", dict(Counter(1 if d < CORTE_SEMANA else 2 for d in primera.values())))
print("Lejos que mandaron, con NOTA, PRES o RESP:", len((gente("NOTA", mando) | gente("PRES", mando) | gente("RESP", mando))), "de", len(mando),
      "| solo NOTA o PRES:", len(gente("NOTA", mando) | gente("PRES", mando)))
sin4 = [r for r in dentro if r["user_id"] not in aparte]
print("Sin las cuatro cuentas:", len(sin4), {t: sum(t in r["temas"] for r in sin4) for t in TEMAS})
for t in ("VALOR", "NOTA", "SENC", "RESP", "FECHA", "CEL"):
    print(f"{t}: lejos {len(gente(t, lejos))}/{len(lejos)} | a la vista {len(gente(t, vista))}/{len(vista)}")
print("CEL entre quienes usan celular (lejos):", len({u for u in gente("CEL", lejos) if usuarios[u]["plataforma"] != "web"}), "de", len({u for u in lejos if usuarios[u]["plataforma"] != "web"}))
print("Sin ninguna entrada, motivo:", [e["opcion_elegida"] for e in eventos if e["event"] == "motivo_no_envio" and e["user_id"] in lejos - set(pers)])
print("Notas CS dentro, por quién:", dict(Counter(r["quien"] for r in dentro if r["fuente"] == "nota CS")))
if len(sys.argv) > 2:  # detalle para revisar, no se guarda
    for u in sorted(lejos | vista):
        print(u, lugar[u], usuarios[u]["cuenta_id"], usuarios[u]["plataforma"], inv.get(u), "hechos:", mejor.get(u, "-"),
              [(r["n"], "/".join(r["temas"])) for r in dentro if r["user_id"] == u])
