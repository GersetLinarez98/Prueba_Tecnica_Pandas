from matplotlib.ticker import FuncFormatter
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

def reporte():
    print("Analizando documento...")
    ventas = pd.read_csv("ventas.csv")

    # Buscar los 3 productos más vendidos
    ventas["total"] = ventas["cantidad"] * ventas["precio_unitario"]
    mas_vendido = ventas.groupby("producto")["cantidad"].sum().reset_index()
    mas_vendido = mas_vendido.sort_values(by="cantidad", ascending=False)
    print("Producto más vendido:")
    print(mas_vendido.head(3))

def exportar():
    conec = sqlite3.connect("ventas.db")
    print("Analizando documento...")
    ventas = pd.read_csv("ventas.csv")
    ventas["total"] = ventas["cantidad"] * ventas["precio_unitario"]
    ventas["fecha"] = pd.to_datetime(ventas["fecha"])

    # Guardar datos
    facturacion_mensual = ventas.groupby(ventas["fecha"].dt.to_period("M"))["total"].sum().reset_index()
    facturacion_mensual["fecha"] = facturacion_mensual["fecha"].dt.to_timestamp()
    facturacion_mensual["mes"] = facturacion_mensual["fecha"].dt.month_name(locale='es_ES')
    print(facturacion_mensual)
    ventas.to_sql("ventas", conec, if_exists="replace", index=False)
    facturacion_mensual.to_sql("facturacion_mensual", conec, if_exists="replace", index=False)

    # Generar grafico
    plt.figure(figsize=(8, 5))
    plt.bar(facturacion_mensual["mes"], facturacion_mensual["total"], color='skyblue')
    plt.title("Facturación total por mes")
    plt.xlabel("Mes")
    plt.ylabel("Facturación total")
    plt.gca().yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{int(x):,}".replace(",", ".")))

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("grafico.png")
    conec.close()