

#En este úlitmo inciso interpreté que al decir "al jugar varias rondas seguidas", el juego
#quedaría en un loop constante en el cuál se termina cuando se jugaron todas las palabras
#de una categoría. 



import random

categorias = {
   
    "lenguajes" : ["python", "javascript"], 
    "programacion" : ["programa", "variable", "funcion", "bucle"],
    "tipos de datos" : ["entero", "lista", "cadena"]

}

words_played = {
   
    "lenguajes" : ["python", "javascript"], 
    "programacion" : ["programa", "variable", "funcion", "bucle"],
    "tipos de datos" : ["entero", "lista", "cadena"]

}

while True:
    guessed = []
    attempts = 6
    score = 0
    print("¡Bienvenido al Ahorcado!")
    print()
    for clave in categorias:
        print(f"{clave}")
    print()
    opcion = input("Ingrese una categoria: ")
    while opcion not in categorias: 
        opcion = input("Esa opcion no es valida. Por favor ingresar otra: ")

    if not words_played[opcion]:
        print("Esta categoría se quedó sin palabras")
        break
    else:
        word = random.sample(words_played[opcion],1)
        words_played[opcion].remove(word[0])
        print(words_played[opcion])

    while attempts > 0:
        # Mostrar progreso: letras adivinadas y guiones para las que faltan
        progress = ""
        for letter in word[0]:
            if letter in guessed:
                progress += letter + " "
            else:
                progress += "_ "
        print(progress)
        # Verificar si el jugador ya adivinó la palabra completa
        if "_" not in progress:
            score+= 6
            print("¡Ganaste!")
            print(f"Puntuación: {score}")
            break
        print(f"Intentos restantes: {attempts}")
        print(f"Letras usadas: {', '.join(guessed)}")
        letter = input("Ingresá una letra: ")
        while not letter.isalpha():
            letter = input("Entrada no válida. Vuelve a ingresar: ")
        if letter in guessed:
            print("Ya usaste esa letra.")
        elif letter in word[0]:
            guessed.append(letter)
            print("¡Bien! Esa letra está en la palabra.")
        else:
            guessed.append(letter)
            attempts -= 1
            print("Esa letra no está en la palabra.")
            score-=1
        print()
    else:
        print(f"¡Perdiste! La palabra era: {word[0]}")
        score = 0
        print(f"Puntuación: {score}")
