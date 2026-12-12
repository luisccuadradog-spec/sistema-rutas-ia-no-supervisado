# Descripción de la Fuente de Datos y Transformación (Aprendizaje No Supervisado)

## 1. Origen de los Datos
Los datos provienen del paquete oficial de **Datos Abiertos GTFS (General Transit Feed Specification)** del Sistema Integrado de Transporte del Valle de Aburrá (**SITVA - Metro de Medellín**).

Para este ejercicio de agrupamiento se partió del dataset procesado **`dataset_gtfs_medellin.csv`** (2,500 registros horarios extraídos de las tablas `routes.txt`, `stops.txt`, `trips.txt`, `calendar.txt` y `stop_times.txt`) y se realizó una **agregación por estación y línea**, obteniendo **37 nodos operativos únicos** sin etiquetas previas (`unlabeled data`).

## 2. Variables Construidas para el Clustering (K-Means)
Dado que el aprendizaje no supervisado busca descubrir estructuras ocultas sin una variable objetivo ($y$), se construyeron **4 variables numéricas continuas** que describen el perfil operativo de cada estación, estandarizadas mediante **Z-score (`StandardScaler`)** para evitar sesgos de escala en el cálculo de distancias euclidianas:

| Variable | Tipo | Rol en el Modelo | Descripción |
| :--- | :--- | :--- | :--- |
| `linea` | Categórica | Identificador (Excluida en $X$) | Línea a la que pertenece el nodo (`Línea A`, `Línea B`, `Tranvía Ayacucho`). |
| `estacion` | Categórica | Identificador (Excluida en $X$) | Nombre normalizado de la estación (37 estaciones en total). |
| `frecuencia_media` | Numérica (Decimal) | Característica ($X_1$) | Promedio de trenes/tranvías por hora que atienden la estación. |
| `frecuencia_maxima` | Numérica (Entero) | Característica ($X_2$) | Capacidad máxima programada (trenes/hora) en franjas de alta demanda. |
| `tiempo_tramo_min` | Numérica (Decimal) | Característica ($X_3$) | Tiempo promedio de desplazamiento hacia la siguiente estación en minutos. |
| `proporcion_hora_pico` | Numérica (Decimal) | Característica ($X_4$) | Proporción de servicios operados durante horas pico (`6-8` AM y `17-19` PM). |
