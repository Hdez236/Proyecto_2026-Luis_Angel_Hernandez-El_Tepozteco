# Proyecto_2026 - Luis Ángel Hernández Aranda (El Tepozteco)

## MiPyME
- **Nombre:** Tostaduría y Cafetería "El Tepozteco"
- **Ubicación:** Barrio de San Miguel, Tepoztlán, Morelos
- **Giro:** Tostado artesanal de café de altura, venta de grano/molido (250g, 500g, 1kg) y cafetería
- **Encargado entrevistado:** Ing. Ricardo Tapia Figueroa

## Integrante (Ejecución Individual)
- **Luis Ángel Hernández Aranda** — `10066824` — Product Owner / Scrum Master / Dev Team (Frontend & Backend)

## Enlaces
- **Tablero Trello (4 columnas):** https://trello.com/b/yoT3TPcb/proyecto2026-el-tepozteco-scrum
- **Acta de Constitución y Evidencias:** `./docs/Acta_Constitucion_y_Evidencias.pdf`
- **Matriz de Requisitos MoSCOW:** `./docs/Matriz_MOSCOW_El_Tepozteco.md`

## Estructura del Proyecto
- `docs/`
  - `Acta_Constitucion_y_Evidencias.md`
  - `Acta_Constitucion_y_Evidencias.pdf`
  - `Evidencia_Entrevista_Tepozteco.jpeg`
  - `Matriz_MOSCOW_El_Tepozteco.md`
- `src/`
  - `database.py` — Esquema SQLite para catálogo con variantes, ventas, apartados y mermas
  - `app.py` — API y lógica en Python (Flask) para POS, descuento de inventario y corte de caja
  - `templates/`
    - `pos.html` — Interfaz rápida de mostrador (<30 segundos por venta)
- `README.md`