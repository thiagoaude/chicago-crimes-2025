"""Carga del dataset de Chicago Crimes 2025 con los mismos ajustes de tipos
que se hicieron en la sección 1."""
import locale
from pathlib import Path

import pandas as pd

locale.setlocale(locale.LC_TIME, "C")  # fechas en inglés (AM/PM), en cualquier PC

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "raw" / "Crimes_-_2025_20261021.csv"

NUMERICAS = ["X Coordinate", "Y Coordinate", "Latitude", "Longitude"]
CATEGORICAS = ["Block", "Primary Type", "Description", "Location Description", "Arrest",
               "Domestic", "Beat", "District", "Ward", "Community Area", "FBI Code", "Location"]

# Columnas descartadas en la sección 4.1, limpieza general (04_preprocesamiento.ipynb)
COLUMNAS_DESCARTADAS = ["Year", "ID", "Case Number", "Location", "X Coordinate", "Y Coordinate",
                        "Updated On", "IUCR", "Description", "FBI Code", "Block", "District"]


def cargar_datos():
    """Lee el CSV y aplica los tipos definidos en la sección 1."""
    df = pd.read_csv(DATA_PATH, dtype={"District": str, "Beat": str, "IUCR": str})
    dtype_map = {col: "float64" for col in NUMERICAS}
    dtype_map.update({col: "category" for col in CATEGORICAS})
    df = df.astype(dtype_map)
    df["Date"] = pd.to_datetime(df["Date"], format="%m/%d/%Y %I:%M:%S %p")
    return df
