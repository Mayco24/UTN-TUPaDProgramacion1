""" Ejercicio 1— “Caja del Kiosco”
Objetivo: Simular una compra con validaciones y cálculo de total.
Requisitos
1. Pedir nombre del cliente (solo letras, validar con .isalpha() en while).
2. Pedir cantidad de productos a comprar (número entero positivo, validar con .isdigit() en while).
3. Por cada producto (usar for):
o Pedir precio (entero, validar .isdigit()).
o Pedir si tiene descuento S/N (validar con while, aceptar s o n en cualquier mayuscula/minuscula).
o Si tiene descuento: aplicar 10% al precio de ese producto.
4. Al final mostrar:
o Total sin descuentos
o Total con descuentos
o Ahorro total
o Promedio por producto (usar float y formatear con :.2f, ejem:
x = 3.14159
print(f"{x:.2f}"))
Validaciones obligatorias
• Sin try/except.
• No aceptar vacío en nombre (si queda vacío, es error).
• Cantidad > 0 (si ingresa 0, volver a pedir).

Salida esperada (ejemplo)
Cliente: Ana
Cantidad de productos: 3
Producto 1 - Precio: 100 Descuento (S/N): s
Producto 2 - Precio: 50 Descuento (S/N): n
Producto 3 - Precio: 200 Descuento (S/N): s
Total sin descuentos: $350
Total con descuentos: $320.00
Ahorro: $30.00
Promedio por producto: $106.67  """


print ("\nEjercicio 1 - Caja del Kiosko ")


nombre = input("Ingrese su nombre: ")
total_sin_descuento = 0
total_con_descuento = 0

#NOMBRE 
while nombre.isalpha() != True:
    nombre = input("Error... Ingrese su nombre solo con letras: ")

#CANTIDAD DE PRODUCTOS
cantidad = input("Ingrese la cantidad de productos: ")

while cantidad.isdigit() != True:       #Validar Prodcuctos
    print("Error... Ingrese solo datos numericos")
    cantidad = input("Ingrese la cantidad de productos: ")

cantidad = int(cantidad) #Convertir en numero entero

while cantidad <= 0:
    cantidad = int(input("Ingrese la cantidad de productos (mayor a 0): "))

#PRODUCTOS CON PRECIO
for i in range(cantidad):  #Ingresar la cantidad de Productos para su precio
    print(f"\nProducto {i+1}")

    precio = input("Ingrese su precio: ")

    while precio.isdigit() != True:  # Validar el precio del producto
        precio = input("Error... Ingrese su precio (solo numeros): ")
    

    precio = int(precio)  #Convertir en numero entero
    total_sin_descuento += precio #Calculamos precio sin descuento

    descuento = input("Tiene su descuento: (s/n): ").lower()

    while (descuento == "s" or descuento == "n") != True:
        descuento = input("Error... Ingrese si tiene descuento 's' o 'n': ").lower()

    if descuento == "s":
        precio_con_descuento = precio * 0.9
    else:
        precio_con_descuento = precio

    total_con_descuento += precio_con_descuento

# RESULTADOS

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad


print(f"\n Cliente: {nombre}")
print(f"Cantidad de Productos: {cantidad}")
print(f"Productos {i}- Precio: ${precio} - Descuento {descuento}")

print(f"Total sin descuento: ${total_sin_descuento}")
print(f"Total con descuento: ${total_con_descuento}")
print(f"Ahorro: ${ahorro}")
print(f"Promedio por producto: ${promedio: .2f}")

    