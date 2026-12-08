"""Análisis espectral de la señal recibida mediante FFT."""

import numpy as np


def calcular_espectro(senal, frecuencia_muestreo):
    """Calcula la magnitud del espectro de una señal real.

    Args:
        senal: arreglo 1-D de NumPy con las muestras de la señal.
        frecuencia_muestreo: frecuencia de muestreo en Hz.

    Returns:
        Tupla (frecuencias, magnitud) en Hz y magnitud normalizada.
    """
    senal = np.asarray(senal, dtype=float)
    n = senal.size
    frecuencias = np.fft.rfftfreq(n, d=1.0 / frecuencia_muestreo)
    magnitud = np.abs(np.fft.rfft(senal)) / n
    return frecuencias, magnitud
