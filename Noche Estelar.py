edad = int(input("Ingrese su edad: "))

if edad < 18:
    print("Entrada denegada")
 
else:
    documento =str(input("¿Tiene documento? (si/no): "))
    if documento == "si": 
        print("Puede entrar")
    else:
        print("Debe presentar documento")