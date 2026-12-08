"""Orquestacion de la simulacion del enlace de telecomunicaciones.

Construye la cadena TX -> R1 -> R2 -> R3 -> RX, genera trafico, lo
transmite y audita el registro con busqueda binaria. Se invoca desde
main.py mediante ejecutar().
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import numpy as np

from telecom.canal import Canal
from telecom.enrutador import Enrutador
from telecom.modulacion import ber_teorica_bpsk, simular_ber
from telecom.receptor import Receptor
from telecom.registro import RegistroPaquetes
from telecom.transmisor import Transmisor
from telecom.visualizacion import grafico_ber, grafico_espectro

CARPETA_RESULTADOS = Path("resultados")
# Barrido de la curva BER de BPSK (innovación)
EBN0_DB = np.arange(0, 9)  # [dB]
CANTIDAD_BITS_BER = 500_000

# Parametros del escenario base (ajustables)
ANCHO_BANDA_HZ = 8_000.0
FRECUENCIA_MUESTREO_HZ = 20_000.0
POTENCIA_TX_W = 1.0
COEF_AMORTIGUACION = 0.005  # dB/m
TEMPERATURA_K = 290.0
UMBRAL_DETECCION_W = 1e-12
DISTANCIA_M = 1_000.0

IP_RECEPTOR = "10.0.3.20"
IP_TRANSMISOR = "10.0.1.10"
MAC_RECEPTOR = "aa:bb:cc:00:03:14"


def construir_enlace(distancia_m: float = DISTANCIA_M, semilla=None):
    """Construye la cadena física y la red de tres enrutadores en serie.

    Topología:  [TX] -- R1 -- R2 -- R3 -- [RX]

    La semilla fija el ruido de los canales; con None cambia en cada
    ejecución.
    """
    transmisor = Transmisor(
        "TX-01", POTENCIA_TX_W, ANCHO_BANDA_HZ, FRECUENCIA_MUESTREO_HZ
    )
    receptor = Receptor(
        "RX-01",
        ANCHO_BANDA_HZ,
        FRECUENCIA_MUESTREO_HZ,
        UMBRAL_DETECCION_W,
        MAC_RECEPTOR,
    )

    r1 = Enrutador("R1", "10.0.1.1")
    r2 = Enrutador("R2", "10.0.2.1")
    r3 = Enrutador("R3", "10.0.3.1")

    # Tabla de rutas (Hash) por prefijo de red
    r1.agregar_ruta("10.0.1.0/24", "R1")
    r1.agregar_ruta("10.0.2.0/24", "R2")
    r1.agregar_ruta("10.0.3.0/24", "R2")
    r2.agregar_ruta("10.0.1.0/24", "R1")
    r2.agregar_ruta("10.0.2.0/24", "R2")
    r2.agregar_ruta("10.0.3.0/24", "R3")
    r3.agregar_ruta("10.0.1.0/24", "R2")
    r3.agregar_ruta("10.0.2.0/24", "R2")
    r3.agregar_ruta("10.0.3.0/24", "R3")

    # Canales fisicos entre cada par (con distancia del tramo)
    # Son cuatro canales: TX-R1, R1-R2, R2-R3 y R3-RX
    tramo = distancia_m / 4.0
    # Un solo generador para el ruido de los 4 canales: si cada canal
    # tuviera uno propio con la misma semilla, todos sumarían el mismo ruido
    rng = np.random.default_rng(semilla)
    canal_tx_r1 = Canal(
        "C-TX-R1",
        ANCHO_BANDA_HZ,
        COEF_AMORTIGUACION,
        TEMPERATURA_K,
        tramo,
        rng=rng,
    )
    canal_r1_r2 = Canal(
        "C-R1-R2",
        ANCHO_BANDA_HZ,
        COEF_AMORTIGUACION,
        TEMPERATURA_K,
        tramo,
        rng=rng,
    )
    canal_r2_r3 = Canal(
        "C-R2-R3",
        ANCHO_BANDA_HZ,
        COEF_AMORTIGUACION,
        TEMPERATURA_K,
        tramo,
        rng=rng,
    )
    canal_r3_rx = Canal(
        "C-R3-RX",
        ANCHO_BANDA_HZ,
        COEF_AMORTIGUACION,
        TEMPERATURA_K,
        tramo,
        rng=rng,
    )

    # Conectar TX -> R1 y R3 -> RX (los enrutadores entre sí)
    transmisor.conectar(canal_tx_r1, r1)
    r1.conectar(r2, canal_r1_r2)
    r2.conectar(r3, canal_r2_r3)
    r3.conectar_host(receptor, canal_r3_rx, IP_RECEPTOR)

    return transmisor, receptor, [r1, r2, r3]


def generar_trafico(cantidad: int, semilla: int):
    """Genera paquetes con ids crecientes y algunos defectuosos."""
    rng = np.random.default_rng(semilla)
    tipos = rng.choice(
        ["ok", "sin_ruta", "ttl", "mac"],
        size=cantidad,
        p=[0.85, 0.05, 0.05, 0.05],
    )
    paquetes = []
    for i, tipo in enumerate(tipos, start=1):
        ip_destino = "10.0.9.7" if tipo == "sin_ruta" else IP_RECEPTOR
        mac = "de:ad:be:ef:00:00" if tipo == "mac" else MAC_RECEPTOR
        ttl = 2 if tipo == "ttl" else 16
        paquetes.append(
            {
                "id": i,
                "ip_origen": IP_TRANSMISOR,
                "ip_destino": ip_destino,
                "mac": mac,
                "ttl": ttl,
                "carga": f"dato-{i}",
            }
        )
    return paquetes


def exportar_espectro(receptor, carpeta: Path = CARPETA_RESULTADOS):
    """Calcula la FFT de la última señal que llegó al receptor y exporta su
    espectro a PDF. Devuelve la ruta del PDF, o None si no llegó ninguna señal.
    """
    senal = receptor.ultima_senal
    if senal is None:
        return None
    frecuencias, magnitud = receptor.calcular_espectro(
        senal.muestras, senal.frecuencia_muestreo
    )
    carpeta.mkdir(parents=True, exist_ok=True)
    ruta_pdf = carpeta / "espectro.pdf"
    grafico_espectro(frecuencias, magnitud, ruta_pdf=ruta_pdf)
    return ruta_pdf


def exportar_ber(semilla=None, carpeta: Path = CARPETA_RESULTADOS):
    """Simula la BER de BPSK para varios Eb/N0 y exporta el gráfico.

    Devuelve (ebn0_db, ber_simulada, ber_teorica, ruta_pdf).
    """
    rng = np.random.default_rng(semilla)
    ber_simulada = simular_ber(EBN0_DB, CANTIDAD_BITS_BER, rng)
    ber_teorica = ber_teorica_bpsk(EBN0_DB)
    ruta_pdf = carpeta / "ber_bpsk.pdf"
    grafico_ber(EBN0_DB, ber_simulada, ber_teorica, ruta_pdf=ruta_pdf)
    return EBN0_DB, ber_simulada, ber_teorica, ruta_pdf


def ejecutar(
    distancia_m: float = DISTANCIA_M,
    cantidad_paquetes: int = 500,
    semilla: int = 42,
) -> None:
    """Ejecuta la simulación completa y muestra el reporte por consola.

    Args:
        distancia_m: largo total del enlace en metros.
        cantidad_paquetes: cantidad de paquetes a enviar.
        semilla: semilla aleatoria, para que los resultados se repitan.
    """

    transmisor, receptor, enrutadores = construir_enlace(distancia_m, semilla)

    print("=" * 62)
    print(" SIMULACION DE ENLACE DE TELECOMUNICACIONES (EL4203 - Op. C)")
    print("=" * 62)
    print(f"Distancia total      : {distancia_m:,.0f} m")
    print(f"Paquetes a enviar    : {cantidad_paquetes}")
    print(f"Enrutadores          : {[e.id_componente for e in enrutadores]}")
    print(f"Receptor             : {receptor.id_componente}")
    print("-" * 62)

    # Los paquetes esperan en el buffer FIFO del transmisor
    paquetes = generar_trafico(cantidad_paquetes, semilla)
    for p in paquetes:
        transmisor.encolar(p, p["ip_destino"])

    # Se transmiten en orden de llegada y se registra el resultado real.
    # Como la cola es FIFO, los ids llegan crecientes y el registro queda
    # ordenado, que es lo que necesita la busqueda binaria.
    registro = RegistroPaquetes()
    while transmisor.pendientes() > 0:
        paquete, resultado = transmisor.despachar()
        registro.registrar(
            paquete["id"],
            paquete["ip_destino"],
            resultado["recibida"],
            resultado["potencia"],
            resultado["motivo"],
        )

    errores = registro.buscar_errores()
    print(f"Paquetes recibidos   : {len(paquetes) - len(errores)}")
    print(f"Paquetes con error   : {len(errores)}")
    for motivo, cantidad in sorted(
        Counter(e["motivo"] for e in errores).items()
    ):
        print(f"  {motivo:<28}: {cantidad}")
    print("-" * 62)

    # Auditoria: búsqueda binaria recursiva sobre ids concretos
    objetivos = (
        1,
        len(paquetes) // 2,
        cantidad_paquetes,
        cantidad_paquetes + 99,
    )
    print("Auditoria con busqueda binaria recursiva:")
    for objetivo in objetivos:
        entrada = registro.buscar_binaria_recursiva(objetivo)
        if entrada is None:
            print(f"  Paquete #{objetivo}: no existe en el registro")
        else:
            estado = "recibido" if entrada["recibida"] else entrada["motivo"]
            print(
                f"  Paquete #{objetivo}: id={entrada['id']} "
                f"ip_destino={entrada['ip_destino']} estado={estado}"
            )

    print("-" * 62)

    # Análisis espectral (FFT) de la señal que llegó al receptor
    ruta_pdf = exportar_espectro(receptor)
    if ruta_pdf is None:
        print("Espectro              : no llegó ninguna señal al receptor")
    else:
        print(f"Espectro exportado    : {ruta_pdf}")
    print("-" * 62)

    # Innovación: modulación BPSK y tasa de error de bits (BER)
    ebn0_db, ber_simulada, ber_teorica, ruta_ber = exportar_ber(semilla)
    print(f"Modulación BPSK ({CANTIDAD_BITS_BER:,} bits por punto):")
    print("  Eb/N0 [dB]   BER simulada   BER teórica")
    for ebn0, simulada, teorica in zip(ebn0_db, ber_simulada, ber_teorica):
        print(f"  {ebn0:>10.0f}   {simulada:>12.2e}   {teorica:>11.2e}")
    print(f"Curva BER exportada   : {ruta_ber}")

    print("-" * 62)
    print("Simulación finalizada correctamente.")


if __name__ == "__main__":
    ejecutar()
