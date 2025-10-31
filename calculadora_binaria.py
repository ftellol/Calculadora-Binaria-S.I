import sys
from sys import argv

#Entrada
def leer_numeros():
    if len(argv) == 3:
        binario1 = argv[1]
        binario2 = argv[2]

        if len(binario1) > 8:
            print("Error: El primer numero binario excede los 8 dígitos")
        elif len(binario2) > 8:
            print("Error: El segundo numero binario excede los 8 dígitos")
        elif not all(c in '01' for c in binario1):
            print("Error: El primer numero binario solo estar compuesto por 0 y 1")
        elif not all(c in '01' for c in binario2):
            print("Error: El segundo numero binario solo estar compuesto por 0 y 1")
        else:
            binario1 = list(binario1)
            binario2 = list(binario2)
            return binario1, binario2

    elif len(argv) == 4:
        binario1 = argv[1]
        signo = argv[2]
        binario2 = argv[3]

        if len(binario1) > 8:
            print("Error: El primer numero binario excede los 8 dígitos")
        elif len(binario2) > 8:
            print("Error: El segundo numero binario excede los 8 dígitos")
        elif not all(c in '01' for c in binario1):
            print("Error: El primer numero binario solo estar compuesto por 0 y 1")
        elif not all(c in '01' for c in binario2):
            print("Error: El segundo numero binario solo estar compuesto por 0 y 1")
        elif signo not in ["+", "-"]:
            print("Error: El signo introducido debe ser + o -")
        else:
            binario1 = list(binario1)
            binario2 = list(binario2)
            return binario1, signo, binario2

    else:
        print ("Error: El programa no se puede ejecutar como lo has descrito \n"
               "Intento escribirlo de esta manera: binario1 signo(opcional) binario2")

""""
Suma binaria
0 + 0 = 0
0 + 1 = 1
1 + 0 = 1
1 + 1 = 0 acarreo
1 + 1 + 1 = 1 acarreo
"""""
def suma_binaria(binario1, binario2):
    binario1 = ''.join(binario1).zfill(8)
    binario2 = ''.join(binario2).zfill(8)

    binario1 = list(map(int, binario1))
    binario2 = list(map(int, binario2))

    acarreo = [0] * 9
    resultado = [0] * 8

    for i in range(7, -1, -1):
        a = binario1[i]
        b = binario2[i]
        c = acarreo[i + 1]

        if a == 0 and b == 0 and c == 0:
            resultado[i] = 0
            acarreo[i] = 0
        elif (a == 1 and b == 0 and c == 0) or (a == 0 and b == 1 and c == 0) or (a == 0 and b == 0 and c == 1):
            resultado[i] = 1
            acarreo[i] = 0
        elif (a == 1 and b == 1 and c == 0) or (a == 1 and b == 0 and c == 1) or (a == 0 and b == 1 and c == 1):
            resultado[i] = 0
            acarreo[i] = 1
        elif a == 1 and b == 1 and c == 1:
            resultado[i] = 1
            acarreo[i] = 1

    resultado_final = [acarreo[0]] + resultado
    if resultado_final[0] == 0:
        resultado_final = resultado_final[1:]
    return resultado_final

"""
Resta binaria
0 - 0 = 0
1 - 0 = 1
1 - 1 = 0
0 - 1 = 1 prestamo
2 - 1 = 1 prestamo
"""
def resta_binaria(binario1, binario2):
    binario1 = ''.join(binario1).zfill(8)
    binario2 = ''.join(binario2).zfill(8)

    binario1 = list(map(int, binario1))
    binario2 = list(map(int, binario2))

    prestamo = 0
    resultado = [0] * 8

    for i in range(7, -1, -1):
        a = binario1[i]
        b = binario2[i]

        resta = a - b - prestamo

        if resta == 0 or resta == 1:
            resultado[i] = resta
            prestamo = 0
        elif resta == -1:
            resultado[i] = 1
            prestamo = 1
        elif resta == -2:
            resultado[i] = 0
            prestamo = 1

    resultado_final = [prestamo] + resultado
    if resultado_final[0] == 0:
        resultado_final = resultado_final[1:]
    return resultado_final

def main():
    datos = leer_numeros()

#Solucion a problemas de errores
    if datos is None:
        return

    if len(argv) == 4:
        binario1, signo, binario2 = datos

        if signo == "+":
            result = suma_binaria(binario1, binario2)
            print("El resultado de la suma es ", result)
        else:
            result = resta_binaria(binario1, binario2)
            print("El resultado de la resta es ", result)
    elif len(argv) == 3:
        binario1, binario2 = datos
        resultado1 = suma_binaria(binario1, binario2)
        resultado2 = resta_binaria(binario1, binario2)
        print("El resultado de la suma es ", resultado1, "y el resultado de la resta es ", resultado2)

if __name__ == "__main__":
    main()