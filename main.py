"""
Punto de entrada del juego Hundir la flota.

"""

import variables
import funciones
from clases import Tablero


def main():
    """Arranca y ejecuta una partida completa."""
    funciones.mostrar_bienvenida()

    # Se crean los tableros y se colocan los barcos una sola vez
    tablero_jugador = Tablero("jugador")
    tablero_maquina = Tablero("maquina")
    tablero_jugador.colocar_barcos()
    tablero_maquina.colocar_barcos()
    casillas_maquina = funciones.crear_casillas_disponibles()

    while True:
        funciones.turno_jugador(tablero_jugador, tablero_maquina)
        if not tablero_maquina.quedan_barcos():
            print(variables.MSG_VICTORIA)
            break

        funciones.turno_maquina(tablero_jugador, casillas_maquina)
        if not tablero_jugador.quedan_barcos():
            print(variables.MSG_DERROTA)
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C o fin de la entrada: salir sin mostrar un error feo
        print(variables.MSG_SALIDA)