# Autores del trabajo
autores = ["Oscar Ávila"]

print(f"Autores del código: {autores}")
print("\n🤖 Bienvenido al juego de adivinanza con IA 🤖")
print("Piensa en un número entre 1 y 100, y la IA intentará adivinarlo.\n")

# Rango inicial
minimo = 1
maximo = 100
intentos = 0

while True:
    # La IA "piensa" en un número calculando el punto medio del rango
    prediccion = (minimo + maximo) // 2
    intentos += 1
    print(f"La IA cree que tu número es: {prediccion}")
    
    # El jugador responde
    respuesta = input("¿Es mayor (+), menor (-) o igual (=)? ").strip()

    if respuesta == "=":
        print(f"\n✅ ¡La IA adivinó tu número en {intentos} intentos!")
        break
    elif respuesta == "+":
        minimo = prediccion + 1
    elif respuesta == "-":
        maximo = prediccion - 1
    else:
        print("Respuesta no válida. Usa solo +, - o =.")
