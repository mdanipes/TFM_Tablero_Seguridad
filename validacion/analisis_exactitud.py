"""Uso: python validacion/analisis_exactitud.py datos/escenario_A

Analiza el efecto de los tickets resueltos sin fecha de resolución (regla R5), que el tablero
excluye, sobre el tiempo medio de resolución (MTTR) y el cumplimiento del SLA: características
de los tickets excluidos, error máximo posible, diferencias mensuales y cruces del umbral."""
import sys, warnings
import pandas as pd
warnings.filterwarnings("ignore")
UMBRAL = 85.0
D = sys.argv[1].rstrip("/\\") + "/"
t = pd.read_excel(D + "glpi_tickets.xlsx").drop_duplicates("id")
cl = pd.read_excel(D + "referencia_validacion/tickets_limpios.xlsx")
for df in (t, cl):
    for c in ["fecha_apertura", "fecha_resolucion", "tiempo_para_resolver"]:
        df[c] = pd.to_datetime(df[c])

def medibles(df):
    r = df[df.fecha_resolucion.notna()].copy()
    r["h"] = (r.fecha_resolucion - r.fecha_apertura).dt.total_seconds() / 3600
    r["ok"] = r.fecha_resolucion <= r.tiempo_para_resolver
    r["mes"] = r.fecha_apertura.dt.to_period("M")
    return r

rt, rc = medibles(t), medibles(cl)
excl = t[t.estado.isin([5, 6]) & t.fecha_resolucion.isna()].id
x = rc[rc.id.isin(excl)]
n, s = len(rt), rt.ok.mean()
print(f"Tablero: {n} tickets medibles; MTTR {rt.h.mean():.2f} h; SLA {100*s:.2f} %")
print(f"Referencia: {len(rc)} tickets; MTTR {rc.h.mean():.2f} h; SLA {100*rc.ok.mean():.2f} %")
print(f"Excluidos: {len(x)} ({100*len(x)/len(rc):.2f} % de los resueltos); MTTR {x.h.mean():.2f} h; cumplen el SLA {x.ok.sum()} de {len(x)}")
k = len(x)
print(f"Peor caso del SLA: {100*s*n/(n+k):.2f} % a {100*(s*n+k)/(n+k):.2f} %")
print(f"Peor caso del MTTR: {(rt.h.mean()*n + k*rc.h.min())/(n+k):.2f} h a {(rt.h.mean()*n + k*rc.h.max())/(n+k):.2f} h")
m = pd.DataFrame({"sla_tablero": rt.groupby("mes").ok.mean() * 100, "sla_referencia": rc.groupby("mes").ok.mean() * 100,
                  "mttr_tablero": rt.groupby("mes").h.mean(), "mttr_referencia": rc.groupby("mes").h.mean()}).round(2)
m["dif_sla"] = (m.sla_tablero - m.sla_referencia).round(2)
m["dif_mttr"] = (m.mttr_tablero - m.mttr_referencia).round(2)
m["cruza_umbral"] = (m.sla_tablero < UMBRAL) != (m.sla_referencia < UMBRAL)
print(m.to_string())
print(f"Máxima diferencia mensual: SLA {m.dif_sla.abs().max():.2f} puntos; MTTR {m.dif_mttr.abs().max():.2f} h; meses que cruzan el umbral: {int(m.cruza_umbral.sum())}")
