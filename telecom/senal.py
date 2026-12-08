import numpy as np


class Señal:
    def __init__(
        self,
        duracion,
        potencia,
        frecuencia_muestreo,
        datos,
        ruido=0.0,
        frecuencia_portadora=1000.0,
    ) -> None:
        self.duracion = duracion
        self.potencia = potencia  # [W]
        self.frecuencia_muestreo = frecuencia_muestreo  # [Hz]
        self.frecuencia_portadora = frecuencia_portadora  # [Hz]
        self.datos = datos
        self.ruido = ruido  # potencia de ruido acumulada [W]
        self.muestras = self.__generar_onda()  # la onda como arreglo de numpy

    def __generar_onda(self):
        # Portadora senoidal muestreada, calculada sobre todos los instantes
        # a la vez (sin ciclos for). Con amplitud sqrt(2P) la potencia media
        # de la onda es P.
        n = int(self.duracion * self.frecuencia_muestreo)
        t = np.arange(n) / self.frecuencia_muestreo
        amplitud = np.sqrt(2 * self.potencia)
        return amplitud * np.sin(2 * np.pi * self.frecuencia_portadora * t)
