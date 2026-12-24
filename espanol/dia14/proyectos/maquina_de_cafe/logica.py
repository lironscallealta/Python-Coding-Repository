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


def mostrar_reporte(dinero_maquina: float) -> None:
    "Muestra los recursos disponibles y el dinero de la máquina."

    for recurso in recursos:
        cantidad = recursos[recurso]
        unidad = "ml"
        print(f"{recurso.capitalize()}: {cantidad}", end="")
        if recurso == "café":
            unidad = "g"
            print(f"{unidad}.")
        else:
            print(f"{unidad}.")
    print(f"Dinero: ${dinero_maquina:.2f}.")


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


def actualizar_recursos(cafe_elegido: str) -> bool:
    """Descuenta los ingredientes del pedido del diccionario de recursos."""
    ingredientes_pedido = list(MENU[cafe_elegido]["ingredientes"].keys())
    # print(recursos) # para depuración
    necesita_recarga = False
    for indice in range(len(ingredientes_pedido)):

        ingrediente = ingredientes_pedido[indice]
        # print(f"{ingrediente} - {recursos[ingrediente]} - {MENU[cafe_elegido]["ingredientes"][ingrediente]} ") # para depuración
        if (
            recursos[ingrediente] - MENU[cafe_elegido]["ingredientes"][ingrediente]
        ) < 0:
            print(
                f"se agotó: {ingrediente}: {MENU[cafe_elegido]["ingredientes"][ingrediente]}"
            )
            esperar(0.5)
            print(
                f"Agrega {abs(recursos[ingrediente] - MENU[cafe_elegido]["ingredientes"][ingrediente])} de {ingrediente} para continuar"
            )
            esperar(0.5)
            necesita_recarga = True
    if not necesita_recarga:

        for indice in range(len(ingredientes_pedido)):
            ingrediente = ingredientes_pedido[indice]
            recursos[ingrediente] = (
                recursos[ingrediente]
                - MENU[cafe_elegido]["ingredientes"][ingrediente]
            )
            return False

    return True
    # print(recursos) # para depuración


def compra_exitosa(
    total_monedas_usuario: float, costo_producto: float, cafe_producto: str
) -> float:
    """Comprueba si el pago es suficiente."""

    if total_monedas_usuario >= costo_producto:
        if total_monedas_usuario > costo_producto:
            esperar(0.5)
            print(f"Tu vuelto es {abs(costo_producto - total_monedas_usuario):.2f}")
        esperar(0.2)
        print(f"Entregando {cafe_producto}")
        esperar(0.5)
        print("Espera unos segundos")
        esperar(0.5)
        print(".", end="")
        esperar(1.0)
        print("  .", end="")
        esperar(1.0)
        print("   .")
        esperar(0.8)
        print(f"¡Aquí tienes tu {cafe_producto}! Disfrútalo")
        esperar(0.8)
        return costo_producto
    else:
        return 0


def procesar_monedas(cafe: str) -> None:
    """Cuenta las monedas y devuelve el dinero si no alcanza."""
    global dinero_maquina
    total = 0.0
    valores_monedas = {"monedas de 25 centavos": 0.25, "monedas de 10 centavos": 0.10, "monedas de 5 centavos": 0.05, "monedas de 1 centavo": 0.01}
    costo = MENU[cafe]["costo"]
    indice = 0
    print(f"Inserta monedas")
    try:
        for elemento in valores_monedas:

            print(f"\n{cafe.capitalize()} = ${costo}")
            print(f"(${costo - total:.2f}) dinero que necesitas para comprar\n")
            cantidad_monedas = int(input(f"¿Cuántas {elemento}? ({valores_monedas[elemento]}): "))
            total += valores_monedas[elemento] * cantidad_monedas
            print(
                f"Insertaste ${cantidad_monedas * valores_monedas[elemento]:.2f}\nTotal: ${total:.2f}\n"
            )
            pago_exitoso = compra_exitosa(
                total_monedas_usuario=total, costo_producto=costo, cafe_producto=cafe
            )
            if pago_exitoso:
                dinero_maquina += pago_exitoso
                break

            indice += 1
            if total < costo and len(valores_monedas) == indice:
                print(f"Lo siento, no hay suficiente dinero. Se devolvieron {total:.2f}.")

    except ValueError:
        print("Ingresa un número entero para cada tipo de moneda.")
        return procesar_monedas(cafe)


def recargar():
    cantidad_recarga = 500
    for elemento in recursos:
        unidad = "ml"        
        recursos[elemento] += cantidad_recarga       
        if elemento == "café":
            unidad = "g"
        print(f"Se recargó la máquina con {cantidad_recarga} {unidad} de {elemento}")
        esperar(1.3)
        print(f"{elemento}: {recursos[elemento]} {unidad}.")
        esperar(0.7)

# print(f"{unidad}.")            


def preparar_cafe() -> None:
    cafes_disponibles = list(MENU.keys())

    mostrar_menu_cafes()
    cafe = input(f":\n").lower().strip()
    cafe_elegido = obtener_cafe_valido(cafe, cafes_disponibles)
    necesita_recarga = actualizar_recursos(cafe_elegido)
    if necesita_recarga:
        print(f"La máquina necesita una recarga")
    else:
        procesar_monedas(cafe_elegido)


def menu_configuracion() -> None:
    global maquina_apagada
    print(f"\n1- Receta personalizada")
    print(f"2- Salir")
    print(f"3- Reiniciar máquina")
    print(f"4- Configuración de desarrollador: recursos y recarga\n")
    print(f"Presiona cualquier tecla para volver")
    opcion = input("")
    match opcion:
        case "0":
            mostrar_reporte(dinero_maquina=dinero_maquina)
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
            recargar()
        case _:
            print("Volviendo")

def iniciar_maquina() -> None:

    print(arte.arte_cafeteria)
    while not maquina_apagada:

        print(f"\n1- Menú")
        print(f"2- Configuración")
        print("Elige una opción escribiendo el número:")
        opcion = input()
        match opcion:
            case "0":
                mostrar_reporte(dinero_maquina=dinero_maquina)
            case "1":
                preparar_cafe()
            case "2":
                menu_configuracion()
            case "41":
                recargar()
            case _:
                print("Debes escribir 1 o 2")

    print("Finalizando")
