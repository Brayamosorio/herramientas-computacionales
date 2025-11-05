Feature: Gestión de Inventario
  Como usuario del sistema
  Quiero gestionar productos en el inventario
  Para mantener un control actualizado del stock

  Scenario: Crear un nuevo producto
    Given que el sistema está en funcionamiento
    When creo un producto con nombre "Laptop" precio 999.99 y stock 10
    Then el producto es creado exitosamente
    And puedo ver el producto en la lista de productos

  Scenario: Actualizar un producto existente
    Given que existe un producto con nombre "Laptop" precio 999.99 y stock 10
    When actualizo el precio a 1299.99 y el stock a 15
    Then el producto se actualiza correctamente
    And los nuevos valores se reflejan en el producto

  Scenario: Eliminar un producto
    Given que existe un producto con nombre "Laptop" precio 999.99 y stock 10
    When elimino el producto
    Then el producto es eliminado exitosamente
    And el producto ya no aparece en la lista

  Scenario: Validar datos de producto
    Given que el sistema está en funcionamiento
    When intento crear un producto con precio negativo -100
    Then recibo un error de validación
    And el producto no es creado

  Scenario: Actualizar producto inexistente
    Given que el sistema está en funcionamiento
    When intento actualizar un producto con ID 999
    Then recibo un error de producto no encontrado