import pytest
from recarga import calcular_recarga


# --- Ciclo 1: validación de rango ---

def test_monto_menor_al_minimo_lanza_error():
    with pytest.raises(ValueError):
        calcular_recarga(999)


def test_monto_mayor_al_maximo_lanza_error():
    with pytest.raises(ValueError):
        calcular_recarga(50001)


# --- Ciclo 2: bonificación 10% para montos >= $10.000 ---

def test_monto_1000_sin_bonificacion():
    resultado = calcular_recarga(1000)
    assert resultado["bonificacion_datos"] == 0.0


def test_monto_5000_sin_bonificacion():
    resultado = calcular_recarga(5000)
    assert resultado["bonificacion_datos"] == 0.0


def test_monto_9999_sin_bonificacion():
    resultado = calcular_recarga(9999)
    assert resultado["bonificacion_datos"] == 0.0


def test_monto_10000_bonificacion_10_porciento():
    resultado = calcular_recarga(10000)
    assert resultado["bonificacion_datos"] == 10.0


def test_monto_20000_bonificacion_10_porciento():
    resultado = calcular_recarga(20000)
    assert resultado["bonificacion_datos"] == 10.0


def test_monto_29999_bonificacion_10_porciento():
    resultado = calcular_recarga(29999)
    assert resultado["bonificacion_datos"] == 10.0


# --- Ciclo 3: bonificación 25% para montos >= $30.000 ---

def test_monto_30000_bonificacion_25_porciento():
    resultado = calcular_recarga(30000)
    assert resultado["bonificacion_datos"] == 25.0


def test_monto_50000_bonificacion_25_porciento():
    resultado = calcular_recarga(50000)
    assert resultado["bonificacion_datos"] == 25.0


# --- Ciclo 4: bonificación adicional +5% para usuarios premium ---

def test_premium_con_bono_10_recibe_15_porciento():
    resultado = calcular_recarga(10000, premium=True)
    assert resultado["bonificacion_datos"] == 15.0


def test_premium_con_bono_25_recibe_30_porciento():
    resultado = calcular_recarga(30000, premium=True)
    assert resultado["bonificacion_datos"] == 30.0


def test_premium_sin_bono_base_recibe_0_porciento():
    resultado = calcular_recarga(5000, premium=True)
    assert resultado["bonificacion_datos"] == 0.0


def test_resultado_incluye_campo_premium_verdadero():
    resultado = calcular_recarga(10000, premium=True)
    assert resultado["premium"] is True


def test_resultado_incluye_campo_premium_falso():
    resultado = calcular_recarga(10000, premium=False)
    assert resultado["premium"] is False


def test_resultado_incluye_monto_original():
    resultado = calcular_recarga(15000)
    assert resultado["monto"] == 15000
