precio = 2000

unidades = int(input("Ingrese cuántas unidades va a comprar: "))

subtotal = unidades * precio

# Descuentos
if unidades >= 30:
    subtotal = subtotal * 0.85   # 15% descuento
elif unidades >= 10:
    subtotal = subtotal * 0.95   # 5% descuento

# Envío
if subtotal < 50000:
    subtotal += 5000

print("Total a pagar:", subtotal)