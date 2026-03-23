#LOGIN
print("welconme a tu CHAMBA")
#registro
register = input ("whats is you name ")
edad = int(input("cuantos años tines " ))

if edad < 18:
    print("I am sorry ")
    exit()
elif edad > 18:
    print("Now you will have an opportunity to grow ")
#login
usurio = input("ingrese su usuario: ")
password = input("contraseña: ")
print("perfectooo " + usurio  )
print("presiona 1. businessman o 2. postulant")
opcion = input("elija la alternativa ")
if opcion == "1":
    print(" cual son los requisitos ")
elif opcion   == "2":
    print("good, comentamnos de q quieres trabajar")

else:
    print("opcion invalida ")