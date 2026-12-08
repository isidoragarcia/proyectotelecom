"""Graficos bajo estandar IEEE (sin titulo banner, caption inferior)."""

from __future__ import annotations

import matplotlib.pyplot as plt


def grafico_espectro(
    frecuencias, magnitud, ruta_pdf="espectro.pdf", etiqueta="Senal recibida"
):
    """Exporta el espectro de magnitud a PDF bajo estandar IEEE."""
    fig, ax = plt.subplots(figsize=(7.0, 4.5))
    ax.plot(frecuencias, magnitud, color="#1f77b4", linewidth=1.2, label=etiqueta)
    ax.set_xlabel("Frecuencia [Hz]")
    ax.set_ylabel("Magnitud [V]")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(loc="upper right")
    fig.text(
        0.5,
        0.01,
        "Fig. 1: Espectro de magnitud de la senal recibida tras "
        "atenuacion y ruido termico en el canal fisico.",
        ha="center",
        fontsize=9,
        style="italic",
    )
    fig.tight_layout(rect=[0, 0.05, 1, 1])
    # Sin fecha de creación: el mismo gráfico da el mismo archivo PDF
    fig.savefig(
        ruta_pdf,
        format="pdf",
        bbox_inches="tight",
        metadata={"CreationDate": None},
    )
    plt.close(fig)


def grafico_senal_tiempo(
    t, datos, ruta_pdf="senal_tiempo.pdf", etiqueta="Senal recibida"
):
    """Exporta la senal en el dominio del tiempo bajo estandar IEEE."""
    fig, ax = plt.subplots(figsize=(7.0, 4.5))
    ax.plot(t, datos, color="#d62728", linewidth=1.0, label=etiqueta)
    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Amplitud [V]")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(loc="upper right")
    fig.text(
        0.5,
        0.01,
        "Fig. 2: Senal recibida en el dominio del tiempo, con "
        "atenuacion y ruido termico aplicados por el canal.",
        ha="center",
        fontsize=9,
        style="italic",
    )
    fig.tight_layout(rect=[0, 0.05, 1, 1])
    # Sin fecha de creación: el mismo gráfico da el mismo archivo PDF
    fig.savefig(
        ruta_pdf,
        format="pdf",
        bbox_inches="tight",
        metadata={"CreationDate": None},
    )
    plt.close(fig)
