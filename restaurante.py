menu = 12000
bebidas = input("¿desea agrgar bebida al almuerzo? (si/no)")

if bebidas.lower() == "si":
    bebidas = 3000
else:
    bebidas = 0

subtotal = menu + bebidas
iva = subtotal * 0.08
total = subtotal + iva

print("el total con IVA incluido es:", total)


menu = 12000
jugo = 3000
bebidas = input("¿desea agrgar bebida al almuerzo? (si/no)").lower()

if bebidas == "si":
    valorTotal = menu + jugo
    Iva = valorTotal * 0.08
    print(f"el valor total sin iva es de: ${valorTotal}")
    print(f"valor total con el iva es de: ${valorTotal + Iva}")
else:
    iva = menu * 0.08
    print(f"el valor total sin iva es de: ${menu}")
    print(f"el valor del iva es: ${iva}")
    print(f"el valor total con iva es de: {menu + iva} ")