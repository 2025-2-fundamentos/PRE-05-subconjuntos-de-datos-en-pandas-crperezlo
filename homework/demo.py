import pandas as pd
import os

# Cargar archivo
truck_events = pd.read_csv("files/input/truck_event_text_partition.csv")

# Obtener subconjunto de registros (primeros 10)
truck_events_subset = truck_events.head(10)

# Obtener subconjunto de columnas específicas
specific_columns = truck_events_subset[["driverId", "eventTime", "eventType"]]

# Crear carpeta de salida si no existe
os.makedirs("files/output", exist_ok=True)

# Guardar el resultado en el archivo esperado por el test
specific_columns.to_csv(
    "files/output/specific-columns.csv",
    sep=",",
    header=True,
    index=False
)