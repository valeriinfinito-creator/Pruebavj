# Pedir notas
tecnica = float(input("Ingrese nota de prueba técnica (0.0 a 5.0): "))
logica = float(input("Ingrese nota de prueba lógica (0.0 a 5.0): "))

# Validar rangos
if tecnica < 0 or tecnica > 5 or logica < 0 or logica > 5:
    print("Error: las notas deben estar entre 0.0 y 5.0")
else:
    # Calcular nota final
    nota_final = (tecnica * 0.7) + (logica * 0.3)
    print("Nota final:", nota_final)

    # Condiciones
    if nota_final >= 3:
        print("Aprobado")
    elif nota_final >= 2:
        print("Revisión")
    else:
        print("Reprobado")
