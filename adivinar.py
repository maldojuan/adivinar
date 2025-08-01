import random

dificultad = input("Elige la dificultad (facil, medio, dificil): ").lower()

if dificultad == "facil":
    numero_azar = random.randint(1, 10)
elif dificultad == "medio":
    numero_azar = random.randint(1, 50)
elif dificultad == "dificil":
    numero_azar = random.randint(1, 100)
else:
    print("Dificultad no válida. Se establecerá en fácil.")
    numero_azar = random.randint(1, 10)

intentos = 0
while True:
    intento_usuario = int(input("introduce un numero: "))
    intentos +=1
    if intento_usuario > numero_azar:
        print("te has pasado, el numero es mas pequeño que "+ str(intento_usuario))
    elif intento_usuario < numero_azar:
        print("te has quedado corto, el numero es mas grande que "+ str (intento_usuario))
    
    else:
       
        break
print("has hacertado! el numero era "+ str(numero_azar))
print(f"Has tardado {intentos} intentos. ")