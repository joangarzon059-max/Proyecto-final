import random

# Lista de palabras
palabras = ["python", "computadora", "programacion", "tecnologia",
             "algoritmo", "internet", "software", "desarrollo"]

# Seleccionar una palabra aleatoria
palabra = random.choice(palabras)

# Variables del juego
letras_adivinadas = []
intentos = 6

print("=================================")
print("      JUEGO DEL AHORCADO")
print("=================================")

# Función para mostrar la palabra oculta
def mostrar_palabra():
    palabra_mostrada = ""

    for letra in palabra:
        if letra in letras_adivinadas:
            palabra_mostrada += letra + " "
        else:
            palabra_mostrada += "_ "

    return palabra_mostrada

# Bucle principal del juego
while intentos > 0:

    print("\nPalabra:", mostrar_palabra())
    print("Intentos restantes:", intentos)

    letra = input("Ingrese una letra: ").lower()

    # Validar entrada
    if len(letra) != 1 or not letra.isalpha():
        print("Ingrese solo una letra.")
        continue

    # Verificar si la letra ya fue ingresada
    if letra in letras_adivinadas:
        print("Ya ingresaste esa letra.")
        continue

    letras_adivinadas.append(letra)

    # Comprobar si la letra está en la palabra
    if letra in palabra:
        print("¡Correcto!")
    else:
        print("Incorrecto.")
        intentos -= 1

    # Verificar si ganó
    gano = True

    for letra_palabra in palabra:
        if letra_palabra not in letras_adivinadas:
            gano = False
            break

    if gano:
        print("\n=================================")
        print("¡FELICIDADES! HAS GANADO")
        print("La palabra era:", palabra)
        print("=================================")
        break

# Verificar si perdió
if intentos == 0:
    print("\n=================================")
    print("HAS PERDIDO")
    print("La palabra era:", palabra)
    print("=================================")