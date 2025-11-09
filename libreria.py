precio = 25000

estudiante = input("¿eres estudiante (si/no)? " )

if estudiante == "si": 
    descuento = precio * 0.85
    cupon=(input("¿tienes cupon? (si/no) "))
    if cupon == "si":
        descuento_adicional= descuento * 0.9
        validacion_cupon=(input("dame el cupon: " ))
        if validacion_cupon == "LIBRO10":
            
            print(f"total descuento estudiante mas cupon {descuento_adicional}")
        else:
            print("cupon no valido")
    elif cupon == "no":
        print(f"tienes un descuento de estudiante{descuento}")  
    else:
        print("opcion no valida")   
elif estudiante == "no":
    print(f"El precio del libro es {precio}")
else:
    print("opcion no valida")                    
