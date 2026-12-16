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




# TODO-1: Create a function called 'encrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.

# TODO-2: Inside the 'encrypt()' function, shift each letter of the 'original_text' forwards in the alphabet
#  by the shift amount and print the encrypted text.

# TODO-4: What happens if you try to shift z forwards by 9? Can you fix the code?

# TODO-3: Call the 'encrypt()' function and pass in the user inputs. You should be able to test the code and encrypt a
#  message.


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

    print(f"Here is the encoded result: {word_itself}")
    return word_itself


# TODO-1: Create a function called 'decrypt()' that takes 'original_text' and 'shift_amount' as inputs.
# TODO-2: Inside the 'decrypt()' function, shift each letter of the 'original_text' *backwards* in the alphabet
#  by the shift amount and print the decrypted text.
# TODO-3: Combine the 'encrypt()' and 'decrypt()' functions into one function called 'caesar()'.
#  Use the value of the user chosen 'direction' variable to determine which functionality to use.


def decrypt(original_text: str, shift_amount: int) -> str:
    cipher_text = ""
    for letter in original_text:
        shifted_position = abs(alphabet.index(letter) - shift_amount)
        shifted_position %= len(alphabet)
        cipher_text += alphabet[shifted_position]
    print(f"Here is the dencoded result: {cipher_text}")
    return cipher_text


def ceaser(direccion_input):
    if direccion_input == "encode":
        encrypt(original_text=text, shift_amount=shift)
    elif direccion_input == "decode":
        decrypt(text, shift)
number = ""
while not number == "1":
    
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    while direction not in ["decode", "encode"]:
        direction = input("Type must be'encode' to encrypt or type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    ceaser(direccion_input = direction)
    number = input("type 1 to exit\n:")