# Día 14 · Máquina de café

Versión en español del [Día 14](../../day14/README.md).

## Descripción del proyecto

Crear una máquina de café que sirva expreso, latte y capuchino. La máquina lleva un registro de sus ingredientes y del dinero mientras atiende a varios clientes.

## Requisitos

1. **Solicitar una bebida**
   - Mostrar las bebidas disponibles y pedir al cliente que elija una.
   - Usar su elección para decidir qué hacer.
   - Mostrar el menú nuevamente al terminar cada acción.

2. **Apagar la máquina**
   - El requisito original indica que el comando `off` debe detener el programa.
   - En esta versión, el cierre se ofrece desde el menú de configuración.

3. **Mostrar un reporte**
   - Mostrar los recursos actuales y el dinero acumulado.

   Ejemplo:

   ```text
   Agua: 100 ml
   Leche: 50 ml
   Café: 76 g
   Dinero: $2.50
   ```

4. **Comprobar los recursos**
   - Antes de preparar una bebida, comprobar que haya suficiente de cada ingrediente.
   - Si falta agua, leche o café, informar al cliente de que hace falta recargar.

5. **Procesar las monedas**
   - Si hay suficientes ingredientes, pedir las monedas al cliente.
   - Valores de las monedas:
     - 25 centavos: `$0.25`
     - 10 centavos: `$0.10`
     - 5 centavos: `$0.05`
     - 1 centavo: `$0.01`
   - Sumar el valor de las monedas ingresadas.

   Ejemplo: una moneda de 25, dos de 10, una de 5 y dos de 1 suman `$0.52`.

6. **Comprobar el pago**
   - Si el dinero no alcanza, devolverlo e informar al cliente.
   - Si alcanza, sumar el precio de la bebida al dinero de la máquina.
   - Si sobra dinero, devolver el vuelto redondeado a dos decimales.

7. **Preparar el café**
   - Después de un pago exitoso, descontar los ingredientes de la bebida.
   - Informar al cliente cuando su café esté listo.

   Ejemplo de recursos antes y después de un latte:

   ```text
   Antes:
   Agua: 300 ml
   Leche: 200 ml
   Café: 100 g
   Dinero: $0.00

   Después:
   Agua: 100 ml
   Leche: 50 ml
   Café: 76 g
   Dinero: $2.50
   ```

## Archivos del proyecto

- [`principal.py`](proyectos/maquina_de_cafe/principal.py): inicia el programa.
- [`logica.py`](proyectos/maquina_de_cafe/logica.py): menú, pedidos, pagos y configuración.
- [`datos.py`](proyectos/maquina_de_cafe/datos.py): recetas y recursos iniciales.
- [`arte.py`](proyectos/maquina_de_cafe/arte.py): arte ASCII de la máquina.

## Ejecutar

Desde la raíz del repositorio:

```bash
python espanol/dia14/proyectos/maquina_de_cafe/principal.py
```
