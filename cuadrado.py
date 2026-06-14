# cuadrado.py — calcula el cuadrado de un número
import sys

def main():
    if len(sys.argv) != 2:
        print("Uso: python cuadrado.py <numero>")
        return

    numero = float(sys.argv[1])
    cuadrado = numero ** 2
    print(f"El cuadrado de {numero} es {cuadrado}")

if __name__ == "__main__":
    main()