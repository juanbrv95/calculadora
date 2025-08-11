import sqlite3

# Conexión a la base de datos
conn = sqlite3.connect("personas.db")
cursor = conn.cursor()

# Crear tabla si no existe
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS personas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        telefono TEXT,
        correo TEXT
    )
"""
)
conn.commit()


# Funciones CRUD
def agregar_persona(nombre, telefono, correo):
    cursor.execute(
        "INSERT INTO personas (nombre, telefono, correo) VALUES (?, ?, ?)",
        (nombre, telefono, correo),
    )
    conn.commit()


def actualizar_persona(id, nombre, telefono, correo):
    cursor.execute(
        "UPDATE personas SET nombre = ?, telefono = ?, correo = ? WHERE id = ?",
        (nombre, telefono, correo, id),
    )
    conn.commit()


def eliminar_persona(id):
    cursor.execute("DELETE FROM personas WHERE id = ?", (id,))
    conn.commit()


def buscar_personas_por_nombre(nombre):
    cursor.execute("SELECT * FROM personas WHERE nombre LIKE ?", ("%" + nombre + "%",))
    return cursor.fetchall()


def mostrar_todas_las_personas():
    cursor.execute("SELECT * FROM personas")
    return cursor.fetchall()


# Ejemplo de uso
if __name__ == "__main__":
    agregar_persona("Juan", "123456789", "juan@example.com")
    personas = buscar_personas_por_nombre("Juan")
    for p in personas:
        print(p)

    # cerrar conexión
    conn.close()
