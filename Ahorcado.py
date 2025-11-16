import random

# -----------------------------
# LISTA DE PALABRAS
# -----------------------------
palabras = [
    "gato","perro","casa","python","programa",
    "ahorcado","computadora","amigo","escuela","universidad",
    "arbol","ventana","silla","mesa","telefono"
]

# -----------------------------
# FUNCIÓN: selección aleatoria
# -----------------------------
def elegir_palabra(lista):
    """Selecciona una palabra aleatoria de la lista."""
    return random.choice(lista)

# -----------------------------
# FUNCIÓN: búsqueda lineal
# -----------------------------
def buscar_letra(letra, palabra):
    """
    Realiza una búsqueda lineal de la letra en la palabra.
    Retorna True si la encuentra, False si no.
    """
    for c in palabra:            # ← recorrido secuencial
        if c == letra:
            return True
    return False

# -----------------------------
# FUNCIÓN: validar entrada
# -----------------------------
def validar_letra(letra):
    """
    Valida que el usuario ingrese solo una letra y que sea alfabética.
    Controla errores de entrada.
    """
    if len(letra) != 1:
        print("Error: solo se debe ingresar UNA letra.")
        return False
    if not letra.isalpha():
        print("Error: solo se permiten letras.")
        return False
    return True

# -----------------------------
# INICIO DEL JUEGO
# -----------------------------
def jugar_ahorcado():

    palabra_secreta = elegir_palabra(palabras)
    letras_adivinadas = []        # almacena letras encontradas
    intentos = 6                  # contador

    print("=== JUEGO DEL AHORCADO ===")

    # -----------------------------
    # BUCLE PRINCIPAL
    # -----------------------------
    while intentos > 0:

        # Mostrar progreso (guiones o letras)
        estado = ""
        for letra in palabra_secreta:
            if letra in letras_adivinadas:
                estado += letra + " "
            else:
                estado += "_ "
        print("\nPalabra:", estado)

        # Comprobar si ya se ganó
        if all(letra in letras_adivinadas for letra in palabra_secreta):
            print("\n¡¡GANASTE!! 🎉")
            print(f"La palabra era: {palabra_secreta}")
            return

        # Pedir letra
        entrada = input("Ingresa una letra: ").lower()

        # Validación
        if not validar_letra(entrada):
            continue

        # Evitar repetición
        if entrada in letras_adivinadas:
            print("Ya ingresaste esa letra. Intenta con otra.")
            continue

        # Búsqueda lineal
        if buscar_letra(entrada, palabra_secreta):
            print("✔ ¡Letra correcta!")
            letras_adivinadas.append(entrada)
        else:
            intentos -= 1
            print("✘ Letra incorrecta.")
            print(f"Te quedan {intentos} intentos.")

    # Si sale del bucle → perdió
    print("\n=== PERDISTE ===")
    print(f"La palabra era: {palabra_secreta}")

# Ejecutar el juego
jugar_ahorcado()
