"""Pruebas del análisis espectral."""

import numpy as np

from telecom.espectro import calcular_espectro


def test_fft_detecta_frecuencia_de_senoidal():
    fs = 1_000.0
    n = 1_000
    t = np.arange(n) / fs
    senal = np.sin(2 * np.pi * 50.0 * t)
    frecuencias, magnitud = calcular_espectro(senal, fs)
    pico = frecuencias[np.argmax(magnitud)]
    assert abs(pico - 50.0) < 1.0


def test_fft_magnitud_nula_sin_senal():
    frecuencias, magnitud = calcular_espectro(np.zeros(256), 1_000.0)
    assert np.allclose(magnitud, 0.0)
