print("\t\t---Informacion del producto---\n")
NombreProducto = input("\t\tIngrese el nombre del producto: ")
PrecioProducto = float((input("\t\tIngrese el precio del producto: ")))
CantidadProducto = int((input("\t\tIngrese la cantidad del producto: ")))

Subtotal = CantidadProducto * PrecioProducto

print(f"\t\t\t----PYTHON----\n\t\t\U0001F648 -Producto: {NombreProducto }\n\t\t\U0001F649 -Precio Unidad: {PrecioProducto: .2f}\n\t\t\U0001F64A -Cantidad: {CantidadProducto}\n\t\t\U0001F64A -Subtotal: {Subtotal: .2f}")

