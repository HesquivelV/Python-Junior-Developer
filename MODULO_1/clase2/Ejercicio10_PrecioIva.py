print("\t\t\t---Precio + IVA---\n")
Precio = float((input("\t\tIngrese el precio del producto: ")))
Iva = 0.19 
IvaPrecio = Iva * Precio
Total = (Precio + IvaPrecio)


print(f"\t\t\t----PYTHON----\n\t\t\U0001F648 -Subtotal: {Precio: .2f}\n\t\t\U0001F649 -IVA: {IvaPrecio: .2f}\n\t\t\U0001F64A -Total final: {Total: .2f}")

