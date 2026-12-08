"""Pruebas de la modulación BPSK y de la tasa de error de bits."""

import numpy as np

from telecom.modulacion import (
    ber_teorica_bpsk,
    demodular_bpsk,
    generar_bits,
    modular_bpsk,
    simular_ber,
    sumar_ruido_awgn,
)


def test_modulacion_bpsk_asigna_mas_y_menos_amplitud():
    simbolos = modular_bpsk(np.array([1, 0, 1, 1, 0]), amplitud=2.0)
    assert np.array_equal(simbolos, [2.0, -2.0, 2.0, 2.0, -2.0])


def test_sin_ruido_se_recuperan_todos_los_bits():
    rng = np.random.default_rng(0)
    bits = generar_bits(1_000, rng)
    assert np.array_equal(demodular_bpsk(modular_bpsk(bits)), bits)


def test_ruido_awgn_genera_una_fila_por_cada_ebn0():
    rng = np.random.default_rng(0)
    simbolos = modular_bpsk(generar_bits(100, rng))
    recibidos = sumar_ruido_awgn(simbolos, np.array([0, 5, 10]), rng)
    assert recibidos.shape == (3, 100)


def test_ber_teorica_en_0_db():
    # Valor conocido de BPSK: 1/2 erfc(1) = 0,0786
    assert abs(ber_teorica_bpsk(0) - 0.0786) < 1e-4


def test_ber_simulada_coincide_con_la_teorica():
    rng = np.random.default_rng(42)
    ebn0_db = np.array([0, 2, 4])
    ber_simulada = simular_ber(ebn0_db, 200_000, rng)
    ber_teorica = ber_teorica_bpsk(ebn0_db)
    assert np.allclose(ber_simulada, ber_teorica, rtol=0.1)


def test_ber_baja_al_aumentar_eb_n0():
    rng = np.random.default_rng(1)
    ber = simular_ber(np.arange(0, 7), 100_000, rng)
    assert np.all(np.diff(ber) < 0)
