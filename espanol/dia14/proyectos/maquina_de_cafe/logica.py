from datos import recursos, MENU
from time import sleep as esperar
import arte

maquina_apagada = False
dinero_maquina = 0
# NOTA: para escribir emojis en Windows, usa Windows + punto.


def formatear_pesos(cantidad: int) -> str:
    """Muestra un monto en pesos chilenos con separadores de miles."""
    return f"${cantidad:,}".replace(",", ".")


def mostrar_menu_cafes() -> None:
    """Muestra los cafés disponibles y sus precios."""
    contador = 0
    print("¿Qué te gustaría pedir?: ", end="")
    for nombre in MENU:
        print(end=f"{nombre.capitalize()} {formatear_pesos(MENU[nombre]['costo'])}")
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


def mostrar_reporte(dinero_actual: int) -> None:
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
    print(f"Dinero: {formatear_pesos(dinero_actual)}.")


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
    total_pagado: int, costo_cafe: int, nombre_cafe: str
) -> int:
    """Entrega el café si el pago cubre su precio y devuelve ese precio."""

    if total_pagado >= costo_cafe:
        if total_pagado > costo_cafe:
            esperar(0.5)
            print(f"Tu vuelto es {formatear_pesos(total_pagado - costo_cafe)}")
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


def procesar_pago(cafe: str) -> bool:
    """Recibe billetes y monedas en pesos chilenos y registra la venta."""
    global dinero_maquina
    denominaciones = {
        10000: "billetes de $10.000",
        5000: "billetes de $5.000",
        2000: "billetes de $2.000",
        1000: "billetes de $1.000",
        500: "monedas de $500",
        100: "monedas de $100",
        10: "monedas de $10",
    }
    costo = MENU[cafe]["costo"]
    total = 0
    print(f"\n{cafe.capitalize()} cuesta {formatear_pesos(costo)}.")
    print("Ingresa la cantidad de billetes o monedas de cada valor.")

    for valor, nombre in denominaciones.items():
        while True:
            try:
                cantidad = int(input(f"¿Cuántos {nombre}? ").strip())
                if cantidad >= 0:
                    break
            except ValueError:
                pass
            print("Ingresa un número entero igual o mayor que cero.")

        total += valor * cantidad
        print(f"Total ingresado: {formatear_pesos(total)}")

        if total >= costo:
            monto_compra = completar_compra(total, costo, cafe)
            dinero_maquina += monto_compra
            return True

    print(f"Pago insuficiente. Se devolvieron {formatear_pesos(total)}.")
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

    pago_exitoso = procesar_pago(cafe_elegido)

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
