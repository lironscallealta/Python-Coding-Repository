#Puedes crear una colección ordenada de elementos con una lista de Python.

frutas = ["Cereza", "Manzana", "Pera"]

#or

estados_eeuu = ["Delaware", "Pennsylvania", "New Jersey", "Georgia", "Connecticut", "Massachusetts", "Maryland", "South Carolina", "New Hampshire", "Virginia", "New York", "North Carolina", "Rhode Island", "Vermont", "Kentucky", "Tennessee", "Ohio", "Louisiana", "Indiana", "Mississippi", "Illinois", "Alabama", "Maine", "Missouri", "Arkansas", "Michigan", "Florida", "Texas", "Iowa", "Wisconsin", "California", "Minnesota", "Oregon", "Kansas", "West Virginia", "Nevada", "Nebraska", "Colorado", "North Dakota", "South Dakota", "Montana", "Washington", "Idaho", "Wyoming", "Utah", "Oklahoma", "New Mexico", "Arizona", "Alaska", "Hawaii"]

'''Acceder a elementos de una lista
#Escribe el nombre de la lista y el índice entre corchetes para acceder a un elemento.'''

estados_eeuu[0]

'''devuelve "Delaware".

Recuerda que los índices comienzan en 0: 0, 1, 2, 3, no en 1.

Índices negativos
Puedes contar desde el final de la lista usando índices negativos.'''

frutas = ["Cereza", "Manzana", "Pera"]
frutas[-1] #this will be "Pera"
'''Modificar elementos
Puedes usar la misma sintaxis para modificar un elemento de la lista.'''

frutas = ["Cereza", "Manzana", "Pera"]
frutas[0] = "Naranja"
# frutas will now become ["Naranja", "Manzana", "Pera"]
'''Agregar elementos
You can add items to the end of a List using the append() function. e.g.'''

frutas = ["Cereza", "Manzana", "Pera"]
frutas.append("Naranja")
# frutas will now become ["Cereza", "Manzana", "Pera", "Naranja"]

'''Ejemplos de extend()'''

lista = ["a"]
lista.append("hola")
print(lista)  # ['a', 'hola']

lista = ["a"]
lista.extend(["hola", "chao"])
print(lista)  # ['a', 'hola', 'chao']

lista = ["a"]
lista.extend("hola")
print(lista)  # ['a', 'h', 'o', 'l', 'a']