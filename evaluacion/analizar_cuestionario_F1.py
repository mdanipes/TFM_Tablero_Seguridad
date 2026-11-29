"""Uso: python evaluacion/analizar_cuestionario_F1.py respuestas_F1.xlsx resultados/evaluacion

Calcula los resultados agregados del cuestionario de necesidades de información (fase F1)
a partir de la exportación de Microsoft Forms. Las respuestas individuales no se publican,
conforme al consentimiento de los participantes; este script permite recalcular los
resultados agregados a quien disponga del archivo original."""
import os, sys, warnings
import pandas as pd
warnings.filterwarnings("ignore")

ESCALA = {"nada importante": 1, "poco importante": 2, "moderadamente importante": 3, "muy importante": 4, "imprescindible": 5}
CODIGOS = ["I01", "I02", "I03", "I04", "I05", "I06", "I07", "I08", "I09", "I10", "I11",
           "Q12", "Q13", "Q14", "Q15", "Q16", "N17", "N18", "N19", "N20"]

d = pd.read_excel(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
cols = [c for c in d.columns if c.startswith("Importancia de cada información")]
assert len(cols) == 20, "Se esperaban 20 afirmaciones de importancia"
v = d[cols].apply(lambda s: s.str.strip().str.lower().map(ESCALA))
res = pd.DataFrame({"codigo": CODIGOS, "necesidad": [c.split("..", 1)[1].strip() for c in cols],
                    "media": v.mean().round(2).values, "mediana": v.median().values,
                    "pct_muy_importante_o_mas": ((v >= 4).mean() * 100).round(0).values})
res.to_csv(os.path.join(out, "F1_importancia_necesidades.csv"), index=False)
grupos = {"gestion (I01-I11)": v.iloc[:, :11], "calidad (Q12-Q16)": v.iloc[:, 11:16], "no cubiertas (N17-N20)": v.iloc[:, 16:]}
filas = []
for g, m in grupos.items():
    filas.append({"grupo": g, "media": round(m.values.mean(), 2)})
consist = v[v.std(axis=1) > 0]  # sin participantes que dieron la misma respuesta a todo
for g, sl in [("gestion (I01-I11)", slice(0, 11)), ("calidad (Q12-Q16)", slice(11, 16)), ("no cubiertas (N17-N20)", slice(16, 20))]:
    filas.append({"grupo": g + " sin respuestas uniformes", "media": round(consist.iloc[:, sl].values.mean(), 2)})
pd.DataFrame(filas).to_csv(os.path.join(out, "F1_medias_por_grupo.csv"), index=False)
crit = []
for c in d.columns[30:36]:
    for k, n in d[c].astype(str).str.strip().value_counts().items():
        crit.append({"pregunta": c.strip().replace("\xa0", ""), "respuesta": k, "participantes": n})
pd.DataFrame(crit).to_csv(os.path.join(out, "F1_criterios_y_umbrales.csv"), index=False)
print(res.to_string(index=False)); print(pd.DataFrame(filas).to_string(index=False)); print(f"n = {len(d)}")
