"""Representacion de una senal de telecomunicaciones."""

from __future__ import annotations

import numpy as np


class Senal:
    """Senal discreta muestreada, almacenada como arreglo de NumPy."""

    def __init__(
        self,
        duracion,
        potencia,
        frecuencia_muestreo,
        datos=None,
        frecuencia_portadora=1000.0,
    ):
        self.duracion = duracion
        self.potencia = potencia
        self.frecuencia_muestreo = frecuencia_muestreo
        self.frecuencia_portadora = frecuencia_portadora
        if datos is None:
            datos = self._generar_onda()
        self.datos = np.asarray(datos, dtype=float)

    def _generar_onda(self):
        """Genera una onda senoidal vectorizada (sin ciclos for)."""
        n = int(self.duracion * self.frecuencia_muestreo)
        t = np.arange(n) / self.frecuencia_muestreo
        amplitud = np.sqrt(2.0 * self.potencia)
        return amplitud * np.sin(2 * np.pi * self.frecuencia_portadora * t)

    def potencia_media(self):
        """Potencia media de la senal (vectorizado)."""
        return float(np.mean(self.datos**2))
