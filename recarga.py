_MONTO_MINIMO = 1000
_MONTO_MAXIMO = 50000
_UMBRAL_BONO_ALTO = 30000
_UMBRAL_BONO_BAJO = 10000
_BONO_ALTO = 25.0
_BONO_BAJO = 10.0
_BONO_PREMIUM = 5.0


def calcular_recarga(monto, premium=False):
    if monto < _MONTO_MINIMO or monto > _MONTO_MAXIMO:
        raise ValueError(f"Monto {monto} fuera del rango permitido ({_MONTO_MINIMO}-{_MONTO_MAXIMO})")
    bonificacion = 0.0
    if monto >= _UMBRAL_BONO_ALTO:
        bonificacion = _BONO_ALTO
    elif monto >= _UMBRAL_BONO_BAJO:
        bonificacion = _BONO_BAJO
    if premium and bonificacion > 0:
        bonificacion += _BONO_PREMIUM
    return {"monto": monto, "bonificacion_datos": bonificacion, "premium": premium}
