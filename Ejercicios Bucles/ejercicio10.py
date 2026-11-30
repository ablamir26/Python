# Escribir un programa que pida al usuario un número entero y muestre por pantalla si
# es un número primo o no.
numero = int(input("Introduce un número entero: "))

if numero <= 1:
    print(f"{numero} no es un número primo.")
else:
    es_primo = True
    for i in range(2, numero):
        if numero % i == 0:
            es_primo = False
            break

    if es_primo:
        print(f"{numero} es un número primo.")
    else:
        print(f"{numero} no es un número primo.")