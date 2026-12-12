# main.py
# Modelo de Aprendizaje No Supervisado: Agrupamiento (K-Means)
# Segmentación operativa de estaciones del Metro de Medellín (Datos Abiertos GTFS)

import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def limpiar_nombre_estacion(nombre):
    """Extrae el nombre corto de la estación."""
    nombre = str(nombre)
    if "_" in nombre:
        return nombre.split("_")[0].strip()
    for separador in [" Cra.", " Cll.", " Dg.", " Av."]:
        if separador in nombre:
            return nombre.split(separador)[0].strip()
    return nombre.strip()

def construir_perfiles_estaciones(ruta_csv="dataset_gtfs_medellin.csv"):
    """Agrupa los registros GTFS por estación para crear perfiles operativos sin etiquetas."""
    df = pd.read_csv(ruta_csv)
    df["estacion"] = df["estacion_origen"].apply(limpiar_nombre_estacion)

    # Extraer métricas numéricas por estación (Aprendizaje No Supervisado: sin variable objetivo y)
    perfiles = (
        df.groupby(["linea", "estacion"])
        .agg(
            frecuencia_media=("frecuencia_hora", "mean"),
            frecuencia_maxima=("frecuencia_hora", "max"),
            tiempo_tramo_min=("tiempo_promedio_min", "mean"),
            proporcion_hora_pico=("es_hora_pico", "mean"),
            registros_observados=("hora_dia", "count"),
        )
        .reset_index()
    )

    perfiles["frecuencia_media"] = perfiles["frecuencia_media"].round(2)
    perfiles["tiempo_tramo_min"] = perfiles["tiempo_tramo_min"].round(2)
    perfiles["proporcion_hora_pico"] = perfiles["proporcion_hora_pico"].round(3)

    return df, perfiles

def evaluar_numero_clusters(X_escalado):
    """Evalúa K entre 2 y 5 mediante Inercia (Codo) y Coeficiente de Silueta."""
    print("--- EVALUACIÓN DE NÚMERO ÓPTIMO DE CLÚSTERES (K) ---")
    resultados_k = []
    for k in range(2, 6):
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        etiquetas = km.fit_predict(X_escalado)
        inercia = km.inertia_
        silueta = silhouette_score(X_escalado, etiquetas)
        resultados_k.append((k, inercia, silueta))
        print(f" K = {k} | Inercia (SSE): {inercia:7.2f} | Coeficiente de Silueta: {silueta:.3f}")
    print()

def entrenar_modelo_kmeans(perfiles, k_optimo=3):
    features = [
        "frecuencia_media",
        "frecuencia_maxima",
        "tiempo_tramo_min",
        "proporcion_hora_pico",
    ]
    X = perfiles[features]

    # Estandarización Z-score (esencial para distancias euclidianas en K-Means)
    escalador = StandardScaler()
    X_escalado = escalador.fit_transform(X)

    evaluar_numero_clusters(X_escalado)

    # Entrenamiento final con K = 3
    kmeans = KMeans(n_clusters=k_optimo, random_state=42, n_init=10)
    perfiles["cluster_id"] = kmeans.fit_predict(X_escalado)

    # Ordenar clústeres de menor a mayor frecuencia media para asignar nombres interpretables
    orden_clusters = (
        perfiles.groupby("cluster_id")["frecuencia_media"]
        .mean()
        .sort_values()
        .index.tolist()
    )

    nombres_grupos = {
        orden_clusters[0]: "Grupo 0: Tramos Periféricos / Baja Frecuencia",
        orden_clusters[1]: "Grupo 1: Estaciones Intermedias / Flujo Moderado",
        orden_clusters[2]: "Grupo 2: Nodos Troncales / Alta Capacidad",
    }
    perfiles["perfil_operativo"] = perfiles["cluster_id"].map(nombres_grupos)

    silueta_final = silhouette_score(X_escalado, perfiles["cluster_id"])
    return kmeans, escalador, perfiles, silueta_final, nombres_grupos

def mostrar_resultados(df_raw, perfiles, silueta_final):
    print("=" * 72)
    print("  MODELO NO SUPERVISADO: AGRUPAMIENTO K-MEANS (METRO DE MEDELLÍN)")
    print("=" * 72)
    print(f"Registros GTFS procesados     : {len(df_raw)}")
    print(f"Estaciones/Nodos segmentados  : {len(perfiles)}")
    print(f"Algoritmo                     : K-Means (Distancia Euclidiana, K=3)")
    print(f"Coeficiente de Silueta global : {silueta_final:.3f}\n")

    print("--- CARACTERIZACIÓN DE LOS CLÚSTERES DESCUBIERTOS (CENTROIDES) ---")
    resumen = (
        perfiles.groupby("perfil_operativo")
        .agg(
            cantidad_estaciones=("estacion", "count"),
            frec_media_trenes_h=("frecuencia_media", "mean"),
            frec_max_trenes_h=("frecuencia_maxima", "mean"),
            tiempo_medio_min=("tiempo_tramo_min", "mean"),
        )
        .round(2)
    )
    print(resumen, "\n")

    print("--- DISTRIBUCIÓN DE ESTACIONES POR CLÚSTER ---")
    for grupo, datos_grupo in perfiles.groupby("perfil_operativo"):
        lista_est = [f"{r['estacion']} ({r['linea']})" for _, r in datos_grupo.iterrows()]
        print(f"\n* {grupo} [{len(lista_est)} nodos]:")
        print("  " + ", ".join(lista_est))
    print()

def consulta_interactiva(perfiles, kmeans, escalador, nombres_grupos):
    print("=" * 72)
    print("  MODO INTERACTIVO: CONSULTA DE SEGMENTACIÓN DE ESTACIONES")
    print("=" * 72)

    while True:
        opcion = input("\n¿Desea consultar una estación o simular un perfil? (1: Buscar estación | 2: Simular | n: Salir): ").strip().lower()
        if opcion == "n":
            print("Finalizando ejecución del modelo no supervisado.")
            break

        elif opcion == "1":
            nombre = input("Ingrese el nombre de la estación (ej. Poblado, San Javier, Oriente): ").strip()
            coincidencias = perfiles[perfiles["estacion"].str.lower() == nombre.lower()]
            if coincidencias.empty:
                print("[AVISO] Estación no encontrada. Intente con otro nombre de la lista superior.")
            else:
                for _, fila in coincidencias.iterrows():
                    print("-" * 55)
                    print(f" Estación         : {fila['estacion']} ({fila['linea']})")
                    print(f" Frecuencia media : {fila['frecuencia_media']} trenes/h (Máx: {fila['frecuencia_maxima']})")
                    print(f" Tiempo promedio  : {fila['tiempo_tramo_min']} min")
                    print(f" CLÚSTER ASIGNADO : >>> {fila['perfil_operativo']} <<<")
                    print("-" * 55)

        elif opcion == "2":
            try:
                f_med = float(input("Frecuencia media de trenes por hora (ej. 12.5): ").strip())
                f_max = float(input("Frecuencia máxima en hora pico (ej. 22): ").strip())
                t_min = float(input("Tiempo promedio del tramo en minutos (ej. 1.8): ").strip())
                r_pico = float(input("Proporción de viajes en hora pico (0.0 a 1.0, ej. 0.35): ").strip())

                nuevo = pd.DataFrame([{
                    "frecuencia_media": f_med,
                    "frecuencia_maxima": f_max,
                    "tiempo_tramo_min": t_min,
                    "proporcion_hora_pico": r_pico,
                }])
                nuevo_esc = escalador.transform(nuevo)
                cluster_pred = kmeans.predict(nuevo_esc)[0]
                print("-" * 55)
                print(f" CLÚSTER ASIGNADO : >>> {nombres_grupos[cluster_pred]} <<<")
                print("-" * 55)
            except ValueError:
                print("[ERROR] Ingrese valores numéricos válidos.")

if __name__ == "__main__":
    df_gtfs, df_perfiles = construir_perfiles_estaciones()
    modelo_km, scaler, df_segmentado, silueta, mapa_nombres = entrenar_modelo_kmeans(df_perfiles, k_optimo=3)
    mostrar_resultados(df_gtfs, df_segmentado, silueta)
    consulta_interactiva(df_segmentado, modelo_km, scaler, mapa_nombres)
