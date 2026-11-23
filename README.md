# Crímenes reportados en Chicago (2025)

Trabajo integrador de **Análisis de Datos** — CEIA (FIUBA), 5º bimestre 2026.

EDA completo y preparación del dataset para un problema de ML supervisado
(no se entrena el modelo). Consigna: [`docs/consigna.pdf`](docs/consigna.pdf).

## Estructura

```
├── data/raw/          # CSV original
├── notebooks/
│   ├── tp_integrador.ipynb   # notebook principal del trabajo
│   └── eda_inicial.ipynb     # exploración inicial (AG1)
├── infografia/        # infografía y presentación de entrega
├── docs/              # consigna y especificación de la infografía
└── requirements.txt
```

## Cómo correrlo

1. Descargar el dataset *Crimes - 2025* del
   [Chicago Data Portal](https://data.cityofchicago.org/) (export CSV) y guardarlo como
   `data/raw/Crimes_-_2025_20261021.csv`.
2. Crear el entorno e instalar dependencias:
   ```bash
   uv venv --python 3.11
   uv pip install -r requirements.txt
   ```
3. Abrir `notebooks/tp_integrador.ipynb` y correr desde el directorio `notebooks/`.

## Avance

| Sección | Estado |
|---|---|
| 1. Exploración y comprensión de los datos | en curso |
| 2. Visualización | en curso |
| 3. Problema de ML supervisado | pendiente |
| 4. Preprocesamiento y limpieza | pendiente |
| 5. Feature engineering | pendiente |
| 6. Reducción de dimensionalidad | pendiente |

## Entrega

Infografía + este repo público, por formulario: **dom 6/12/2026**. 
Coloquio individual: **mié 9/12**.

## Integrantes

- Juan Sebastian Garcia Ojeda
- Daniel Corbatta
- Thiago Aude Lares
