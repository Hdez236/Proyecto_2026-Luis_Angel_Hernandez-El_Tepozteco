# /src/database.py - Modelo de Datos SQLite para Tostaduría y Cafetería "El Tepozteco"
import sqlite3

DB_NAME = "tepozteco_pos.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    # R4: Catálogo con variantes de gramaje (250g, 500g, 1kg) y tipo de molienda
    cur.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            presentacion TEXT DEFAULT 'N/A',
            molienda TEXT DEFAULT 'N/A',
            precio REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 0,
            stock_minimo INTEGER NOT NULL DEFAULT 5
        )
    """)

    # R1 y R3: Registro de ventas y método de pago para corte de caja
    cur.execute("""
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            folio TEXT UNIQUE NOT NULL,
            fecha TEXT NOT NULL,
            metodo_pago TEXT NOT NULL,
            total REAL NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS detalle_ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            venta_id INTEGER NOT NULL,
            producto_id INTEGER NOT NULL,
            cantidad INTEGER NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (venta_id) REFERENCES ventas(id),
            FOREIGN KEY (producto_id) REFERENCES productos(id)
        )
    """)

    # R6: Control de apartados y pedidos especiales de clientes
    cur.execute("""
        CREATE TABLE IF NOT EXISTS apartados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT NOT NULL,
            telefono TEXT,
            descripcion_pedido TEXT NOT NULL,
            anticipo REAL DEFAULT 0,
            estatus TEXT DEFAULT 'Pendiente',
            fecha_entrega TEXT
        )
    """)

    # Datos iniciales de ejemplo si la tabla está vacía
    cur.execute("SELECT COUNT(*) FROM productos")
    if cur.fetchone()[0] == 0:
        productos_iniciales = [
            ("Café de Altura Tepozteco", "Grano/Molido", "250g", "Grano entero", 135.0, 20, 5),
            ("Café de Altura Tepozteco", "Grano/Molido", "500g", "Molido medio", 250.0, 15, 5),
            ("Café de Altura Tepozteco", "Grano/Molido", "1kg", "Molido fino", 470.0, 10, 3),
            ("Americano en Barra", "Cafetería", "12 oz", "N/A", 45.0, 50, 10),
            ("Capuchino Artesanal", "Cafetería", "12 oz", "N/A", 60.0, 40, 10),
        ]
        cur.executemany("""
            INSERT INTO productos (nombre, categoria, presentacion, molienda, precio, stock, stock_minimo)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, productos_iniciales)

    conn.commit()
    conn.close()