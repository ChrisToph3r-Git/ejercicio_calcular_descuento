# Función para calcular el total de una compra con descuento
def calcular_total(precio, cantidad, descuento):
    subtotal = precio * cantidad
    descuento_aplicado = subtotal * (descuento / 100)
    total = subtotal - descuento_aplicado
    return total

print("=== Cálculo de compra ===")

precio = float(input("Ingrese el precio del producto: "))
cantidad = int(input("Ingrese la cantidad: "))
descuento = float(input("Ingrese el descuento (%): "))

total_pagar = calcular_total(precio, cantidad, descuento)

print("El total a pagar es:", total_pagar)