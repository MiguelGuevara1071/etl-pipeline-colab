import xml.etree.ElementTree as ET
from xml.dom import minidom
import os

mxfile = ET.Element("mxfile", {"host": "app.diagrams.net"})
diagram = ET.SubElement(mxfile, "diagram", {"id": "page0", "name": "Arquitectura ETL"})
model = ET.SubElement(diagram, "mxGraphModel", {
    "dx": "0", "dy": "0", "grid": "1", "gridSize": "10",
    "guides": "1", "tooltips": "1", "connect": "1", "arrows": "1",
    "fold": "1", "page": "1", "pageScale": "1",
    "pageWidth": "1200", "pageHeight": "900", "math": "0", "shadow": "0"
})
root = ET.SubElement(model, "root")
ET.SubElement(root, "mxCell", {"id": "0"})
ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})

elements = []

def add_vertex(eid, val, style, x, y, w, h):
    elements.append(("v", eid, val, style, x, y, w, h, None, None))

def add_edge(eid, style, src, tgt):
    elements.append(("e", eid, "", style, 0, 0, 0, 0, src, tgt))

add_vertex("title", "Arquitectura del Pipeline ETL",
    "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=top;fontFamily=Helvetica;fontSize=24;fontColor=#2C3E50;fontStyle=1",
    300, 10, 600, 40)

add_vertex("l1bg", "",
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#EBF5FB;strokeColor=#2980B9;strokeWidth=2;dashed=1",
    20, 60, 1140, 100)

add_vertex("l1lb", "CAPA 1: INGESTION",
    "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontFamily=Helvetica;fontSize=11;fontColor=#2980B9;fontStyle=1",
    20, 40, 1140, 20)

csv_val = "<b>Fuente CSV</b><br><span style=\"font-size:10px;color:#666;\">UCI Adult Dataset</span>"
add_vertex("csv", csv_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#F5F5F5;strokeColor=#7F8C8D;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    50, 90, 130, 60)

ext_val = "<b>Extraccion</b><br><span style=\"font-size:10px;color:#666;\">pd.read_csv()</span><br><span style=\"font-size:9px;color:#999;\">Fallback: sintetico</span>"
add_vertex("ext", ext_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#D6EAF8;strokeColor=#2980B9;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    240, 90, 130, 60)

add_edge("a1", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#2980B9", "csv", "ext")

raw_val = "<b>Almacenamiento Raw</b><br><span style=\"font-size:10px;color:#666;\">data/raw/</span>"
add_vertex("raw", raw_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#E8F8F5;strokeColor=#1ABC9C;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    430, 90, 130, 60)

add_edge("a2", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#2980B9", "ext", "raw")

add_vertex("l2bg", "",
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#FEF9E7;strokeColor=#F39C12;strokeWidth=2;dashed=1",
    20, 190, 1140, 230)

add_vertex("l2lb", "CAPA 2: TRANSFORMACION",
    "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontFamily=Helvetica;fontSize=11;fontColor=#F39C12;fontStyle=1",
    20, 170, 1140, 20)

pr_val = "<b>Perfil de Datos</b><br><span style=\"font-size:10px;color:#666;\">shape, info, describe</span>"
add_vertex("prof", pr_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#FDEBD0;strokeColor=#E67E22;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    50, 220, 130, 60)

vl_val = "<b>Validacion</b><br><span style=\"font-size:10px;color:#666;\">nulos, duplicados,<br>outliers, tipos</span>"
add_vertex("val", vl_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#FDEBD0;strokeColor=#E67E22;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    240, 220, 130, 60)

add_edge("a3", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#E67E22", "prof", "val")

cl_val = "<b>Limpieza</b><br><span style=\"font-size:10px;color:#666;\">imputar, dedup,<br>cap, estandarizar</span>"
add_vertex("cln", cl_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#FDEBD0;strokeColor=#E67E22;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    430, 220, 130, 60)

add_edge("a4", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#E67E22", "val", "cln")

tf_val = "<b>Transformacion</b><br><span style=\"font-size:10px;color:#666;\">features, encoding,<br>reglas de negocio</span>"
add_vertex("trf", tf_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#FDEBD0;strokeColor=#E67E22;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    620, 220, 130, 60)

add_edge("a5", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#E67E22", "cln", "trf")

fe_val = "<b>Feature Engineering</b><br><span style=\"font-size:9px;color:#666;\">grupos edad, horas, capital</span>"
add_vertex("fe", fe_val,
    "rounded=0;whiteSpace=wrap;html=1;fillColor=#FEF5E7;strokeColor=#F39C12;fontSize=10;fontFamily=Helvetica;align=center;verticalAlign=middle",
    610, 300, 150, 25)

en_val = "<b>Codificacion</b><br><span style=\"font-size:9px;color:#666;\">one-hot, ordinal</span>"
add_vertex("enc", en_val,
    "rounded=0;whiteSpace=wrap;html=1;fillColor=#FEF5E7;strokeColor=#F39C12;fontSize=10;fontFamily=Helvetica;align=center;verticalAlign=middle",
    610, 335, 150, 25)

br_val = "<b>Reglas de Negocio</b><br><span style=\"font-size:9px;color:#666;\">high-value, profesional, WLB</span>"
add_vertex("br", br_val,
    "rounded=0;whiteSpace=wrap;html=1;fillColor=#FEF5E7;strokeColor=#F39C12;fontSize=10;fontFamily=Helvetica;align=center;verticalAlign=middle",
    610, 370, 150, 25)

add_edge("s1", "endArrow=classic;html=1;rounded=0;strokeWidth=1;strokeColor=#F39C12;dashed=1", "trf", "fe")
add_edge("s2", "endArrow=classic;html=1;rounded=0;strokeWidth=1;strokeColor=#F39C12;dashed=1", "fe", "enc")
add_edge("s3", "endArrow=classic;html=1;rounded=0;strokeWidth=1;strokeColor=#F39C12;dashed=1", "enc", "br")

qs_val = "<b>Quality Score</b><br><span style=\"font-size:10px;color:#666;\">0-100 con grado A-F</span>"
add_vertex("qs", qs_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#FDEDEC;strokeColor=#E74C3C;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    830, 220, 110, 60)

add_edge("a6", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#E74C3C", "trf", "qs")

add_vertex("l3bg", "",
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#E8F8F5;strokeColor=#1ABC9C;strokeWidth=2;dashed=1",
    20, 450, 1140, 170)

add_vertex("l3lb", "CAPA 3: CARGA Y ALMACENAMIENTO",
    "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontFamily=Helvetica;fontSize=11;fontColor=#1ABC9C;fontStyle=1",
    20, 430, 1140, 20)

pq_val = "<b>Exportacion Parquet</b><br><span style=\"font-size:10px;color:#666;\">Snappy compression</span>"
add_vertex("pq", pq_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#D5F5E3;strokeColor=#27AE60;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    240, 500, 130, 60)

add_edge("a7", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#1ABC9C", "qs", "pq")

cu_val = "<b>Dataset Curado</b><br><span style=\"font-size:10px;color:#666;\">data/curated/</span>"
add_vertex("cur", cu_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#D5F5E3;strokeColor=#27AE60;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    430, 500, 130, 60)

add_edge("a8", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#27AE60", "pq", "cur")

qr_val = "<b>Reporte de Calidad</b><br><span style=\"font-size:10px;color:#666;\">data/quality_reports/</span>"
add_vertex("qr", qr_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#D5F5E3;strokeColor=#27AE60;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    620, 500, 130, 60)

add_edge("a9", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#27AE60;dashed=1", "cur", "qr")

ds_val = "<b>Downstream</b><br><span style=\"font-size:10px;color:#666;\">BigQuery - PySpark - BI</span>"
add_vertex("ds", ds_val,
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#E8DAEF;strokeColor=#8E44AD;strokeWidth=2;shadow=1;fontSize=11;fontFamily=Helvetica;arcSize=10;align=center;verticalAlign=middle",
    850, 500, 140, 60)

add_edge("a10", "endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#8E44AD;dashed=1", "cur", "ds")

tt_val = '<span style="background-color:#E8F8F5;padding:4px 8px;border-radius:4px;font-size:10px;">pandas</span> <span style="background-color:#E8F8F5;padding:4px 8px;border-radius:4px;font-size:10px;">numpy</span> <span style="background-color:#E8F8F5;padding:4px 8px;border-radius:4px;font-size:10px;">pyarrow</span>'
add_vertex("tt", tt_val,
    "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontFamily=Helvetica;fontSize=11",
    300, 565, 250, 30)

gt_val = '<span style="background-color:#E8DAEF;padding:4px 8px;border-radius:4px;font-size:10px;">gcp</span> <span style="background-color:#E8DAEF;padding:4px 8px;border-radius:4px;font-size:10px;">azure</span> <span style="background-color:#E8DAEF;padding:4px 8px;border-radius:4px;font-size:10px;">bigquery</span> <span style="background-color:#E8DAEF;padding:4px 8px;border-radius:4px;font-size:10px;">pyspark</span> <span style="background-color:#E8DAEF;padding:4px 8px;border-radius:4px;font-size:10px;">airflow</span>'
add_vertex("gt", gt_val,
    "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontFamily=Helvetica;fontSize=11",
    830, 565, 210, 30)

add_vertex("ft", "Generado con draw.io - Pipeline ETL con Python y Pandas",
    "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontFamily=Helvetica;fontSize=10;fontColor=#BDC3C7",
    300, 630, 600, 20)

for etype, eid, val, style, x, y, w, h, src, tgt in elements:
    attrs = {"id": eid, "parent": "1"}
    if val:
        attrs["value"] = val
    attrs["style"] = style
    if etype == "v":
        attrs["vertex"] = "1"
    else:
        attrs["edge"] = "1"

    cell = ET.SubElement(root, "mxCell", attrs)
    geo = ET.SubElement(cell, "mxGeometry")
    if etype == "v":
        geo.set("x", str(x))
        geo.set("y", str(y))
        geo.set("width", str(w))
        geo.set("height", str(h))
        geo.set("as", "geometry")
    else:
        geo.set("width", "50")
        geo.set("relative", "1")
        geo.set("as", "geometry")

xml_str = minidom.parseString(ET.tostring(mxfile, encoding="unicode")).toprettyxml(indent="  ")
lines = xml_str.split('\n')
while lines and lines[0].strip().startswith('<?xml'):
    lines = lines[1:]
xml_str = '\n'.join(lines).strip()

with open("docs/diagrama_arquitectura.drawio", "w", encoding="utf-8") as f:
    f.write(xml_str)

import os
print(f"drawio generado: {os.path.getsize('docs/diagrama_arquitectura.drawio')} bytes")
print(f"Celdas: {len(elements)}")
print(f"Coordenadas: X=20..990, Y=10..650")
print(f"dx=0, dy=0")
print("OK - abrir en https://app.diagrams.net")
