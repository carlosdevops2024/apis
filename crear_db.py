import sqlite3

# Conectar o crear la base de datos
conexion = sqlite3.connect("tienda.db")
cursor = conexion.cursor()

# Crear tabla usuarios
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

# Crear tabla pedidos
cursor.execute("""
CREATE TABLE IF NOT EXISTS pedidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    producto TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    usuario_id INTEGER,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
)
""")

# Insertar usuarios
usuarios = [
    ("Carlos", "carlos@email.com"),
    ("Ana", "ana@email.com"),
    ("Luis", "luis@email.com")
]

cursor.executemany(
    "INSERT OR IGNORE INTO usuarios (nombre, email) VALUES (?, ?)", usuarios
)

# Insertar pedidos
pedidos = [
    ("Laptop", 1, 1),
    ("Mouse", 2, 1),
    ("Teclado", 1, 2),
    ("Monitor", 1, 3)
]

cursor.executemany(
    "INSERT INTO pedidos (producto, cantidad, usuario_id) VALUES (?, ?, ?)", pedidos
)

# Guardar cambios
conexion.commit()

# Consultar pedidos con nombre de usuario
cursor.execute("""
SELECT usuarios.nombre, pedidos.producto, pedidos.cantidad
FROM pedidos
JOIN usuarios ON pedidos.usuario_id = usuarios.id
""")

resultados = cursor.fetchall()

print("Pedidos registrados:\n")
for fila in resultados:
    print(f"Usuario: {fila[0]} | Producto: {fila[1]} | Cantidad: {fila[2]}")

# Cerrar conexión
conexion.close()