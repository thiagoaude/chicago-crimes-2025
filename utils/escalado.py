"""Estandarización compartida por todo el grupo (sección 4.5)."""
from sklearn.preprocessing import StandardScaler


def estandarizar(X_train, X_test, columnas):
    """Estandariza las columnas indicadas (media 0 y desvío 1) sin modificar los originales.

    La media y el desvío se calculan solo con train y se aplican igual a test."""
    X_train, X_test = X_train.copy(), X_test.copy()
    scaler = StandardScaler()
    X_train[columnas] = scaler.fit_transform(X_train[columnas])
    X_test[columnas] = scaler.transform(X_test[columnas])
    return X_train, X_test
