"""Modulación digital BPSK y tasa de error de bits (BER), vectorizadas.

Cada bit se transmite como un símbolo de amplitud +A (bit 1) o -A (bit 0).
El canal suma ruido blanco gaussiano y el receptor decide cada bit por el
signo de lo recibido. Todo se hace con operaciones de NumPy sobre arreglos
completos, sin ciclos for.
"""

import numpy as np
from scipy.special import erfc


def generar_bits(cantidad, rng):
    """Genera `cantidad` bits aleatorios (0 o 1) con el generador `rng`."""
    return rng.integers(0, 2, size=cantidad)


def modular_bpsk(bits, amplitud=1.0):
    """Convierte los bits en símbolos BPSK: 1 -> +A, 0 -> -A."""
    return amplitud * (2 * np.asarray(bits) - 1)


def demodular_bpsk(simbolos):
    """Decide cada bit por el signo del símbolo recibido (> 0 -> 1)."""
    return (np.asarray(simbolos) > 0).astype(int)


def sumar_ruido_awgn(simbolos, ebn0_db, rng, amplitud=1.0):
    """Suma ruido gaussiano para una o varias relaciones Eb/N0 [dB].

    Con un símbolo por bit, la energía por bit es Eb = A^2 y el ruido tiene
    varianza N0/2 = Eb / (2 Eb/N0). Si `ebn0_db` es un arreglo de largo M,
    devuelve una matriz de M x N: una fila por cada Eb/N0, calculadas todas
    a la vez por broadcasting.
    """
    ebn0 = 10 ** (np.atleast_1d(ebn0_db) / 10)
    sigma = np.sqrt(amplitud**2 / (2 * ebn0))
    ruido = rng.normal(0.0, 1.0, size=(sigma.size, np.size(simbolos)))
    return simbolos + sigma[:, np.newaxis] * ruido


def tasa_error_bits(bits_enviados, bits_recibidos):
    """Fracción de bits recibidos con error (BER), por fila si es matriz."""
    return np.mean(bits_recibidos != bits_enviados, axis=-1)


def ber_teorica_bpsk(ebn0_db):
    """BER teórica de BPSK en canal AWGN: 1/2 erfc(sqrt(Eb/N0))."""
    ebn0 = 10 ** (np.asarray(ebn0_db) / 10)
    return 0.5 * erfc(np.sqrt(ebn0))


def simular_ber(ebn0_db, cantidad_bits, rng, amplitud=1.0):
    """Simula la transmisión BPSK y devuelve la BER para cada Eb/N0 [dB].

    Se envían los mismos `cantidad_bits` bits para todas las Eb/N0, sin
    ciclos for: el ruido de todos los niveles se genera en una sola matriz.
    """
    bits = generar_bits(cantidad_bits, rng)
    simbolos = modular_bpsk(bits, amplitud)
    recibidos = sumar_ruido_awgn(simbolos, ebn0_db, rng, amplitud)
    return tasa_error_bits(bits, demodular_bpsk(recibidos))
