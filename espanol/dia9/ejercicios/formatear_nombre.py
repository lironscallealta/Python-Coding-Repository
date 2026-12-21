"""
Funciones con retorno

Las funciones pueden tener:
- Un cuerpo que realiza una acción.
- Parámetros que permiten usar distintos valores.
- Un valor devuelto con return.

PAUSA 1:
Crea una función llamada format_name() que reciba dos parámetros:
f_name and l_name.

"""
def format_name(f_name: str, l_name: str) -> str:
    name = [f_name, l_name]
    format = []

    for i in name:          
        formatting = i.title()       
        format.append(formatting)     
        
    format_name = format[0]
    format_surname = format[1]

    return format_name + " " + format_surname

print(format_name(f_name="jola", l_name= "buenas"))





"""
PAUSE 2:
Usa title() para convertir f_name y l_name a formato de título.

Sintaxis de una función:

def function_name(input_parameter):
    # Cuerpo que usa el parámetro
    return output

Print frente a return:
return devuelve un valor desde una función para que pueda
usarse después. print() muestra un valor
en la consola, pero no lo devuelve a quien llamó la función.
"""