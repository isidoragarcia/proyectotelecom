"""Canal fisico: aplica atenuacion por distancia y ruido termico."""

from __future__ import annotations

import numpy as np

from telecom.componente import ComponenteEnlace

K_BOLTZMANN = 1.38e-23


class Canal(ComponenteEnlace):
    """Medio fisico entre dos componentes del enlace."""

    def __init__(
        self,
        id_componente,
        ancho_banda,
        coeficiente_amortiguacion,
        temperatura,
        distancia=1.0,
    ):
        super().__init__(id_componente)
        self.__ancho_banda = ancho_banda
        self.coeficiente_amortiguacion = coeficiente_amortiguacion
        self.temperatura = temperatura
        self.__distancia = distancia
        self.extremo_a = None
        self.extremo_b = None

    @property
    def ancho_banda(self):
        return self.__ancho_banda

    def __aplicar_atenuacion(self, senal):
        """Atenua la senal completa de forma vectorizada."""
        perdida_db = self.coeficiente_amortiguacion * self.__distancia
        factor = 10 ** (-perdida_db / 10)
        senal.datos = senal.datos * factor
        senal.potencia *= factor

    def __aplicar_ruido_termico(self, senal):
        """Suma ruido gaussiano vectorizado (proporcional a la senal)."""
        potencia_ruido = 1e-4 * senal.potencia  # 0.01% de la potencia
        sigma = np.sqrt(potencia_ruido)
        ruido = np.random.normal(0.0, sigma, size=senal.datos.shape)
        senal.datos = senal.datos + ruido
        senal.ruido = potencia_ruido

    def unir(self, a, b):
        self.extremo_a = a
        self.extremo_b = b

    def enviar(self, senal, ip_destino, desde):
        hacia = self.extremo_b if desde is self.extremo_a else self.extremo_a
        self.__aplicar_atenuacion(senal)
        self.__aplicar_ruido_termico(senal)
        return hacia.procesar(senal, ip_destino)

    def propagar(self, senal):
        """Aplica atenuacion y ruido termico de forma vectorizada."""
        self.__aplicar_atenuacion(senal)
        self.__aplicar_ruido_termico(senal)
