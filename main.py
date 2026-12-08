"""Punto de entrada del simulador de telecomunicaciones.

Para la demostración, cambiar los parámetros de abajo y volver a correr:
    python main.py
"""

from telecom.simulacion import ejecutar

# Parámetros de la simulación (cambiar aquí para la demostración)
DISTANCIA_M = 1_000  # largo total del enlace [m]
CANTIDAD_PAQUETES = 500  # paquetes que envía el transmisor
SEMILLA = 42  # misma semilla = mismos resultados

if __name__ == "__main__":
    ejecutar(DISTANCIA_M, CANTIDAD_PAQUETES, SEMILLA)
