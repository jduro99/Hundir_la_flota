"""
Clases del juego Hundir la flota.

"""

import numpy as np

import variables


class Tablero:
    """
    Tablero de juego de un jugador.

    Attributes:
        id_jugador (str): Identificador del jugador (de quién es el tablero).
        tamano (int): Lado del tablero (tamano x tamano).
        barcos (dict): Nombre de cada barco y su eslora.
        tablero (np.ndarray): Barcos del jugador y disparos recibidos.
        disparos (np.ndarray): Solo los disparos recibidos, sin barcos.
        vidas (int): Casillas con barco que aún no han sido tocadas.
    """

    def __init__(self, id_jugador, tamano=variables.TAMANO_TABLERO,
                 barcos=variables.BARCOS):
        """
        Crea un tablero vacío (todo agua).

        Args:
            id_jugador (str): Identificador del jugador.
            tamano (int): Lado del tablero. Por defecto, el de variables.py.
            barcos (dict): Nombre de cada barco y su eslora. Por defecto,
                los de variables.py.
        """
        self.id_jugador = id_jugador
        self.tamano = tamano
        self.barcos = barcos
        self.tablero = self._crear_array()
        self.disparos = self._crear_array()
        self.vidas = 0

    def _crear_array(self):
        """
        Crea un array cuadrado lleno de agua sin disparar.

        Returns:
            np.ndarray: Array de tamano x tamano con SIMBOLO_AGUA.
        """
        return np.full((self.tamano, self.tamano), variables.SIMBOLO_AGUA)

    def _casillas_barco(self, fila, columna, eslora, orientacion):
        """
        Calcula las casillas que ocuparía un barco y comprueba si caben.

        Args:
            fila (int): Fila de la casilla de inicio.
            columna (int): Columna de la casilla de inicio.
            eslora (int): Número de casillas del barco.
            orientacion (str): "N", "S", "E" u "O".

        Returns:
            list | None: Lista de tuplas (fila, columna) si el barco queda
            entero dentro del tablero y sin pisar a otro. None si no cabe.
        """
        d_fila, d_columna = variables.ORIENTACIONES[orientacion]
        casillas = []
        for i in range(eslora):
            f = fila + d_fila * i
            c = columna + d_columna * i
            dentro = 0 <= f < self.tamano and 0 <= c < self.tamano
            if not dentro or self.tablero[f, c] != variables.SIMBOLO_AGUA:
                return None
            casillas.append((f, c))
        return casillas

    def _colocar_barco(self, eslora):
        """
        Intenta colocar un barco en una posición y orientación al azar.

        Args:
            eslora (int): Número de casillas del barco.

        Returns:
            bool: True si se ha colocado, False si esa posición no valía.
        """
        fila = np.random.randint(self.tamano)
        columna = np.random.randint(self.tamano)
        orientaciones = list(variables.ORIENTACIONES)
        orientacion = orientaciones[np.random.randint(len(orientaciones))]

        casillas = self._casillas_barco(fila, columna, eslora, orientacion)
        if casillas is None:
            return False
        for f, c in casillas:
            self.tablero[f, c] = variables.SIMBOLO_BARCO
        return True

    def colocar_barcos(self):
        """
        Coloca todos los barcos de forma aleatoria.

        Empieza por los más largos, que son los que más cuesta colocar.
        Reinicia los arrays, así que se puede llamar más de una vez.

        Raises:
            RuntimeError: Si un barco no se logra colocar tras
                MAX_INTENTOS_COLOCACION intentos.
        """
        self.tablero = self._crear_array()
        self.disparos = self._crear_array()
        self.vidas = 0

        por_eslora = sorted(self.barcos.items(), key=lambda b: b[1], reverse=True)
        for nombre, eslora in por_eslora:
            for _ in range(variables.MAX_INTENTOS_COLOCACION):
                if self._colocar_barco(eslora):
                    self.vidas += eslora
                    break
            else:
                raise RuntimeError(
                    variables.MSG_ERROR_COLOCACION.format(nombre=nombre)
                )

    def recibir_disparo(self, fila, columna):
        """
        Procesa un disparo en la casilla (fila, columna).

        Marca el resultado en los dos arrays (tablero y disparos).

        Args:
            fila (int): Fila del disparo, de 0 a tamano - 1.
            columna (int): Columna del disparo, de 0 a tamano - 1.

        Returns:
            str: RESULTADO_TOCADO, RESULTADO_AGUA o RESULTADO_REPETIDO.

        Raises:
            ValueError: Si la casilla está fuera del tablero.
        """
        # Los índices negativos en NumPy no dan error (cuentan desde el final),
        # así que hay que comprobar el rango a mano.
        if not (0 <= fila < self.tamano and 0 <= columna < self.tamano):
            raise ValueError(
                variables.MSG_COORDENADA_FUERA.format(fila=fila, columna=columna)
            )

        if self.disparos[fila, columna] != variables.SIMBOLO_AGUA:
            return variables.RESULTADO_REPETIDO

        if self.tablero[fila, columna] == variables.SIMBOLO_BARCO:
            self.tablero[fila, columna] = variables.SIMBOLO_TOCADO
            self.disparos[fila, columna] = variables.SIMBOLO_TOCADO
            self.vidas -= 1
            return variables.RESULTADO_TOCADO

        self.tablero[fila, columna] = variables.SIMBOLO_AGUA_DISPARADA
        self.disparos[fila, columna] = variables.SIMBOLO_AGUA_DISPARADA
        return variables.RESULTADO_AGUA

    def quedan_barcos(self):
        """
        Indica si al jugador le quedan casillas de barco sin tocar.

        Returns:
            bool: True si quedan barcos, False si todos están hundidos.
        """
        return self.vidas > 0

    def mostrar(self, ocultar_barcos=False):
        """
        Imprime el tablero con los índices de fila y columna.

        Args:
            ocultar_barcos (bool): Si es True, muestra solo los disparos
                recibidos (array `disparos`), sin revelar dónde están los barcos.
        """
        array = self.disparos if ocultar_barcos else self.tablero
        ancho = len(str(self.tamano - 1))

        cabecera = " ".join(f"{i:>{ancho}}" for i in range(self.tamano))
        print(" " * (ancho + 1) + cabecera)
        for i, fila in enumerate(array):
            print(f"{i:>{ancho}} " + " ".join(f"{s:>{ancho}}" for s in fila))