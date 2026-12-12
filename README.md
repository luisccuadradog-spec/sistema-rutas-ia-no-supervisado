# Segmentación Operativa del Metro de Medellín (Aprendizaje No Supervisado)

Este proyecto corresponde a la **Actividad 4** y cierra la evolución del sistema inteligente de transporte masivo (`sistema-rutas-ia`). Tras abordar búsqueda heurística A* y clasificación supervisada, este módulo aplica **Aprendizaje No Supervisado** mediante agrupamiento **K-Means** sobre datos abiertos **GTFS** del Metro de Medellín (SITVA).

## Objetivo
Segmentar las **37 estaciones** de la **Línea A**, **Línea B** y **Tranvía de Ayacucho** en grupos operativos homogéneos sin etiquetas previas, identificando nodos troncales, estaciones intermedias y tramos periféricos.

## Archivos del Repositorio
* `dataset_gtfs_medellin.csv`: Muestra limpia de 2,500 registros horarios del sistema GTFS.
* `main.py`: Script en Python que construye los perfiles por estación, estandariza variables, evalúa el número óptimo de clústeres ($K=3$) y ejecuta una consola interactiva.
* `Descripcion_Datos.md`: Detalle de la fuente GTFS y de las variables numéricas empleadas en el agrupamiento.
* `Pruebas_Modelo.md`: Validación mediante Inercia, Coeficiente de Silueta, centroides y pruebas funcionales.

## Instalación y Uso
1. Clonar el proyecto:
   ```bash
   git clone https://github.com
   cd sistema-rutas-ia-no-supervisado
   ```
2. Instalar librerías:
   ```bash
   pip install pandas scikit-learn
   ```
3. Ejecutar el análisis:
   ```bash
   python main.py
   ```
