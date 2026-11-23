# Requisitos de la imagen: Dataset Chicago Crimes 2025

Documento de especificación previo a la generación de la imagen (slide infográfica de presentación del dataset).

---

## 1. Objetivo

Generar **una única imagen/slide** (formato 16:9, 1920×1080 px) que presente el dataset *Chicago Crimes 2025* con la misma estructura que la imagen de ejemplo (*Inside Airbnb – Dataset Buenos Aires*), pero con un **estilo más moderno** y una **ambientación temática de crímenes**.

## 2. Estructura de referencia (a replicar del ejemplo)

De arriba hacia abajo, con separadores finos entre bloques:

1. **Encabezado**: logo/nombre de la fuente a la izquierda + título grande centrado.
2. **Descripción** del dataset (párrafo centrado).
3. **Fila de métricas**: observaciones (izquierda) y cantidad de variables con desglose (derecha).
4. **Fila de tipos de variables**: numéricas (izquierda) y categóricas (derecha), cada una con su ícono.
5. **Bloque inferior**: "Curiosidades" (izquierda, ícono de lupa) y "Desafíos del dataset" (derecha, ícono de advertencia, **vacía por ahora**).
6. **Silueta del skyline** abajo a la derecha (en el ejemplo, ciudad de Buenos Aires → acá, Chicago).

> Nota: el ejemplo tiene el cartel amarillo "EJEMPLO"; **no** debe incluirse.

## 3. Estilo visual

- **Moderno / dark mode**: fondo oscuro (azul noche / casi negro `#0B1220`), tarjetas con efecto *glassmorphism* (semitransparentes, bordes redondeados, borde fino luminoso).
- **Paleta**:
  - Fondo: `#0B1220` → `#111B2E` (degradado).
  - Acento principal: azul policial `#2F6BFF`.
  - Acento secundario: rojo sirena `#FF3B4E`.
  - Acento de alerta/curiosidades: amarillo cinta policial `#FFC531`.
  - Texto: blanco `#FFFFFF` y gris claro `#B8C2D6`.
- **Tipografía**: sans-serif moderna y limpia (Inter / Poppins / Montserrat). Títulos en negrita, cifras clave en tamaño grande, nombres de variables en cursiva o monoespaciada ligera.
- **Íconos**: estilo línea/flat uniforme, coherentes entre sí (ver sección 5).
- **Jerarquía clara**: título > cifras clave > subtítulos > listados.
- Buen **contraste** y legibilidad; márgenes generosos; nada de texto sobre zonas ruidosas de la imagen de fondo.

## 4. Imagen de fondo temática

- **Skyline nocturno de Chicago** (con la silueta de la Willis Tower y el John Hancock Center) en tono azul oscuro, ocupando la parte inferior; se usa como elemento análogo a la silueta del ejemplo.
- Ambientación policial/criminal **sutil** (baja opacidad, ~15–25 %), sin tapar el texto:
  - Luces de sirena rojas y azules difuminadas (*bokeh*) en las esquinas superiores.
  - Cinta de escena del crimen amarilla ("CRIME SCENE – DO NOT CROSS") en diagonal en una esquina o como separador decorativo.
  - Huella dactilar y/o mapa de calles de Chicago en marca de agua semitransparente.
- Sin sangre, armas ni imágenes violentas explícitas: tono **analítico/forense**, no sensacionalista.

## 5. Imágenes e íconos contextuales

| Bloque | Ícono sugerido |
|---|---|
| Observaciones | Carpeta de expediente / portapapeles de caso |
| Variables | Pila de capas (layers) |
| Variables numéricas | Gráfico de barras |
| Variables categóricas | Etiqueta / tag |
| Curiosidades | Lupa de investigador |
| Desafíos | Triángulo de advertencia |
| Encabezado | Placa/insignia (badge) de policía + estrella de la bandera de Chicago |

## 6. Contenido textual (en español, respetar ortografía y acentos)

### Encabezado
- **Fuente**: *City of Chicago – Data Portal* (en lugar del logo "Inside Airbnb"; usar solo texto, sin copiar logos oficiales).
- **Título**: **Dataset Chicago Crimes 2025** ("Crimes" resaltado en rojo)
- Sin cartel "AÑO 2025" a la derecha del encabezado.

### Descripción
> El dataset contiene información registrada durante el año 2025 sobre los crímenes cometidos en los distintos distritos de Chicago, el ámbito en que ocurrieron y si finalmente terminaron en un arresto o no.

### Métricas principales
- **238.163** observaciones
- **22** variables
  - 15 categóricas
  - 7 cuantitativas

### Variables numéricas
`X Coordinate`, `Y Coordinate`, `Latitude`, `Longitude`, `Year`, `Date`, `Updated On`

### Variables categóricas
`ID`, `Case Number`, `Block`, `IUCR`, `Primary Type`, `Description`, `Location Description`, `Arrest`, `Domestic`, `Beat`, `District`, `Ward`, `Community Area`, `FBI Code`, `Location`

### Curiosidades
- Solo el **16,1 %** de los crímenes registrados terminó en arresto (cifra destacada en grande, amarillo).
- Entre los delitos con arresto, el más frecuente fue **Battery** (agresión física), que además representa el **17,9 %** del total de crímenes (42.664 de 238.163).

### Desafíos del dataset
*(Sección vacía: contenido a definir. En la imagen se muestra la tarjeta con título e ícono, sin items.)*

---

## 7. Distribución sugerida del layout (1920×1080)

```
+--------------------------------------------------------------+
| [Fuente / badge]        DATASET CHICAGO CRIMES 2025          |
|--------------------------------------------------------------|
|              Párrafo descriptivo (centrado)                  |
|--------------------------------------------------------------|
| [carpeta] 238.163 Observaciones | [capas] 22 Variables       |
|                                 |   • 15 Categóricas         |
|                                 |   • 7 Cuantitativas        |
|--------------------------------------------------------------|
| [barras] Variables numéricas    | [tag] Variables categóricas|
|--------------------------------------------------------------|
| [lupa] Curiosidades             | [alerta] Desafíos (vacío)  |
|  16,1% terminó en arresto       |                            |
|  Battery más frecuente, 17,9%   |                            |
| [cinta CRIME SCENE]    (skyline Chicago de fondo, a la derecha) |
+--------------------------------------------------------------+
```

## 8. Restricciones

- Todo el texto en **español**, con tildes y caracteres especiales correctos.
- Cifras con **separador de miles con punto** (238.163) y **coma decimal** (16,1 %).
- Nombres de variables en su forma original (inglés), sin traducir.
- Sin logos oficiales ni marcas registradas; sin cartel "EJEMPLO".
- Salida: página HTML de 1920×1080 px (`chicago_crimes_2025.html`), de la cual se toma una captura de pantalla como imagen final.

## 9. Decisiones tomadas

- No se incluye el dato extra de `Theft`.
- Se mantiene la clasificación original: 15 categóricas / 7 cuantitativas (`Date` y `Updated On` figuran como numéricas).
- Fondo oscuro.
- La sección "Desafíos del dataset" queda vacía, a completar; se eliminó el cartel "AÑO 2025".

## 10. Implementación

Archivo final: `chicago_crimes_2025.html` (HTML/CSS/SVG autocontenido, 1920×1080; la fuente Inter se carga desde Google Fonts).
