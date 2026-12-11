# Acta de Constitución de Proyecto y Roles Scrum

**Proyecto:** Sistema de Punto de Venta, Inventario y Control Operativo — Tostaduría y Cafetería "El Tepozteco"  
**Repositorio:** `Proyecto_2026-Luis_Angel_Hernandez-El_Tepozteco`  
**Materia:** Ingeniería de Software (7.º Semestre — Licenciatura en Informática)  
**Alumno / Responsable único:** Luis Ángel Hernández Aranda  
**Matrícula:** `10066824`  
**Correo:** `Hdezuni23@gmail.com`  
**MiPyME vinculada:** Tostaduría y Cafetería "El Tepozteco" (Barrio de San Miguel, Tepoztlán, Morelos)  
**Modalidad:** Ejecución individual (proyecto aplicado a MiPyME local)  

---

## 1. Propósito y Contexto del Proyecto
Continuando el levantamiento de requerimientos y análisis funcional de la MiPyME **Tostaduría y Cafetería "El Tepozteco"** (tostado artesanal de café de altura, venta de grano/molido en presentaciones de 250g, 500g y 1kg, y servicio de cafetería en mostrador), este documento formaliza la organización ágil bajo **Scrum**, el control de versiones en **GitHub** y la gestión de tareas en **Trello**.

Dado que la investigación, el levantamiento con el encargado/propietario (**Ing. Ricardo Tapia Figueroa**) y el desarrollo del sistema se realizan de manera individual sobre un caso de MiPyME, asumo íntegramente los roles del marco Scrum para garantizar trazabilidad entre las necesidades del negocio, el tablero de trabajo y el código fuente.

---

## 2. Asignación de Roles Scrum y Entregables

| Rol Scrum | Responsable | Matrícula / Contacto | Entregables y Responsabilidades |
| :--- | :--- | :--- | :--- |
| **Product Owner** | Luis Ángel Hernández Aranda | `10066824` · `Hdezuni23@gmail.com` | Priorización de las 12 historias de usuario (R1–R12) mediante MoSCOW, definición de valor por Sprint y validación funcional con el enfoque de la MiPyME. |
| **Scrum Master** | Luis Ángel Hernández Aranda | `10066824` · `Hdezuni23@gmail.com` | Configuración del tablero Trello en 4 columnas (*Por hacer*, *En progreso*, *En revisión*, *Hecho*), asignación de Sprints y seguimiento del flujo de trabajo. |
| **Dev Team (Frontend / UX)** | Luis Ángel Hernández Aranda | `10066824` · `Hdezuni23@gmail.com` | Diseño de interfaz web ligera para mostrador (`/src/templates/pos.html`) orientada a cobro rápido (<30 s) y consulta clara de productos y totales. |
| **Dev Team (Backend / BD)** | Luis Ángel Hernández Aranda | `10066824` · `Hdezuni23@gmail.com` | Implementación en Python (Flask + SQLite) en `/src/database.py` y `/src/app.py` para catálogo con variantes, ventas, descuento de inventario y corte de caja diario. |

---

## 3. Reglas Operativas y Enfoque por Sprints
- **Control de versiones:** Repositorio público en GitHub con estructura obligatoria (`/docs/`, `/src/` y `README.md`) y commits descriptivos en la rama `main`.
- **Gestión ágil:** Tablero en Trello de 4 columnas exactas con las 12 historias organizadas en Sprint 1 (*Must*), Sprint 2 (*Should*), Sprint 3 (*Could*) y Backlog descartado (*Won't*).
- **Restricciones técnicas consideradas:** Operación en equipo de mostrador con conectividad intermitente, priorizando simplicidad, velocidad y base de datos local SQLite.

---

## 4. Validación y Firma del Responsable
Al tratarse de una ejecución individual sobre una MiPyME de alcance personal/local, el abajo firmante valida y asume formalmente la responsabilidad de los roles descritos en esta Acta de Constitución.

- **Nombre y firma / rúbrica:** Luis Ángel Hernández Aranda  
- **Matrícula:** `10066824`  
- **Fecha de validación:** Diciembre de 2026