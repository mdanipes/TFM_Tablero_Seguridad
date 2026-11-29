"""Uso: python evaluacion/calcular_sus.py respuestas_formulario2.xlsx tiempos_tareas.csv resultados/evaluacion

Calcula la puntuación SUS (Brooke, 1996) de cada participante, su interpretación según
Bangor et al. (2008), el intervalo de confianza de la media y los resultados por tarea.
`tiempos_tareas.csv` contiene las columnas participante, tarea, segundos y correcta (1/0),
transcritas de las hojas de registro. Los archivos originales no se publican, conforme al
consentimiento de los participantes."""
import math, os, sys, warnings
import pandas as pd
warnings.filterwarnings("ignore")

ESCALA = {"totalmente en desacuerdo": 1, "en desacuerdo": 2, "neutral": 3, "de acuerdo": 4, "totalmente de acuerdo": 5}
T95 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}  # t de Student (gl: valor)

d = pd.read_excel(sys.argv[1]); out = sys.argv[3]; os.makedirs(out, exist_ok=True)
cod = [c for c in d.columns if "digo de participante" in c][0]
items = d.columns[list(d.columns).index(cod) + 1: list(d.columns).index(cod) + 11]
v = d[items].apply(lambda s: s.str.strip().str.lower().map(ESCALA)); v.index = d[cod].str.strip()
v.columns = [f"A{i}" for i in range(1, 11)]
sus = sum((v[f"A{i}"] - 1) if i % 2 else (5 - v[f"A{i}"]) for i in range(1, 11)) * 2.5
acept = sus.map(lambda s: "Aceptable" if s > 70 else "Marginal" if s >= 50 else "No aceptable")
# La puntuación individual se muestra en pantalla, pero no se guarda en los resultados publicados (consentimiento: solo resultados agregados)
acept_n = acept.value_counts().rename_axis("aceptabilidad").reset_index(name="participantes")
acept_n.to_csv(os.path.join(out, "SUS_aceptabilidad.csv"), index=False)
n = len(sus); m = sus.mean(); de = sus.std(); t = T95.get(n - 1, 1.96); se = de / math.sqrt(n)
resumen = {"n": n, "media": round(m, 1), "de": round(de, 1), "mediana": sus.median(), "ic95_inf": round(m - t * se, 1), "ic95_sup": round(m + t * se, 1)}
pd.Series(resumen).to_csv(os.path.join(out, "SUS_resumen.csv"), header=["valor"])
v.mean().round(2).to_csv(os.path.join(out, "SUS_media_por_afirmacion.csv"), header=["media"])
tt = pd.read_csv(sys.argv[2])
g = tt.groupby("tarea").agg(exito=("correcta", "sum"), n=("correcta", "count"), tiempo_medio=("segundos", "mean"), minimo=("segundos", "min"), maximo=("segundos", "max")).round(1)
g.to_csv(os.path.join(out, "tareas_resultados.csv"))
print(pd.Series(resumen).to_string()); print(sus.to_string()); print(g.to_string())
print(f"Tareas correctas: {tt.correcta.sum()} de {len(tt)}; tiempo medio {tt.segundos.mean():.1f} s")
