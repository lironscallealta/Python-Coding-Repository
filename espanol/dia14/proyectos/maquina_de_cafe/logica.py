from datos import recursos, MENU
from time import sleep as esperar
import arte

maquina_apagada = False
dinero_maquina = 0
# NOTA: para escribir emojis en Windows, usa Windows + punto.


def mostrar_menu_cafes() -> None:
    """Muestra los cafés disponibles y sus precios."""
    contador = 0
    print("¿Qué te gustaría pedir?: ", end="")
    for nombre in MENU:
        print(end=f"{nombre.capitalize()} ${MENU[nombre]["costo"]}")
        contador += 1

        if len(MENU) == contador:
            print(end="")
        else:
            print(end=", ")


def obtener_cafe_valido(eleccion: str, opciones: list) -> str:
    """Solicita una opción hasta que sea válida."""
    while eleccion not in opciones:
        mostrar_menu_cafes()
        eleccion = input(": ").lower().strip()
    return eleccion


def mostrar_reporte(dinero_actual: float) -> None:
    """Muestra los recursos disponibles y el dinero de la máquina."""

    for recurso in recursos:
        cantidad = recursos[recurso]
        unidad = "ml"
        print(f"{recurso.capitalize()}: {cantidad}", end="")
        if recurso == "café":
            unidad = "g"
            print(f"{unidad}.")
        else:
            print(f"{unidad}.")
    print(f"Dinero: ${dinero_actual:.2f}.")


def salir_programa() -> bool:
    """Pregunta si se debe apagar la máquina y devuelve la respuesta."""
    debe_salir = False
    respuesta = ""
    while not respuesta in ["s", "n"]:
        respuesta = input("¿Quieres cerrar el programa? (s/n): ").lower().strip()
        if respuesta == "s":
            debe_salir = True
            esperar(0.2)
            print("Apagando")
            esperar(0.5)
            print(".", end="")
            esperar(0.5)
            print(" .", end="")
            esperar(1.0)
            print("  .", end="")
            esperar(0.8)
            print("Espero verte pronto por aquí...")
            return debe_salir

    return debe_salir


def reiniciar_maquina() -> None:
    """Muestra el mensaje de reinicio y vuelve al menú principal."""
    esperar(0.2)
    print("Reiniciar")
    esperar(0.5)
    print(".", end="")
    esperar(0.5)
    print(" .", end="")
    esperar(1.0)
    print("  .", end="")
    esperar(0.8)
    print("Reiniciando la máquina")
    return iniciar_maquina()


def hay_recursos_suficientes(cafe_elegido: str) -> bool:
    """Comprueba los ingredientes sin modificar los recursos de la máquina."""
    ingredientes_pedido = list(MENU[cafe_elegido]["ingredientes"].keys())
    necesita_recarga = False

    for indice in range(len(ingredientes_pedido)):
        ingrediente = ingredientes_pedido[indice]
        cantidad_necesaria = MENU[cafe_elegido]["ingredientes"][ingrediente]

        if recursos[ingrediente] < cantidad_necesaria:
            print(f"No hay suficiente {ingrediente}.")
            esperar(0.5)
            print(f"Agrega {cantidad_necesaria - recursos[ingrediente]} de {ingrediente} para continuar.")
            esperar(0.5)
            necesita_recarga = True

    return not necesita_recarga


def actualizar_recursos(cafe_elegido: str) -> None:
    """Descuenta todos los ingredientes después de un pago exitoso."""
    ingredientes_pedido = list(MENU[cafe_elegido]["ingredientes"].keys())

    for indice in range(len(ingredientes_pedido)):
        ingrediente = ingredientes_pedido[indice]
        recursos[ingrediente] -= MENU[cafe_elegido]["ingredientes"][ingrediente]


def completar_compra(
    total_pagado: float, costo_cafe: float, nombre_cafe: str
) -> float:
    """Entrega el café si el pago cubre su precio y devuelve ese precio."""

    if total_pagado >= costo_cafe:
        if total_pagado > costo_cafe:
            esperar(0.5)
            print(f"Tu vuelto es {abs(costo_cafe - total_pagado):.2f}")
        esperar(0.2)
        print(f"Entregando {nombre_cafe}")
        esperar(0.5)
        print("Espera unos segundos")
        esperar(0.5)
        print(".", end="")
        esperar(1.0)
        print("  .", end="")
        esperar(1.0)
        print("   .")
        esperar(0.8)
        print(f"¡Aquí tienes tu {nombre_cafe}! Disfrútalo")
        esperar(0.8)
        return costo_cafe
    else:
        return 0


def procesar_monedas(cafe: str) -> bool:
    """Recibe las monedas y registra la venta si el pago es suficiente."""
    global dinero_maquina
    total = 0.0
    valores_monedas = {"monedas de 25 centavos": 0.25, "monedas de 10 centavos": 0.10, "monedas de 5 centavos": 0.05, "monedas de 1 centavo": 0.01}
    costo = MENU[cafe]["costo"]
    tipos_procesados = 0
    print(f"Inserta monedas")
    try:
        for tipo_moneda in valores_monedas:

            print(f"\n{cafe.capitalize()} = ${costo}")
            print(f"(${costo - total:.2f}) dinero que necesitas para comprar\n")
            cantidad_monedas = int(input(f"¿Cuántas {tipo_moneda}? ({valores_monedas[tipo_moneda]}): "))
            total += valores_monedas[tipo_moneda] * cantidad_monedas
            print(
                f"Insertaste ${cantidad_monedas * valores_monedas[tipo_moneda]:.2f}\nTotal: ${total:.2f}\n"
            )
            monto_compra = completar_compra(
                total_pagado=total, costo_cafe=costo, nombre_cafe=cafe
            )
            if monto_compra:
                dinero_maquina += monto_compra
                return True

            tipos_procesados += 1
            if total < costo and len(valores_monedas) == tipos_procesados:
                print(f"Lo siento, no hay suficiente dinero. Se devolvieron {total:.2f}.")

    except ValueError:
        print("Ingresa un número entero para cada tipo de moneda.")
        return procesar_monedas(cafe)

    return False


def recargar_recursos() -> None:
    """Agrega 500 unidades a cada recurso."""
    cantidad_recarga = 500
    for recurso in recursos:
        unidad = "ml"        
        recursos[recurso] += cantidad_recarga       
        if recurso == "café":
            unidad = "g"
        print(f"Se recargó la máquina con {cantidad_recarga} {unidad} de {recurso}")
        esperar(1.3)
        print(f"{recurso}: {recursos[recurso]} {unidad}.")
        esperar(0.7)

# print(f"{unidad}.")            


def preparar_cafe() -> None:
    """Gestiona la elección del café, el pago y el descuento de recursos."""
    cafes_disponibles = list(MENU.keys())

    mostrar_menu_cafes()
    cafe = input(":\n").lower().strip()
    cafe_elegido = obtener_cafe_valido(cafe, cafes_disponibles)

    if not hay_recursos_suficientes(cafe_elegido):
        print("La máquina necesita una recarga.")
        return

    pago_exitoso = procesar_monedas(cafe_elegido)

    if pago_exitoso:
        actualizar_recursos(cafe_elegido)


def menu_configuracion() -> None:
    """Muestra y gestiona la configuración de la máquina."""
    global maquina_apagada
    print(f"\n1- Receta personalizada")
    print(f"2- Salir")
    print(f"3- Reiniciar máquina")
    print(f"4- Configuración de desarrollador: recursos y recarga\n")
    print(f"Presiona cualquier tecla para volver")
    opcion = input("")
    match opcion:
        case "0":
            mostrar_reporte(dinero_actual=dinero_maquina)
        case "1":
            print("Cambiando ingredientes")
        case "2":
            maquina_apagada = salir_programa()
            print(f"\napagando: {maquina_apagada}\n")
        case "3":
            reiniciar_maquina()
        case "4":
            print(f"Para ver los recursos, presiona 0:")
            print(f"Para recargar la máquina, presiona 41:")
        case "41":
            recargar_recursos()
        case _:
            print("Volviendo")

def iniciar_maquina() -> None:
    """Ejecuta el menú de la máquina hasta que se apaga."""

    print(arte.arte_cafeteria)
    while not maquina_apagada:

        print(f"\n1- Menú")
        print(f"2- Configuración")
        print("Elige una opción escribiendo el número:")
        opcion = input()
        match opcion:
            case "0":
                mostrar_reporte(dinero_actual=dinero_maquina)
            case "1":
                preparar_cafe()
            case "2":
                menu_configuracion()
            case "41":
                recargar_recursos()
            case _:
                print("Debes escribir 1 o 2")

    print("Finalizando")
