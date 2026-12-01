# Hundir la flota

Versión en Python de **Hundir la flota** para jugar contra la máquina desde el terminal.
Proyecto del Team Challenge del Sprint 5.

## Autor

| Integrante | Módulos |
|---|---|
| Jorge Duro | `variables.py`, `clases.py`, `funciones.py`, `main.py` |

## Instalación

```bash
git clone https://github.com/jduro99/Hundir_la_flota.git
cd Hundir_la_flota
pip install -r requirements.txt
```

## Cómo ejecutarlo

```bash
python main.py
```

## Cómo se juega

- Cada jugador (tú y la máquina) tiene un tablero de 10 x 10 con 10 barcos (20 casillas): 4 de 1 casilla, 3 de 2, 2 de 3 y 1 de 4. Se colocan al azar.
- Empiezas tú. Disparas escribiendo **fila y columna** (de 0 a 9), por ejemplo `3 5` o `3,5`.
- **Si aciertas, vuelves a disparar.** Si fallas, dispara la máquina (que también repite si acierta).
- Si disparas dos veces a la misma casilla, no cuenta y se te pide otra.
- Si escribes algo que no es una coordenada válida, el programa avisa y vuelve a preguntar.
- Gana quien hunda primero todos los barcos del rival. Para salir antes: `Ctrl+C`.

## Símbolos del tablero

| Símbolo | Significado |
|---|---|
| `~` | Agua sin disparar |
| `o` | Agua donde se ha disparado |
| `B` | Barco sin tocar |
| `X` | Barco tocado |

En el tablero de la máquina nunca se ven los barcos: solo los disparos que has hecho.

## Estructura del proyecto

```
Hundir-la-flota/
├── main.py            # arranca y ejecuta la partida
├── clases.py          # la clase Tablero
├── funciones.py       # funciones auxiliares del juego
├── variables.py       # constantes
├── requirements.txt   # dependencias (numpy)
├── README.md          # este archivo
├── AI_LOG.md          # registro de uso de IA
└── .gitignore
```