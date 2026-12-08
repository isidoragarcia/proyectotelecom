"""Gráficos bajo estándar IEEE (sin título superior, con caption inferior)."""

from pathlib import Path

import matplotlib.pyplot as plt

CARPETA_RESULTADOS = Path("resultados")


def _exportar_ieee(fig, ax, caption, ruta_pdf):
    """Aplica el formato IEEE común y exporta la figura a PDF vectorial.

    Agrega grilla, leyenda y un caption descriptivo bajo el gráfico, sin
    título superior. Crea la carpeta de destino si no existe.
    """
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(loc="upper right")
    fig.text(0.5, 0.01, caption, ha="center", fontsize=9, style="italic")
    fig.tight_layout(rect=[0, 0.05, 1, 1])
    ruta_pdf = Path(ruta_pdf)
    ruta_pdf.parent.mkdir(parents=True, exist_ok=True)
    # Sin fecha de creación: el mismo gráfico da el mismo archivo PDF
    fig.savefig(
        ruta_pdf,
        format="pdf",
        bbox_inches="tight",
        metadata={"CreationDate": None},
    )
    plt.close(fig)


def grafico_espectro(
    frecuencias,
    magnitud,
    ruta_pdf=CARPETA_RESULTADOS / "espectro.pdf",
    etiqueta="Señal recibida",
):
    """Exporta el espectro de magnitud a PDF bajo estándar IEEE."""
    fig, ax = plt.subplots(figsize=(7.0, 4.5))
    ax.plot(
        frecuencias, magnitud, color="#1f77b4", linewidth=1.2, label=etiqueta
    )
    ax.set_xlabel("Frecuencia [Hz]")
    ax.set_ylabel("Magnitud [V]")
    _exportar_ieee(
        fig,
        ax,
        "Fig. 1: Espectro de magnitud de la señal recibida tras la "
        "atenuación y el ruido térmico del canal físico.",
        ruta_pdf,
    )


def grafico_senal_tiempo(
    t,
    datos,
    ruta_pdf=CARPETA_RESULTADOS / "senal_tiempo.pdf",
    etiqueta="Señal recibida",
):
    """Exporta la señal en el dominio del tiempo a PDF bajo estándar IEEE."""
    fig, ax = plt.subplots(figsize=(7.0, 4.5))
    ax.plot(t, datos, color="#d62728", linewidth=1.0, label=etiqueta)
    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Amplitud [V]")
    _exportar_ieee(
        fig,
        ax,
        "Fig. 2: Señal recibida en el dominio del tiempo, con la "
        "atenuación y el ruido térmico aplicados por el canal.",
        ruta_pdf,
    )


def grafico_snr_vs_distancia(
    distancias,
    snr_db,
    ruta_pdf=CARPETA_RESULTADOS / "snr_vs_distancia.pdf",
    etiqueta="SNR en el receptor",
):
    """Exporta la curva SNR vs distancia a PDF bajo estándar IEEE."""
    fig, ax = plt.subplots(figsize=(7.0, 4.5))
    ax.plot(
        distancias,
        snr_db,
        color="#2ca02c",
        linewidth=1.2,
        marker="o",
        markersize=4,
        label=etiqueta,
    )
    ax.set_xlabel("Distancia [m]")
    ax.set_ylabel("SNR [dB]")
    _exportar_ieee(
        fig,
        ax,
        "Fig. 3: Relación señal a ruido (SNR) en función de la distancia "
        "entre transmisor y receptor.",
        ruta_pdf,
    )


def grafico_ber(
    ebn0_db,
    ber_simulada,
    ber_teorica,
    ruta_pdf=CARPETA_RESULTADOS / "ber_bpsk.pdf",
):
    """Exporta la curva BER vs Eb/N0 de BPSK (simulada y teórica) a PDF."""
    fig, ax = plt.subplots(figsize=(7.0, 4.5))
    ax.semilogy(
        ebn0_db,
        ber_teorica,
        color="#1f77b4",
        linewidth=1.2,
        label="BER teórica",
    )
    ax.semilogy(
        ebn0_db,
        ber_simulada,
        color="#d62728",
        linestyle="none",
        marker="o",
        markersize=5,
        label="BER simulada",
    )
    ax.set_xlabel("$E_b/N_0$ [dB]")
    ax.set_ylabel("Tasa de error de bits (BER)")
    _exportar_ieee(
        fig,
        ax,
        "Fig. 4: Tasa de error de bits de la modulación BPSK en función de "
        "Eb/N0: simulación vectorizada frente a la curva teórica.",
        ruta_pdf,
    )
