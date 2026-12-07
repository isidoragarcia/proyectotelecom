import numpy as np

class Señal:
    def __init__(
        self, duracion, potencia, frecuencia_muestreo, datos, ruido=0.0
    ) -> None:
        self.duracion = duracion
        self.potencia = potencia  # [W]
        self.frecuencia_muestreo = frecuencia_muestreo  # [Hz]
        self.datos = datos
        self.ruido = ruido  # potencia de ruido acumulada [W]

    def __generar_onda(self):
        n = int(self.duracion * self.frecuencia_muestreo)  # cantidad de muestras
        t = np.arange(n) / self.frecuencia_muestreo        # todos los instantes a la vez
        amplitud = np.sqrt(2 * self.potencia)
        return amplitud * np.sin(2 * np.pi * self.frecuencia_portadora * t) # señal vectorizada