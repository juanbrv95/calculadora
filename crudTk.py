import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# ------------------------- Base de Datos -------------------------
conn = sqlite3.connect("personas.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS personas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        telefono TEXT,
        correo TEXT
    )
""")
conn.commit()

# Datos iniciales (si la tabla está vacía)
cursor.execute("SELECT COUNT(*) FROM personas")
if cursor.fetchone()[0] == 0:
    ejemplo = [
        ("Carlos Pérez", "1134567890", "carlos@mail.com"),
        ("Lucía Gómez", "1155551111", "lucia@mail.com"),
        ("Martín Díaz", "1166662222", "martin@mail.com"),
        ("Ana Torres", "1177773333", "ana@mail.com"),
        ("Javier López", "1188884444", "javier@mail.com"),
    ]
    cursor.executemany("INSERT INTO personas (nombre, telefono, correo) VALUES (?, ?, ?)", ejemplo)
    conn.commit()

# ------------------------- Funciones CRUD -------------------------
def mostrar_datos():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT * FROM personas")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def agregar():
    nombre = entry_nombre.get()
    telefono = entry_telefono.get()
    correo = entry_correo.get()
    if nombre:
        cursor.execute("INSERT INTO personas (nombre, telefono, correo) VALUES (?, ?, ?)",
                       (nombre, telefono, correo))
        conn.commit()
        mostrar_datos()
        limpiar()
    else:
        messagebox.showwarning("Campo obligatorio", "El campo 'Nombre' es obligatorio.")

def actualizar():
    seleccionado = tree.selection()
    if seleccionado:
        id_persona = tree.item(seleccionado)["values"][0]
        cursor.execute("UPDATE personas SET nombre=?, telefono=?, correo=? WHERE id=?",
                       (entry_nombre.get(), entry_telefono.get(), entry_correo.get(), id_persona))
        conn.commit()
        mostrar_datos()
        limpiar()
    else:
        messagebox.showwarning("Seleccionar fila", "Debe seleccionar una persona de la tabla.")

def eliminar():
    seleccionado = tree.selection()
    if seleccionado:
        id_persona = tree.item(seleccionado)["values"][0]
        cursor.execute("DELETE FROM personas WHERE id=?", (id_persona,))
        conn.commit()
        mostrar_datos()
        limpiar()
    else:
        messagebox.showwarning("Seleccionar fila", "Debe seleccionar una persona para eliminar.")

def buscar():
    nombre = entry_buscar.get()
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT * FROM personas WHERE nombre LIKE ?", ('%' + nombre + '%',))
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def limpiar():
    entry_nombre.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    entry_correo.delete(0, tk.END)

def seleccionar(_event):
    seleccionado = tree.selection()
    if seleccionado:
        valores = tree.item(seleccionado)["values"]
        entry_nombre.delete(0, tk.END)
        entry_nombre.insert(0, valores[1])
        entry_telefono.delete(0, tk.END)
        entry_telefono.insert(0, valores[2])
        entry_correo.delete(0, tk.END)
        entry_correo.insert(0, valores[3])

# ------------------------- Interfaz Tkinter -------------------------
root = tk.Tk()
root.title("CRUD de Personas")
root.geometry("700x500")
root.config(bg="#f4f4f4")

frame = tk.Frame(root, bg="#ffffff", padx=20, pady=20, relief=tk.RIDGE, borderwidth=2)
frame.pack(pady=10)

# Entradas
tk.Label(frame, text="Nombre:", bg="#ffffff").grid(row=0, column=0, sticky="e")
entry_nombre = tk.Entry(frame, width=30)
entry_nombre.grid(row=0, column=1)

tk.Label(frame, text="Teléfono:", bg="#ffffff").grid(row=1, column=0, sticky="e")
entry_telefono = tk.Entry(frame, width=30)
entry_telefono.grid(row=1, column=1)

tk.Label(frame, text="Correo:", bg="#ffffff").grid(row=2, column=0, sticky="e")
entry_correo = tk.Entry(frame, width=30)
entry_correo.grid(row=2, column=1)

# Botones
btn_frame = tk.Frame(root, bg="#f4f4f4")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Agregar", width=10, bg="#4caf50", fg="white", command=agregar).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Actualizar", width=10, bg="#2196f3", fg="white", command=actualizar).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Eliminar", width=10, bg="#f44336", fg="white", command=eliminar).grid(row=0, column=2, padx=5)

# Buscar
search_frame = tk.Frame(root, bg="#f4f4f4")
search_frame.pack()

tk.Label(search_frame, text="Buscar por nombre:", bg="#f4f4f4").grid(row=0, column=0)
entry_buscar = tk.Entry(search_frame, width=30)
entry_buscar.grid(row=0, column=1, padx=5)
tk.Button(search_frame, text="Buscar", bg="#9c27b0", fg="white", command=buscar).grid(row=0, column=2, padx=5)

# Tabla
tree = ttk.Treeview(root, columns=("ID", "Nombre", "Teléfono", "Correo"), show="headings")
tree.heading("ID", text="ID")
tree.heading("Nombre", text="Nombre")
tree.heading("Teléfono", text="Teléfono")
tree.heading("Correo", text="Correo")
tree.pack(expand=True, fill="both", padx=20, pady=10)

tree.bind("<<TreeviewSelect>>", seleccionar)

mostrar_datos()
root.mainloop()
