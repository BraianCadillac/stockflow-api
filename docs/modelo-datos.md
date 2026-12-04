# Modelo de datos - StockFlow

## Entidades

El sistema contará inicialmente con las siguientes entidades:

- USERS: usuarios del sistema.
- CATEGORIES: categorías de productos.
- PRODUCTS: productos y stock actual.
- SUPPLIERS: proveedores.
- PRODUCT_SUPPLIERS: relación entre productos y proveedores.
- SALES: ventas realizadas.
- SALE_DETAILS: productos incluidos en cada venta.
- STOCK_MOVEMENTS: historial de movimientos del inventario.

## Relaciones

- Una categoría puede tener muchos productos (1:N).
- Un producto puede tener muchos proveedores y viceversa (N:M).
- Un usuario puede registrar muchas ventas (1:N).
- Una venta puede contener muchos detalles (1:N).
- Un producto puede aparecer en muchos detalles de venta (1:N).
- Un producto puede tener muchos movimientos de stock (1:N).

## Decisiones de diseño

- El stock actual se almacena en PRODUCTS.
- El historial de modificaciones se almacena en STOCK_MOVEMENTS.
- Las ventas conservan el precio unitario al momento de realizarse.
- Los productos se desactivan mediante borrado lógico (`is_active = false`).
- Las operaciones de venta y actualización de stock deben ejecutarse mediante transacciones.
- Se utilizará ON DELETE RESTRICT para proteger los registros históricos.