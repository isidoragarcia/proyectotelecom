"""Generación y transmisión vectorizada de la onda portadora."""

import numpy as np

CONSTANTE_BOLTZMANN = 1.380649e-23  # [J/K]


def generar_onda(frecuencia_portadora, frecuencia_muestreo, duracion,
                 amplitud=1.0):
    """Genera una portadora senoidal muestreada.

    Args:
        frecuencia_portadora: frecuencia de la portadora en Hz.
        frecuencia_muestreo: frecuencia de muestreo en Hz.
        duracion: duración de la señal en segundos.
        amplitud: amplitud de la portadora en volts.

    Returns:
        Arreglo 1-D de NumPy con las muestras de la onda.
    """
    n = int(round(duracion * frecuencia_muestreo))
    t = np.arange(n) / frecuencia_muestreo
    return amplitud * np.sin(2 * np.pi * frecuencia_portadora * t)


def transmitir_onda(onda, coeficiente_amortiguacion, distancia,
                    temperatura, ancho_banda, frecuencia_muestreo,
                    semilla=None):
    """Aplica atenuación y ruido térmico de forma vectorizada.

    Args:
        onda: arreglo 1-D con las muestras transmitidas.
        coeficiente_amortiguacion: pérdida en dB/m.
        distancia: largo del enlace en metros.
        temperatura: temperatura del canal en kelvin.
        ancho_banda: ancho de banda en Hz.
        frecuencia_muestreo: frecuencia de muestreo en Hz.
        semilla: semilla opcional para el generador de ruido.

    Returns:
        Arreglo 1-D con la onda recibida (atenuada y con ruido).
    """
    perdida_db = coeficiente_amortiguacion * distancia
    ganancia = 10 ** (-perdida_db / 10)
    rng = np.random.default_rng(semilla)
    potencia_ruido = CONSTANTE_BOLTZMANN * temperatura * ancho_banda
    # Ruido gaussiano con desviación estándar sqrt(potencia de ruido)
    ruido = rng.normal(0.0, np.sqrt(potencia_ruido), onda.shape)
    return onda * ganancia + ruido