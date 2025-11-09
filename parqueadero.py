hora =2000
multa =2000
horas =int(input("ingrese la cantidad de horas"))

if horas < 0:
    print("no se permiten horas negativas")

if horas < 5:
    total = horas * hora
elif horas == 5:
    total =horas  * hora + multa
else:
    print("solo se permiten maximo 5 horas")

print("el total a pagar es:", total)