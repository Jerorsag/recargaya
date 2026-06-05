Feature: Cálculo de recargas de celular
  Como operador de RecargaYa
  Quiero calcular el valor final de una recarga
  Para aplicar bonificaciones de datos correctamente

  Scenario: Monto por debajo del mínimo permitido
    Given un usuario con plan "normal"
    When intenta recargar 999 pesos
    Then la recarga es rechazada con error de monto inválido

  Scenario: Monto por encima del máximo permitido
    Given un usuario con plan "normal"
    When intenta recargar 50001 pesos
    Then la recarga es rechazada con error de monto inválido

  Scenario: Recarga mínima para recibir bonificación del 10%
    Given un usuario con plan "normal"
    When realiza una recarga de 10000 pesos
    Then la bonificación de datos es 10 por ciento

  Scenario: Recarga mínima para recibir bonificación del 25%
    Given un usuario con plan "normal"
    When realiza una recarga de 30000 pesos
    Then la bonificación de datos es 25 por ciento

  Scenario: Usuario premium recibe bonificación adicional
    Given un usuario con plan "premium"
    When realiza una recarga de 30000 pesos
    Then la bonificación de datos es 30 por ciento

  Scenario Outline: Cálculo de bonificación según monto y plan
    Given un usuario con plan "<plan>"
    When realiza una recarga de <monto> pesos
    Then la bonificación de datos es <bonificacion> por ciento

    Examples:
      | plan    | monto | bonificacion |
      | normal  | 5000  | 0            |
      | normal  | 10000 | 10           |
      | normal  | 30000 | 25           |
      | premium | 10000 | 15           |
      | premium | 30000 | 30           |
