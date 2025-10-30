# Calculadora Binaria de 8 bits
>Suma y resta numeros binarios de 1 a 8 bits

## 1)Descripción del módulo
Este módulo es una calculadora binaria de 1 a 8 bits.
- Permite introducir **dos operandos binarios** de hasta 8 bits cada uno.
- La **operación** se define por **signo**: `+` (suma) o `-` (resta).
- Si **no** se especifica el signo, el programa **realiza ambas operaciones** con los mismos operandos y muestra **dos resultados**.
- Antes del cálculo, los operandos se **rellenan automáticamente a 8 bits** con ceros a la izquierda.
- Los resultados se muestran en **formato binario de 8 bits**.

## 2)Requisitos
Python 3.10 o superior

## 3)Instalación de Python
### En Windows
- Buscar python en su página oficial o en Microsoft Store
- Marca la casilla “Add Python to PATH” durante la instalación.
- Puedes verificar que está instalado con
  - py --version
  - py -m pip --version

### En Linux
- Meter los siguientes códigos en la terminal
  - sudo apt update
  - sudo apt install -y python3 python3-pip
  - python3 --version
  - python3 -m pip --version

## 4)Ejecución del módulo
Introducir en la terminal python calculadora_binaria.py operando1 signo operando2

Si quieres sumar o restar le añades el signo de + o - mientras que si quieres que haga las dos operaciones no hace falta añadir ninguno.

## 5)Mensajes de error y códigos de salida
- Error: El primer/segundo número binario excede los 8 dígitos
- Error: El número binario solo puede estar compuesto por 0 y 1
- Error: El signo introducido debe ser + o -
- Error: El programa no se puede ejecutar como lo has descrito

## 6)Problemas frecuentes (FAQ)
Los problemas frecuentes son
- Que en algun operando se introduzca un número distinto a 0 o 1
- Que los operandos se pasen de 8
- Introducir un signo incorrecto, que no sea ni "+" ni "-"
- Que se haya escrito mal la estructura (binario1 signo binario2)