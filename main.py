

import pandas as pd
import mysql.connector
from pathlib import Path
from getpass import getpass

# 1. Leer el archivo Excel
ruta = Path(__file__).resolve().parent / "data1.xlsx"

df = pd.read_excel(ruta, sheet_name="Data")

# 2. Eliminar las columnas City y Country
df = df.drop(columns=["City", "Country"])

# 3. Convertir los datos en tuplas
filas = list(df.itertuples(index=False, name=None))

# 4. Conectar con MySQL
conexion = None
cursor = None

try:
    conexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=getpass("Introduce tu contraseña de MySQL: "),
        database="mi_db_1"
    )

    cursor = conexion.cursor()

    # 5. Insertar los empleados
    consulta = """
    INSERT INTO empleados (
        Employee_ID,
        Full_Name,
        Job_Title,
        Department,
        Business_Unit,
        Gender,
        Ethnicity,
        Age,
        Annual_Salary,
        Bonus
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(consulta, filas)

    # 6. Guardar los cambios
    conexion.commit()

    print("Empleados insertados:", cursor.rowcount)

except mysql.connector.Error as error:
    if conexion is not None:
        conexion.rollback()
    print("Error:", error)

finally:
    if cursor is not None:
        cursor.close()

    if conexion is not None and conexion.is_connected():
        conexion.close()
        print("Conexión cerrada")