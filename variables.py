"""
Constantes del juego Hundir la flota.

"""

# --- Tablero y barcos ---------------------------------------------------
TAMANO_TABLERO = 10

# nombre del barco: eslora (número de casillas que ocupa)
BARCOS = {
    "submarino_1": 1, "submarino_2": 1, "submarino_3": 1, "submarino_4": 1,
    "crucero_1": 2, "crucero_2": 2, "crucero_3": 2,
    "acorazado_1": 3, "acorazado_2": 3,
    "portaaviones": 4,
}

# Casillas con barco por tablero: es como tener "vidas". Se calcula solo.
TOTAL_CASILLAS_BARCO = sum(BARCOS.values())

# Intentos máximos para colocar un barco antes de rendirse (evita bucles infinitos)
MAX_INTENTOS_COLOCACION = 1000

# Orientación -> (cambio en fila, cambio en columna) al avanzar una casilla
ORIENTACIONES = {
    "N": (-1, 0),
    "S": (1, 0),
    "E": (0, 1),
    "O": (0, -1),
}

# --- Símbolos (un solo carácter cada uno) --------------------------------
SIMBOLO_AGUA = "~"            # agua sin disparar
SIMBOLO_AGUA_DISPARADA = "o"  # agua donde se ha disparado
SIMBOLO_BARCO = "B"           # barco sin tocar
SIMBOLO_TOCADO = "X"          # barco tocado

# --- Resultados de un disparo --------------------------------------------
RESULTADO_TOCADO = "tocado"
RESULTADO_AGUA = "agua"
RESULTADO_REPETIDO = "repetido"

# --- Mensajes fijos -------------------------------------------------------
MSG_BIENVENIDA = "¡Bienvenido a HUNDIR LA FLOTA!"
MSG_INSTRUCCIONES = (
    "Reglas:\n"
    f"  - Cada jugador tiene un tablero de {TAMANO_TABLERO} x {TAMANO_TABLERO}"
    f" con {TOTAL_CASILLAS_BARCO} casillas de barco.\n"
    "  - Disparas indicando fila y columna, por ejemplo: 3 5  (o 3,5).\n"
    "  - Si aciertas, vuelves a disparar. Si fallas, dispara la máquina.\n"
    "  - Gana quien hunda primero todos los barcos del rival.\n"
    "Símbolos:\n"
    f"  {SIMBOLO_AGUA} agua sin disparar    {SIMBOLO_AGUA_DISPARADA} agua disparada\n"
    f"  {SIMBOLO_BARCO} barco               {SIMBOLO_TOCADO} barco tocado\n"
)
MSG_TU_TABLERO = "TU TABLERO"
MSG_TABLERO_MAQUINA = "TABLERO DE LA MÁQUINA"
MSG_TURNO_JUGADOR = "\n=== TU TURNO ==="
MSG_TURNO_MAQUINA = "\n=== TURNO DE LA MÁQUINA ==="
MSG_PEDIR_COORDENADAS = (
    f"Introduce fila y columna (0-{TAMANO_TABLERO - 1}), por ejemplo '3 5': "
)
MSG_COORDENADA_INVALIDA = (
    f"Entrada no válida. Escribe dos números del 0 al {TAMANO_TABLERO - 1}."
)
MSG_DISPARO_REPETIDO = "Ya has disparado ahí. Prueba otra casilla."
MSG_TOCADO = "¡Tocado! Vuelves a disparar."
MSG_AGUA = "Agua. Turno de la máquina."
MSG_DISPARO_MAQUINA = "La máquina dispara a ({fila}, {columna}): {resultado}"
MSG_VICTORIA = "\n¡¡HAS GANADO!! Has hundido toda la flota enemiga."
MSG_DERROTA = "\nHas perdido. La máquina ha hundido toda tu flota."
MSG_SALIDA = "\nPartida interrumpida. ¡Hasta la próxima!"
MSG_ERROR_COLOCACION = "No se pudo colocar el barco '{nombre}' en el tablero."
MSG_COORDENADA_FUERA = "La casilla ({fila}, {columna}) está fuera del tablero."


