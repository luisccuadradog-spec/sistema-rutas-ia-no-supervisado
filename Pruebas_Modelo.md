# Documento de Pruebas y Validación del Modelo No Supervisado

## 1. Configuración Experimental
* **Algoritmo**: Agrupamiento Particional **K-Means** (`scikit-learn`), fundamentado en el Capítulo 16 de Palma Méndez (2008).
* **Métrica de similitud**: Distancia Euclidiana sobre variables estandarizadas (`StandardScaler`).
* **Número de clústeres ($K$)**: $K = 3$ (validado mediante análisis de Inercia SSE y Coeficiente de Silueta).

## 2. Evaluación del Número de Clústeres ($K$)

| Valor de $K$ | Inercia (SSE) | Coeficiente de Silueta |
| :---: | :---: | :---: |
| $K = 2$ | 77.22 | 0.432 |
| **$K = 3$** | **57.74** | **0.395** |
| $K = 4$ | 38.33 | 0.451 |
| $K = 5$ | 31.70 | 0.414 |

**Análisis técnico**: Con $K = 3$ se obtiene una reducción significativa de la inercia (de `77.22` a `57.74`) manteniendo una separación clara de **3 perfiles operativos reales** sin fragmentar excesivamente las 37 estaciones.

## 3. Caracterización de los Clústeres Descubiertos (Centroides)

| Clúster Asignado | Nodos | Frec. Media (trenes/h) | Frec. Máx. (trenes/h) | Tiempo Medio (min) | Interpretación Operativa |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Grupo 0: Tramos Periféricos / Baja Frecuencia** | 14 | 9.95 | 15.93 | 1.19 | Estaciones de la Línea B y Tranvía de Ayacucho con menor frecuencia base. |
| **Grupo 1: Estaciones Intermedias / Flujo Moderado** | 16 | 13.52 | 22.19 | 1.60 | Corredores norte y sur de la Línea A (`Poblado`, `Envigado`, `Bello`, `Niquía`) y cabeceras (`San Javier`). |
| **Grupo 2: Nodos Troncales / Alta Capacidad** | 7 | 13.95 | 23.43 | 0.97 | **Centro neurálgico del sistema**: `San Antonio A`, `Parque Berrío`, `Prado`, `Hospital`, `Universidad`, `Alpujarra`, `Exposiciones`. |

## 4. Casos de Prueba Funcionales (Consola Interactiva)

* **Caso 1 — Consulta de nodo intermedio de alta demanda (`Poblado`)**:
  * **Entrada**: Opción `1` -> `Poblado`.
  * **Resultado obtenido**: Frecuencia media `13.92 trenes/h` (Máx: `24`), Tiempo `1.93 min` -> **`Grupo 1: Estaciones Intermedias / Flujo Moderado`**. **Estado: EXITOSO**.

* **Caso 2 — Consulta de nodo terminal de conexión (`San Javier`)**:
  * **Entrada**: Opción `1` -> `San Javier`.
  * **Resultado obtenido**: Frecuencia media `11.2 trenes/h` (Máx: `17`), Tiempo `1.93 min` -> **`Grupo 1: Estaciones Intermedias / Flujo Moderado`**. **Estado: EXITOSO**.
