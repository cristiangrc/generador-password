import random
import string


caracteres = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation


longitud = int(input(" ¿Cuántos caracteres quieres que tenga?: "))


contrasena = ""
for i in range(longitud):
    contrasena += random.choice(caracteres)


print(f"Tu contraseña es: {contrasena}")