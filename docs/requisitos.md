# Requisitos - StockFlow

## 1. Descripción general

StockFlow es una API REST para gestionar productos, proveedores, ventas e inventario de un negocio.

## 2. Usuarios

- Registrar usuarios.
- Iniciar y cerrar sesión.
- Consultar y modificar el perfil.
- Gestionar roles y permisos.

## 3. Productos y categorías

- Registrar, consultar, modificar y desactivar productos.
- Asignar productos a categorías.
- Buscar y filtrar productos.
- Consultar el stock disponible.

## 4. Proveedores

- Registrar, consultar, modificar y desactivar proveedores.
- Asociar productos con uno o varios proveedores.

## 5. Inventario

- Registrar entradas de stock.
- Registrar salidas y ajustes de stock.
- Consultar el historial de movimientos.
- Identificar productos con stock bajo.

## 6. Ventas

- Registrar ventas con uno o varios productos.
- Consultar ventas y sus detalles.
- Consultar ventas por período.
- Cancelar ventas.

## 7. Reportes

- Consultar ventas por período.
- Identificar los productos más vendidos.
- Consultar ingresos generados.
- Consultar productos con bajo stock.

## 8. Requisitos técnicos

- La API se desarrollará con Python y FastAPI.
- Se utilizará PostgreSQL como base de datos.
- Se implementarán pruebas automatizadas con Pytest.
- La aplicación se ejecutará mediante Docker.
- Se documentarán los endpoints mediante OpenAPI/Swagger.