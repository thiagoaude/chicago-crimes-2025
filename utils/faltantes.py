"""Tratamiento de valores faltantes compartido por todo el grupo (sección 4.3)."""

SIN_DATO = "SIN DATO"
COLUMNAS_MODA = ["Ward", "Community Area"]
COLUMNAS_COORDENADAS = ["Latitude", "Longitude"]


def imputar_faltantes(X_train, X_test):
    """Imputa los faltantes de X_train y X_test sin modificar los originales.

    - Location Description: constante 'SIN DATO'.
    - Ward y Community Area: moda de train. Los 0 (sin ubicación) no se tocan.
    - Latitude y Longitude: mediana de train del Beat de cada fila.

    Los valores se calculan solo con train y se aplican igual a test."""
    X_train, X_test = X_train.copy(), X_test.copy()

    for X in (X_train, X_test):
        if SIN_DATO not in X["Location Description"].cat.categories:
            X["Location Description"] = X["Location Description"].cat.add_categories(SIN_DATO)
        X["Location Description"] = X["Location Description"].fillna(SIN_DATO)

    for col in COLUMNAS_MODA:
        moda = X_train[col].mode()[0]
        for X in (X_train, X_test):
            X[col] = X[col].fillna(moda)

    for col in COLUMNAS_COORDENADAS:
        mediana_por_beat = X_train.groupby("Beat", observed=True)[col].median()
        for X in (X_train, X_test):
            X[col] = X[col].fillna(X["Beat"].map(mediana_por_beat).astype(float))

    return X_train, X_test
