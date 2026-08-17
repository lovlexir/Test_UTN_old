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

def menu_supervisor():
    while True:
        opcion = mostrar_menu(["Alta de vinos", "Reposición", "Baja de producto", "Alta de usuario", "Salir"])
        #print("1. Alta de vinos\n2. Reposición\n3. Baja\n4. Alta de usuario\n5. Salir")
        #opcion = input("Seleccione una opción: ")
        if opcion == "1":
            alta_vinos()
        elif opcion == "2":
            reposicion_vinos()
        elif opcion == "3":
            baja_vinos()
        elif opcion == "4":
            alta_usuario()
        elif opcion == "5":
            print("Gracias por sus servicios.")
            break
        else:
            print("Opción no válida.")

def reportar_problema():
    print("Contáctese con @lovlexir, a la brevedad será resuelto su problema")

def alta_usuario():
    nombre = input("Ingrese el nombre del usuario: ")
    categoria = input("Ingrese la categoría (cliente, repositor, supervisor): ")
    contraseña = input("Ingrese la contraseña: ")
    cursor.execute("INSERT INTO usuarios (nombre, contraseña) VALUES (?, ?)", (nombre, contraseña))
    conn.commit()
    print("Usuario dado de alta con éxito.")

def recuperar_contraseña():
    nombre = input("Ingrese su nombre de usuario: ")
    cursor.execute("SELECT id FROM usuarios WHERE nombre=?", (nombre,))
    if cursor.fetchone():
        nueva_contraseña = input("Ingrese la nueva contraseña: ")
        cursor.execute("UPDATE usuarios SET contraseña=? WHERE nombre=?", (nueva_contraseña, nombre))
        conn.commit()
        print("Contraseña actualizada con éxito.")
    else:
        print("No se encontró el usuario.")
        
def registrar_usuario():
    nombre = input("Ingrese su nombre: ")
    contraseña = input("Ingrese su contraseña: ")
    categoria = "cliente"
    cursor.execute("INSERT INTO usuarios (nombre, categoria, contraseña) VALUES (?, ?, ?)", (nombre, categoria, contraseña))
    conn.commit()
    print("Usuario registrado.")
    menu_compras()
    
def ingresar():
    nombre = input("Ingrese su nombre: ")
    contraseña = input("Ingrese su contraseña: ")
    cursor.execute("SELECT id, categoria FROM usuarios WHERE nombre=? AND contraseña=?", (nombre, contraseña))
    usuario = cursor.fetchone()
    if usuario:
        print("Ingreso exitoso.")
        if usuario[1] == 'cliente':
            menu_compras()
        elif usuario[1] == 'repositor':
            menu_reponer()
        elif usuario[1] == 'supervisor':
            menu_supervisor()
    else:
        print("Nombre de usuario o contraseña incorrectos.")

def main():
    while True:
        eleccion = mostrar_menu(["Ingresar", "Registrarse", "Recuperar contraseña", "Informar un problema", "Salir"])
        if eleccion == "1":
            ingresar()
        elif eleccion == "2":
            registrar_usuario()
        elif eleccion == "3":
            recuperar_contraseña()
        elif eleccion == "4":
            reportar_problema()
        elif eleccion == "5":
            print("Gracias por visitarnos.")
            break
        else:
            print("Opción no válida.")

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
        nueva_cantidad = vino[3] - cantidad
        cursor.execute("UPDATE vinos SET cantidad=? WHERE marca=? AND tipo=?", (nueva_cantidad, marca, tipo))
        id_compra = datetime.now().strftime("%Y%m%d%H%M%S")
        cursor.execute("INSERT INTO compras (id, cliente, marca, tipo, cantidad) VALUES (?, ?, ?, ?, ?)", (id_compra, 1, marca, tipo, cantidad))
        conn.commit()
        print("Compra realizada con éxito.")
    else:
        print("No hay suficiente stock.")

def menu_compras():
    while True:
        eleccion = mostrar_menu(["Listar vinos", "Comprar", "Salir"])
        #print("1. Listar stock\n2. Comprar\n3. Salir")
        #opcion = input("Seleccione una opción: ")
        if opcion == "1":
            listar_stock()
        elif opcion == "2":
            comprar()
        elif opcion == "3":
            print("Gracias por visitarnos.")
            break
        else:
            print("Opción no válida.")


def agregar_vino():
    bodega = input("Ingrese la bodega: ")
    marca = input("Ingrese la marca: ")
    tipo = input("Ingrese el tipo: ")
    cantidad = int(input("Ingrese la cantidad: "))
    precio = float(input("Ingrese el precio: "))
    cursor.execute("INSERT INTO vinos (bodega, marca, tipo, cantidad, precio) VALUES (?, ?, ?, ?, ?)", (bodega, marca, tipo, cantidad, precio))
    conn.commit()
    print("Vino agregado con éxito.")

def reponer_stock():
    marca = input("Ingrese la marca: ")
    tipo = input("Ingrese el tipo: ")
    cantidad = int(input("Ingrese la cantidad a reponer: "))
    cursor.execute("SELECT cantidad FROM vinos WHERE marca=? AND tipo=?", (marca, tipo))
    vino = cursor.fetchone()
    if vino:
        nueva_cantidad = vino[0] + cantidad
        cursor.execute("UPDATE vinos SET cantidad=? WHERE marca=? AND tipo=?", (nueva_cantidad, marca, tipo))
        conn.commit()
        print("Stock repuesto con éxito.")
    else:
        print("No se encontró el vino especificado.")

def menu_reponer():
    while True:
        opcion = mostrar_menu(["Listar vinos", "Agregar", "Reponer", "Salir"])
        #print("1. Listar\n2. Agregar\n3. Reponer\n4. Salir")
        #opcion = input("Seleccione una opción: ")
        if opcion == "1":
            listar_stock()
        elif opcion == "2":
            agregar_vino()
        elif opcion == "3":
            reponer_stock()
        elif opcion == "4":
            print("Gracias por sus servicios.")
            break
        else:
            print("Opción no válida.")

def alta_vinos():
    agregar_vino()

def reposicion_vinos():
    reponer_stock()

def baja_vinos():
    bodega = input("Ingrese la bodega: ")
    marca = input("Ingrese la marca: ")
    tipo = input("Ingrese el tipo: ")
    cursor.execute("DELETE FROM vinos WHERE bodega=? AND marca=? AND tipo=?", (bodega, marca, tipo))
    conn.commit()
    print("Vino dado de baja con éxito.")


def reportar_problema():
    print("Contáctese con @lovlexir, a la brevedad será resuelto su problema")

def mostrar_menu(opciones):
    for numero, opcion in enumerate(opciones, 1):
        print(f"{numero}. {opcion}")
    eleccion = input("Seleccione una opción: ")
    return eleccion

main()

# Cerrar la conexión a la base de datos
conn.close()