from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB_NAME = "tienda.db"

# -----------------------
# Helper: conexión a la BD
# -----------------------
def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Para devolver diccionarios
    return conn

# -----------------------
# Inicializar BD (opcional)
# -----------------------
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pedidos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        producto TEXT NOT NULL,
        cantidad INTEGER NOT NULL,
        usuario_id INTEGER,
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
    )
    """)

    conn.commit()
    conn.close()

init_db()

# -----------------------
# GET: listar usuarios
# -----------------------
@app.route("/usuarios", methods=["GET"])
def obtener_usuarios():
    conn = get_db_connection()
    usuarios = conn.execute("SELECT * FROM usuarios").fetchall()
    conn.close()

    return jsonify([dict(u) for u in usuarios])

# -----------------------
# POST: crear usuario
# -----------------------
@app.route("/usuarios", methods=["POST"])
def crear_usuario():
    data = request.get_json()

    nombre = data.get("nombre")
    email = data.get("email")

    if not nombre or not email:
        return jsonify({"error": "Faltan datos"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO usuarios (nombre, email) VALUES (?, ?)",
            (nombre, email)
        )
        conn.commit()
        conn.close()

        return jsonify({"mensaje": "Usuario creado"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -----------------------
# GET: listar pedidos con usuario
# -----------------------
@app.route("/pedidos", methods=["GET"])
def obtener_pedidos():
    conn = get_db_connection()
    pedidos = conn.execute("""
        SELECT usuarios.nombre, pedidos.producto, pedidos.cantidad
        FROM pedidos
        JOIN usuarios ON pedidos.usuario_id = usuarios.id
    """).fetchall()
    conn.close()

    return jsonify([dict(p) for p in pedidos])

# -----------------------
# POST: crear pedido
# -----------------------
@app.route("/pedidos", methods=["POST"])
def crear_pedido():
    data = request.get_json()

    producto = data.get("producto")
    cantidad = data.get("cantidad")
    usuario_id = data.get("usuario_id")

    if not producto or not cantidad or not usuario_id:
        return jsonify({"error": "Faltan datos"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO pedidos (producto, cantidad, usuario_id) VALUES (?, ?, ?)",
            (producto, cantidad, usuario_id)
        )
        conn.commit()
        conn.close()

        return jsonify({"mensaje": "Pedido creado"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -----------------------
# Run app
# -----------------------
if __name__ == "__main__":
    app.run(debug=True)