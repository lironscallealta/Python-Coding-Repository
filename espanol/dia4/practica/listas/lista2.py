# Diferentes formas de combinar listas
estados_eeuu_1 = ["Delaware", "Pennsylvania", "New Jersey"]
estados_eeuu_2 = ["Alabama", "Maine", "Missouri", "Arkansas"]

states = estados_eeuu_1 + estados_eeuu_2
print(states)
print(type(states))
states = estados_eeuu_1 , estados_eeuu_2
print(states)
print(type(states))
states = [estados_eeuu_1, estados_eeuu_2]
print(states)
print(type(states))
