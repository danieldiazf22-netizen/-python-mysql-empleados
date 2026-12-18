import pandas as pd
from pathlib import Path

# Buscar el Excel en la carpeta del programa
ruta = Path(__file__).resolve().parent / "data1.xlsx"

# Leer los datos
df = pd.read_excel(ruta, sheet_name="Data")

# Mostrar las columnas originales
print("COLUMNAS ORIGINALES:")
print(df.columns.tolist())

# Eliminar Country y City
df = df.drop(columns=["Country", "City"])

# Mostrar las columnas restantes
print("\nCOLUMNAS DESPUES DE LA MODIFICACION:")
print(df.columns.tolist())

# Mostrar la cantidad de empleados
print("\nTOTAL DE EMPLEADOS:", len(df))

# Mostrar los primeros cinco empleados
print("\nPRIMEROS CINCO EMPLEADOS:")
print(df.head())


