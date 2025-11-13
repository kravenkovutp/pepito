def suma_de_dos_numeros(a, b):
    return a + b

def resta_de_dos_numeros(a, b):
    return a - b 

def calculate_fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_value = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_value)
    
    return fib_sequence

# Crea una función que verifica una lista de correos electrónicos
# Devuelve solo los correos válidos según un patrón regex

def validar_emails(lista_emails):
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return [email for email in lista_emails if re.match(patron, email)]


def ordenar_lista(lista_numeros):
    """
    Ordena una lista de números de menor a mayor.
    
    Args:
        lista_numeros: Lista de números a ordenar
        
    Returns:
        Lista ordenada de números
    """
    if not lista_numeros:
        return []
    
    # Crear una copia para no modificar la lista original
    lista_copia = lista_numeros.copy()
    
    # Ordenar usando el algoritmo de burbuja (o usar sorted)
    n = len(lista_copia)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_copia[j] > lista_copia[j + 1]:
                lista_copia[j], lista_copia[j + 1] = lista_copia[j + 1], lista_copia[j]
    
    print("Lista ordenada:", lista_copia)
    return lista_copia

# Ejemplo de uso:
# numeros = [64, 34, 25, 12, 22, 11, 90]
# print(ordenar_lista(numeros))  # [11, 12, 22, 25, 34, 64, 90]

import random

def piedra_papel_tijera():
    opciones = ["piedra", "papel", "tijera"]

    print("Bienvenido al juego de Piedra, Papel o Tijera!")
    print("Escribe 'salir' para terminar el juego.")

    while True:
        jugador = input("Elige piedra, papel o tijera: ").lower()
        if jugador == "salir":
            print("Gracias por jugar. ¡Adiós!")
            break
        if jugador not in opciones:
            print("Opción inválida. Intenta de nuevo.")
            continue

        computadora = random.choice(opciones)
        print(f"La computadora eligió: {computadora}")

        if jugador == computadora:
            print("¡Es un empate!")
        elif (jugador == "piedra" and computadora == "tijera") or \
             (jugador == "papel" and computadora == "piedra") or \
             (jugador == "tijera" and computadora == "papel"):
            print("¡Ganaste!")
        else:
            print("Perdiste. Intenta de nuevo.")

# Ejecutar el juego
if __name__ == "__main__":
    piedra_papel_tijera()

import sys
print("Intérprete de Python en uso:", sys.executable)

#holi

ggg