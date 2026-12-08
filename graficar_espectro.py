"""Exporta el espectro de la señal recibida en PDF (estándar IEEE)."""

import matplotlib.pyplot as plt

from telecom.espectro import calcular_espectro
from telecom.onda import generar_onda, transmitir_onda

FS = 20_000.0          # [Hz]
F_PORTADORA = 1_000.0  # [Hz]
DURACION = 0.05        # [s]


def graficar(archivo="espectro.pdf"):
    """Genera y exporta el espectro de magnitud de la señal recibida."""
    onda_tx = generar_onda(F_PORTADORA, FS, DURACION)
    onda_rx = transmitir_onda(onda_tx, 0.005, 1_000.0, 290.0, 8_000.0,
                              FS, semilla=42)
    frecuencias, magnitud = calcular_espectro(onda_rx, FS)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(frecuencias, magnitud, color="tab:blue", linewidth=1.2,
            label="Señal recibida")
    ax.set_xlabel("Frecuencia [Hz]")
    ax.set_ylabel("Magnitud [V]")
    ax.grid(True, which="both", alpha=0.4)
    ax.legend(loc="upper right")
    fig.text(0.5, 0.01,
             "Espectro de magnitud de la señal recibida tras atenuación "
             "y ruido térmico (FFT).",
             ha="center", fontsize=9)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(archivo, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    graficar()