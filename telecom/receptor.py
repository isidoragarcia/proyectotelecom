"""Receptor: evalua la senal recibida y calcula su espectro."""
from __future__ import annotations

import numpy as np

from telecom.componente import ComponenteEnlace


class Receptor(ComponenteEnlace):
    """Receptor que evalua potencia y calcula el espectro via FFT."""

    def __init__(self, id_componente, ancho_banda, frecuencia_muestreo,
                 umbral_deteccion):
        super().__init__(id_componente)
        self.__ancho_banda = ancho_banda
        self.__frecuencia_muestreo = frecuencia_muestreo
        self.umbral_deteccion = umbral_deteccion
        self.canales = {}

    @property
    def ancho_banda(self):
        return self.__ancho_banda

    @property
    def frecuencia_muestreo(self):
        return self.__frecuencia_muestreo

    def procesar(self, senal, ip_destino):
        return self.evaluar(senal)

    def evaluar(self, senal):
        recibida = True
        if senal.potencia < self.umbral_deteccion:
            recibida = False
        elif senal.frecuencia_muestreo != self.__frecuencia_muestreo:
            recibida = False
        return {"recibida": recibida}

    def calcular_espectro(self, senal):
        """Devuelve (frecuencias, magnitud) de la FFT, vectorizado."""
        datos = senal.datos
        n = datos.size
        espectro = np.fft.fft(datos)
        frecuencias = np.fft.fftfreq(n, d=1.0 / senal.frecuencia_muestreo)
        magnitud = np.abs(espectro) / n
        mitad = n // 2
        return frecuencias[:mitad], magnitud[:mitad]

    def snr_estimado(self, senal):
        """SNR aproximado a partir de la potencia util y la de ruido."""
        potencia_util = float(np.mean(senal.datos ** 2))
        potencia_ruido = getattr(senal, "ruido", 0.0)
        if potencia_ruido <= 0.0:
            return float("inf")
        return 10 * np.log10(potencia_util / potencia_ruido)