# Reglas de negocio - StockFlow

## Productos

- El SKU de cada producto debe ser único.
- El precio de venta debe ser mayor que cero.
- No se pueden vender productos inactivos.
- No se pueden eliminar físicamente productos que tengan movimientos históricos.
- No se pueden modificar productos que estén inactivos

## Inventario

- El stock disponible nunca puede ser negativo.
- Cada modificación del stock debe generar un movimiento de inventario.
- Los movimientos deben registrar el tipo de operación y la cantidad.

## Ventas

- Una venta debe contener al menos un producto.
- No se puede vender una cantidad mayor al stock disponible.
- Cada venta debe conservar el precio de los productos al momento de realizarse.
- Una venta debe estar asociada al usuario que la registró.
- Al cancelar una venta, se debe restaurar el stock y registrar el movimiento correspondiente.

## Integridad de las operaciones

- Las operaciones de venta y actualización de stock deben ejecutarse de forma atómica: se completan todas o no se aplica ninguna.