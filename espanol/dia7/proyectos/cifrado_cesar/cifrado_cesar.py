alphabet = [
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
]


# TODO-1: Crea encrypt() para recibir original_text y shift_amount.

# TODO-2: Dentro de encrypt(), desplaza cada letra de original_text hacia adelante en el alfabeto
#  según shift_amount e imprime el texto cifrado.

# TODO-4: ¿Qué pasa si desplazas z nueve posiciones? ¿Puedes corregirlo?

# TODO-3: Llama a encrypt() con los datos ingresados para probar el cifrado de un mensaje.


def encrypt(original_text: str, shift_amount: int) -> list | str:
    text_separated = list(original_text)
    word_encrypt_list = []
    word_itself = ""

    for letter in text_separated:

        saving_index = alphabet.index(letter)
        saving_index += shift_amount
        calculation = len(alphabet)
        word_encrypt_list.append(alphabet[saving_index % calculation])
        word_itself = "".join(word_encrypt_list)

    print(f"Resultado cifrado: {word_itself}")
    return word_itself


# TODO-1: Crea decrypt() para recibir original_text y shift_amount.
# TODO-2: Dentro de decrypt(), desplaza cada letra de original_text hacia atrás en el alfabeto
#  según shift_amount e imprime el texto descifrado.
# TODO-3: Combina encrypt() y decrypt() en una función llamada caesar().
#  Usa direction para decidir qué operación realizar.


def decrypt(original_text: str, shift_amount: int) -> str:
    output_text = ""
    for letter in original_text:
        shifted_position = alphabet.index(letter) - shift_amount
        shifted_position %= len(alphabet)
        output_text += alphabet[shifted_position]
        print(f"Resultado descifrado: {output_text}")
    return output_text


def ceaser(encode_or_decode: str):
    if encode_or_decode == "encode":
        encrypt(original_text=text, shift_amount=shift)
    elif encode_or_decode == "decode":
        decrypt(text, shift)


def ceaser_improve(encode_or_decode, original_text: str, shift_amount: int) -> str:
    output_text = ""
    if encode_or_decode == "decode":
        shift_amount *= -1
        
    for letter in original_text:
        shifted_position = alphabet.index(letter) + shift_amount
        shifted_position %= len(alphabet)
        output_text += alphabet[shifted_position]
    print(f"Resultado de {encode_or_decode}: {output_text}")
    return output_text


number = ""
while not number == "1":

    direction = input("Escribe encode para cifrar o decode para descifrar:\n").lower()
    while direction not in ["decode", "encode"]:
        direction = input(
            "Escribe encode para cifrar o decode para descifrar:\n"
        ).lower()
    text = input("Escribe tu mensaje:\n").lower()
    shift = int(input("Escribe el número de posiciones:\n"))

    ceaser_improve(encode_or_decode=direction, original_text=text, shift_amount=shift)
    number = input("Escribe 1 para salir o cualquier otra tecla para continuar:\n")
