import random
import os

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def nueva_ficha(tablero):
    vacias = [(i, j) for i in range(4) for j in range(4) if tablero[i][j] == 0]
    if vacias:
        fila, col = random.choice(vacias)
        tablero[fila][col] = 2 if random.random() < 0.9 else 4

def imprimir_tablero(tablero):
    print("\n" + "-" * 25)
    for fila in tablero:
        print("|", end="")
        for val in fila:
            print(f"{val:^5}" if val != 0 else "  .  ", end="|")
        print("\n" + "-" * 25)
    print()

def comprimir(fila):
    nueva = [i for i in fila if i != 0]
    nueva += [0] * (4 - len(nueva))
    return nueva

def combinar(fila):
    for i in range(3):
        if fila[i] != 0 and fila[i] == fila[i+1]:
            fila[i] *= 2
            fila[i+1] = 0
    return fila

def mover_izquierda(tablero):
    nuevo = []
    for fila in tablero:
        comprimida = comprimir(fila)
        combinada = combinar(comprimida)
        final = comprimir(combinada)
        nuevo.append(final)
    return nuevo

def rotar(tablero):
    return [list(f) for f in zip(*tablero[::-1])]

def mover(tablero, direccion):
    for _ in range(direccion):
        tablero = rotar(tablero)
    tablero = mover_izquierda(tablero)
    for _ in range((4 - direccion) % 4):
        tablero = rotar(tablero)
    return tablero

def movimientos_disponibles(tablero):
    for d in range(4):
        if mover(tablero, d) != tablero:
            return True
    return False

def hay_2048(tablero):
    return any(2048 in fila for fila in tablero)

def main():
    tablero = [[0]*4 for _ in range(4)]
    nueva_ficha(tablero)
    nueva_ficha(tablero)

    while True:
        limpiar_pantalla()
        imprimir_tablero(tablero)

        # Condición de victoria
        if hay_2048(tablero):
            print("🎉 ¡Has ganado! ¡Llegaste a 2048!")
            break

        # Condición de derrota
        if not movimientos_disponibles(tablero):
            print("❌ ¡No hay más movimientos! Juego terminado.")
            break

        m = input("Mover (W/A/S/D) o salir (Q): ").lower()
        mapa = {"a": 0, "s": 1, "d": 2, "w": 3}

        # Salida manual
        if m == "q":
            print("Juego finalizado por el usuario.")
            break

        if m not in mapa:
            continue

        nuevo_tab = mover(tablero, mapa[m])

        if nuevo_tab != tablero:
            tablero = nuevo_tab
            nueva_ficha(tablero)

if __name__ == "__main__":
    main()
