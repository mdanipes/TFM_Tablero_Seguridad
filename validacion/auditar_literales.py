"""Uso: python validacion/auditar_literales.py powerbi/TFM_Tablero_v4.pbit

Revisa los cuadros de texto y los títulos fijos de todos los objetos visuales de una plantilla
de Power BI y señala los que contienen cifras escritas a mano. Las cifras visibles deben
proceder de medidas del modelo, para que se actualicen al cambiar los datos (apartado 5.8.5).
Termina con código 1 si encuentra alguna cifra no permitida, de modo que puede usarse como
prueba automática. Las cifras que forman parte del diseño, como el número de elementos de un
gráfico de los diez principales, se declaran en PERMITIDAS."""
import json, re, sys, zipfile

PERMITIDAS = {"10"}  # p. ej., «Los 10 tipos de ticket más frecuentes» (filtro N superior del objeto visual)

def textos(sv):
    objs = sv.get("objects", {}) or {}
    vco = sv.get("vcObjects", {}) or {}
    out = []
    for grupo in (objs.get("general", []), vco.get("title", [])):
        s = json.dumps(grupo, ensure_ascii=False)
        out += re.findall(r'"value": "([^"]*)"', s)
        out += [t.strip("'") for t in re.findall(r'"Value": "(\'[^\']*\')"', s)]
    return [t for t in out if t.strip()]

lay = json.loads(zipfile.ZipFile(sys.argv[1]).read("Report/Layout").decode("utf-16-le"))
hallazgos, revisados = [], 0
for pag in lay["sections"]:
    for v in pag["visualContainers"]:
        sv = json.loads(v["config"]).get("singleVisual", {})
        for t in textos(sv):
            revisados += 1
            cifras = [c for c in re.findall(r"\d+(?:[.,]\d+)?", t) if c not in PERMITIDAS]
            if cifras:
                hallazgos.append((pag["displayName"], sv.get("visualType"), t, cifras))
print(f"Textos fijos revisados: {revisados}")
for h in hallazgos:
    print("CIFRA FIJA:", h)
print("Resultado:", "sin cifras fijas" if not hallazgos else f"{len(hallazgos)} textos con cifras fijas")
sys.exit(1 if hallazgos else 0)
