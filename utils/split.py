"""División en train y test compartida por todo el grupo (sección 4.2)."""
from sklearn.model_selection import train_test_split

from utils.datos import COLUMNAS_DESCARTADAS

SEMILLA = 42
TAMANIO_TEST = 0.2


def dividir_datos(df):
    """Descarta COLUMNAS_DESCARTADAS y divide en train y test (80/20),
    estratificado por Arrest y con semilla fija.

    Devuelve X_train, X_test, y_train, y_test. Se hace antes de imputar,
    codificar o escalar: esas transformaciones se ajustan solo con train."""
    df = df.drop(columns=COLUMNAS_DESCARTADAS)
    df["Arrest"] = df["Arrest"].astype(bool)
    X = df.drop(columns="Arrest")
    y = df["Arrest"]
    return train_test_split(X, y, test_size=TAMANIO_TEST, stratify=y, random_state=SEMILLA)
