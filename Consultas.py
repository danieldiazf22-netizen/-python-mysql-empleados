import mysql.connector
from getpass import getpass

conexion = None
cursor = None

try:
    conexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=getpass("Contraseña de MySQL: "),
        database="mi_db_1"
    )

    cursor = conexion.cursor()

    # Consultar los primeros 5 empleados
    cursor.execute("""
    SELECT Employee_ID, Full_Name, Department, Annual_Salary
    FROM empleados
    WHERE Department = 'IT'
    ORDER BY Employee_ID
    LIMIT 5 """)

    empleados = cursor.fetchall()

    print("PRIMEROS CINCO EMPLEADOS:")

    for empleado in empleados:
        print(empleado)

except mysql.connector.Error as error:
    print("Error:", error)

finally:
    if cursor is not None:
        cursor.close()

    if conexion is not None and conexion.is_connected():
        conexion.close()