import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import questionary

from lib.reportes import exportar, reporte

op = ["Consultar los 3 productos más vendidos", "Exportar CSV y generar grafico", "Salir"]
opcion = questionary.select(
    "¿Qué quieres hacer?",
    choices=op
).ask()

if opcion == op[0]:
    reporte()

if opcion == op[1]:
    exportar()

if opcion == op[2]:
    pass