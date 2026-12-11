# /src/app.py - Controlador Principal POS, Descuento de Inventario y Corte de Caja
from datetime import datetime
import uuid
from flask import Flask, jsonify, render_template, request
from database import get_connection, init_db

app = Flask(__name__)
init_db()


@app.route("/")
def index():
    conn = get_connection()
    productos = conn.execute(
        "SELECT * FROM productos ORDER BY categoria, nombre"
    ).fetchall()
    alertas = conn.execute(
        "SELECT * FROM productos WHERE stock <= stock_minimo"
    ).fetchall()
    conn.close()
    return render_template("pos.html", productos=productos, alertas=alertas)


@app.route("/api/vender", methods=["POST"])
def registrar_venta():
    # R1 y R2: Registra venta en <30s y descuenta automáticamente del inventario
    data = request.get_json()
    items = data.get("items", [])
    metodo_pago = data.get("metodo_pago", "Efectivo")

    if not items:
        return jsonify({"error": "No hay productos en la orden"}), 400

    conn = get_connection()
    cur = conn.cursor()
    folio = f"TEP-{uuid.uuid4().hex[:6].upper()}"
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_venta = sum(item["precio"] * item["cantidad"] for item in items)

    cur.execute(
        "INSERT INTO ventas (folio, fecha, metodo_pago, total) VALUES (?, ?, ?, ?)",
        (folio, fecha_actual, metodo_pago, total_venta),
    )
    venta_id = cur.lastrowid

    for item in items:
        subtotal = item["precio"] * item["cantidad"]
        cur.execute(
            "INSERT INTO detalle_ventas (venta_id, producto_id, cantidad, subtotal) VALUES (?, ?, ?, ?)",
            (venta_id, item["id"], item["cantidad"], subtotal),
        )
        cur.execute(
            "UPDATE productos SET stock = stock - ? WHERE id = ?",
            (item["cantidad"], item["id"]),
        )

    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Venta registrada", "folio": folio, "total": total_venta})


@app.route("/api/corte-diario", methods=["GET"])
def corte_diario():
    # R3: Corte de caja diario con desglose por método de pago
    hoy = datetime.now().strftime("%Y-%m-%d")
    conn = get_connection()
    resumen = conn.execute(
        """
        SELECT metodo_pago, COUNT(*) AS num_ventas, SUM(total) AS monto
        FROM ventas
        WHERE fecha LIKE ?
        GROUP BY metodo_pago
        """,
        (f"{hoy}%",),
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in resumen])


if __name__ == "__main__":
    app.run(debug=True, port=5000)