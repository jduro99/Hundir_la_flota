"""
Funciones auxiliares del juego Hundir la flota.

"""

import numpy as np

import variables


def mostrar_bienvenida():
    """Imprime el mensaje de bienvenida y las instrucciones."""
    print(variables.MSG_BIENVENIDA)
    print(variables.MSG_INSTRUCCIONES)


def pedir_coordenadas():
    """
    Pide al jugador una coordenada hasta que sea válida.

    Acepta "3 5" o "3,5". Si la entrada no son dos enteros dentro del
    tablero, avisa y vuelve a pedirla (el programa no se cierra).

    Returns:
        tuple: (fila, columna) como enteros.
    """
    while True:
        entrada = input(variables.MSG_PEDIR_COORDENADAS)
        try:
            partes = entrada.replace(",", " ").split()
            if len(partes) != 2:
                raise ValueError("Se esperaban dos números")
            fila, columna = int(partes[0]), int(partes[1])
            if not (0 <= fila < variables.TAMANO_TABLERO
                    and 0 <= columna < variables.TAMANO_TABLERO):
                raise ValueError("Coordenada fuera del tablero")
        except ValueError:
            print(variables.MSG_COORDENADA_INVALIDA)
            continue
        return fila, columna


def crear_casillas_disponibles():
    """
    Crea la lista de todas las casillas a las que la máquina aún puede disparar.

    Returns:
        list: Lista de tuplas (fila, columna) con todas las casillas.
    """
    return [(f, c)
            for f in range(variables.TAMANO_TABLERO)
            for c in range(variables.TAMANO_TABLERO)]


def elegir_disparo_maquina(casillas_disponibles):
    """
    Elige al azar una casilla y la saca de la lista, así nunca se repite.

    Args:
        casillas_disponibles (list): Casillas a las que aún no ha disparado.

    Returns:
        tuple: (fila, columna) elegida.
    """
    indice = np.random.randint(len(casillas_disponibles))
    return casillas_disponibles.pop(indice)


def turno_jugador(tablero_jugador, tablero_maquina):
    """
    Juega el turno del jugador: dispara hasta que falle o gane.

    Antes de cada disparo muestra el tablero propio y el de la máquina
    (sin barcos). Los disparos repetidos no cuentan y se vuelve a pedir.

    Args:
        tablero_jugador (Tablero): Tablero del jugador.
        tablero_maquina (Tablero): Tablero de la máquina.
    """
    print(variables.MSG_TURNO_JUGADOR)
    while True:
        print(f"\n{variables.MSG_TU_TABLERO}")
        tablero_jugador.mostrar()
        print(f"\n{variables.MSG_TABLERO_MAQUINA}")
        tablero_maquina.mostrar(ocultar_barcos=True)

        fila, columna = pedir_coordenadas()
        resultado = tablero_maquina.recibir_disparo(fila, columna)

        if resultado == variables.RESULTADO_REPETIDO:
            print(variables.MSG_DISPARO_REPETIDO)
            continue
        if resultado == variables.RESULTADO_AGUA:
            print(variables.MSG_AGUA)
            return
        print(variables.MSG_TOCADO)
        if not tablero_maquina.quedan_barcos():
            return


def turno_maquina(tablero_jugador, casillas_disponibles):
    """
    Juega el turno de la máquina: dispara al azar hasta que falle o gane.

    Args:
        tablero_jugador (Tablero): Tablero del jugador, que recibe los disparos.
        casillas_disponibles (list): Casillas a las que la máquina aún no ha
            disparado. Se modifica: se van quitando las elegidas.
    """
    print(variables.MSG_TURNO_MAQUINA)
    while True:
        fila, columna = elegir_disparo_maquina(casillas_disponibles)
        resultado = tablero_jugador.recibir_disparo(fila, columna)
        print(variables.MSG_DISPARO_MAQUINA.format(
            fila=fila, columna=columna, resultado=resultado))

        if resultado == variables.RESULTADO_AGUA:
            return
        if not tablero_jugador.quedan_barcos():
            return