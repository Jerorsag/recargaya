import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from recarga import calcular_recarga

scenarios("../recarga.feature")


@given(parsers.parse('un usuario con plan "{plan}"'), target_fixture="contexto")
def usuario_con_plan(plan):
    return {"premium": plan == "premium", "resultado": None, "error": None}


@when(parsers.parse("intenta recargar {monto:d} pesos"))
def intenta_recargar(contexto, monto):
    try:
        contexto["resultado"] = calcular_recarga(monto, contexto["premium"])
    except ValueError as e:
        contexto["error"] = e


@when(parsers.parse("realiza una recarga de {monto:d} pesos"))
def realiza_recarga(contexto, monto):
    contexto["resultado"] = calcular_recarga(monto, contexto["premium"])


@then("la recarga es rechazada con error de monto inválido")
def recarga_rechazada(contexto):
    assert isinstance(contexto["error"], ValueError)


@then(parsers.parse("la bonificación de datos es {bonificacion:d} por ciento"))
def bonificacion_correcta(contexto, bonificacion):
    assert contexto["resultado"]["bonificacion_datos"] == float(bonificacion)
