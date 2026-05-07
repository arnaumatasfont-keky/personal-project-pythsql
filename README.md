# World Happiness & Population Data Integration

## 1. Introduction
Este proyecto nace de la curiosidad por entender si la felicidad de un país, entre otros factores como la corrupción, la percepción de libertad...están directamente relacionada con factores demográficos, como la población, el continente o la extensión.

## 2. Description of the Data and Data Sources
He utilizado dos fuentes de datos principales:
**World Happiness Report 2023 (CSV local descargado de un dataset):** Contiene indicadores de felicidad, apoyo social, esperanza de vida y corrupción para más de 130 países
**REST Countries API (JSON online):** Fuente de datos en tiempo real que nos proporciona la región geográfica, la población total y la extensión territorial (área) de cada país

## 3. Research Questions and Conclusions
Durante el análisis se plantearon cüestiones como:
-¿Existe un ranking de felicidad, no por paises, sinó por continentes? -> al cruzar las tablas y hacer las queries pertinentes, vemos que europa y oceania lideran la media de felicidad. 
-¿Influye la densidad poblacional o la cantidad de población directa de un país en la percepción de corrupción? Podría ser que paises pequeños, al ser más fácil de gestionar, menos representantes políticos etc... que la gente tubiera menor percepción de corrupción? -> Según los resultados, no, no hay relación alguna, así que creo la corrupción dependerá de factores a lo mejor más económicos que demográficos per ser.
-¿La percepción de corrupción tiene variación entre los distintos continentes? -> Vemos que si, África, América y Asia son los continentes con mayor percepción de corrupción. Seguramente, por cuestiones geopolíticas que no entremos a analizar.

## 4. Methodology
El proyecto sigue un flujo **ETL** modularizado:
1. **Cleaning:** Corrección de diferencias de nombres de países entre API y Dataset. Para así garantizar un "merge" perfecto. de países en `data_utils.py`.
2. **Analysis:** Hemos transformado el dataset plano en un Star Schema (Modelo de estrella) con una tabla de hechos (fact_happiness) y dos de dimensiones (dim_countries, dim_regions) para optimizar las consultas SQL.
3. **Visualization:** Hemos utilizado un Jupyter Notebook (personal_projectWH.ipynb) para validar visualmente la estructura de los datos y asegurar la integridad antes de la exportación. Y posteriormente, mediante query en sql, hemos obtenido tablas para poder comprovar la vericidad de las hipotésis y preguntas previamente planteadas.

## 5. Main Findings and Insights
Liderazgo Europeo: Los 5 países más felices se encuentran en Europa y que la media de felicidad más alta del mundo también está en este continente.
Densidad Extrema: He identificado que países con densidades de población muy altas no reportan necesariamente peores índices de corrupción.
Corrupción por continente: He observado como sí hay diferencia significativas entre la percepción de corrupción y los distintos continentes.

## 6. Further Questions and Next Steps
Entelazar más data sets para poder encontrar más relaciones con factores como la corrupción o la felicidad.
Poder crear modelos predictivos para entender que ambitos focalizar a nivel político para mejorar el indice de felicidad, o sensación de libertad.

## LINKS
https://www.kaggle.com/code/aycone/world-happiness-2023
https://restcountries.com/
https://docs.google.com/presentation/d/1V8n5fuAnvyxqavgYZUbRzzNAP9Xxvja14xJ2yAYPZWE/edit?usp=sharing PRESENTACIÓN