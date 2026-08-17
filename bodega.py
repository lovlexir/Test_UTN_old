import sqlite3
from datetime import datetime


# Conectar a la base de datos
conn = sqlite3.connect('beberemos.db')
cursor = conn.cursor()

# Crear tablas si no existen
cursor.execute('''
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL CHECK(categoria IN ('cliente', 'repositor', 'supervisor')),
    contraseña TEXT NOT NULL
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS vinos (
    bodega TEXT NOT NULL,
    marca TEXT NOT NULL,
    tipo TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    precio REAL NOT NULL
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS compras (
    id TEXT PRIMARY KEY,
    cliente INTEGER NOT NULL,
    marca TEXT NOT NULL,
    tipo TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    FOREIGN KEY(cliente) REFERENCES usuarios(id)
)''')

# Funciones del programa
def registrar_usuario():
    nombre = input("Ingrese su nombre: ")
    contraseña = input("Ingrese su contraseña: ")
    categoria = "cliente"
    cursor.execute("INSERT INTO usuarios (nombre, categoria, contraseña) VALUES (?, ?, ?)", (nombre, categoria, contraseña))
    conn.commit()
    print("Usuario registrado.")

def listar_stock():
    cursor.execute("SELECT * FROM vinos")
    vinos = cursor.fetchall()
    for vino in vinos:
        print(vino)

def comprar():
    marca = input("Ingrese la marca: ")
    tipo = input("Ingrese el tipo: ")
    cantidad = int(input("Ingrese la cantidad: "))
    cursor.execute("SELECT * FROM vinos WHERE marca=? AND tipo=? AND cantidad>=?", (marca, tipo, cantidad))
    vino = cursor.fetchone()
    if vino:
        # Actualizar tabla vinos
        nueva_cantidad = vino[3] - cantidad
        cursor.execute("UPDATE vinos SET cantidad=? WHERE marca=? AND tipo=?", (nueva_cantidad, marca, tipo))
        # Insertar en tabla compras
        id_compra = datetime.now().strftime("%Y%m%d%H%M%S")
        cursor.execute("INSERT INTO compras (id, cliente, marca, tipo, cantidad) VALUES (?, ?, ?, ?, ?)", (id_compra, 1, marca, tipo, cantidad))
        conn.commit()
        print("Compra realizada con éxito.")
    else:
        print("No hay suficiente stock.")

def menu_principal():
    while True:
        print("1. Ingresar\n2. Registrarse\n3. Informar un problema\n4. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            ingresar()
            pass
        elif opcion == "2":
            registrar_usuario()
        elif opcion == "3":
            # Aquí iría la lógica para informar un problema
            pass
        elif opcion == "4":
            print("Gracias por visitarnos.")
            break
        else:
            print("Opción no válida.")

# Ejecutar el programa
menu_principal()

# Cerrar la conexión a la base de datos
conn.close()
