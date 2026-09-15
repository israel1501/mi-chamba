# in a utils module:
from typing import Type, TypeVar, Any

T = TypeVar('T')
def secure_input(prompt: str, expected_type: Type[T], retry_message: str) -> T:
    """
    Prompts the user for input and converts it to the expected type.
    Repeats the prompt if the conversion fails.
    """
    while True:
        user_data = input(prompt)
        try:
            return expected_type(user_data)
        except (ValueError, TypeError):
            print(retry_message)

# from michamba.utils import secure_input
print('Welcome to "Mi Chamba"')

# Registration form
nuName = secure_input("Write your name: ", str, "Error: Your name need to be text.")
nuAge = secure_input("How old are you?: ", int, "Error: Your age need to be a number.")

# Logic needs to be added on a different file.

# if edad < 18:
#     print("I am sorry ")
#     exit()
# elif edad > 18:
#     print("Now you will have an opportunity to grow ")
# #login
# usurio = input("ingrese su usuario: ")
# password = input("contraseña: ")
# print("perfectooo " + usurio  )
# print("presiona 1. businessman o 2. postulant")
# opcion = input("elija la alternativa ")
# if opcion == "1":
#     print(" cual son los requisitos ")
# elif opcion   == "2":
#     print("good, comentamnos de q quieres trabajar")

# else:
#     print("opcion invalida ")
