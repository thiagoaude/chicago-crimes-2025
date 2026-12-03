"""Feature engineering de la sección 5 (05_feature_engineering.ipynb), para reutilizar en las secciones siguientes."""
import numpy as np
import pandas as pd
from sklearn.preprocessing import TargetEncoder

from utils.escalado import estandarizar

CORTES_HORA = [0, 6, 12, 18, 24]
ETIQUETAS_FRANJA = ['madrugada', 'mañana', 'tarde', 'noche']

FEATURES = [
    'hora_sin', 'hora_cos', 'mes_sin', 'mes_cos', 'dia_semana_sin', 'dia_semana_cos',
    'primary_type_te', 'lugar_te', 'community_area_te',
    'Domestic', 'es_hora_cero', 'franja_horaria_cod',
]


def crear_features(X):
    """Crea hora, mes, día de la semana y la marca de registros a las 00:00 exactas a partir de Date."""
    X = X.copy()
    X['hora'] = X['Date'].dt.hour
    X['mes'] = X['Date'].dt.month
    X['dia_semana'] = X['Date'].dt.day_of_week
    X['es_hora_cero'] = (X['Date'].dt.hour == 0) & (X['Date'].dt.minute == 0)
    return X


def preparar_features(X_train, X_test, y_train):
    """Aplica la sección 5 completa con la creación, discretización, codificación y estandarización.

    Todo lo que aprende de los datos (lugares frecuentes, target encoding, escalado)
    se ajusta solo con train y se aplica igual a test. Devuelve X_train y X_test con
    todas las columnas. Las del modelo están en FEATURES."""
    X_train = crear_features(X_train)
    X_test = crear_features(X_test)

    lugar_train = X_train['Location Description'].astype(object).fillna('SIN DATO')
    conteo = lugar_train.value_counts()
    frecuentes = conteo[conteo >= 500].index

    for X in (X_train, X_test):
        X['franja_horaria'] = pd.cut(X['hora'], bins=CORTES_HORA, labels=ETIQUETAS_FRANJA, right=False)

        for col, periodo in {'hora': 24, 'mes': 12, 'dia_semana': 7}.items():
            X[f'{col}_sin'] = np.sin(2 * np.pi * X[col] / periodo)
            X[f'{col}_cos'] = np.cos(2 * np.pi * X[col] / periodo)

        for col in ['Domestic', 'es_hora_cero']:
            X[col] = X[col].astype(bool).astype(int)
        X['franja_horaria_cod'] = X['franja_horaria'].cat.codes

        lugar = X['Location Description'].astype(object).fillna('SIN DATO')
        X['lugar_agrupado'] = lugar.where(lugar.isin(frecuentes), 'OTROS')

    columnas = ['Primary Type', 'lugar_agrupado', 'Community Area']
    nuevas = ['primary_type_te', 'lugar_te', 'community_area_te']

    encoder = TargetEncoder(target_type='binary', random_state=42)
    X_train[nuevas] = encoder.fit_transform(X_train[columnas].astype(str), y_train)
    X_test[nuevas] = encoder.transform(X_test[columnas].astype(str))

    return estandarizar(X_train, X_test, nuevas + ['franja_horaria_cod'])
