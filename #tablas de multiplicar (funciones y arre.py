#tablas de multiplicar (funciones y arreglos)
# Autores del trabajo
autores = ["Oscar Ávila"]

# Función para generar la tabla de multiplicar
def tabla_multiplicar(numero):
    resultados = []  # Arreglo para guardar los resultados
    for i in range(1, 11):
        resultado = numero * i
        resultados.append(resultado)
        print(f"{numero} x {i} = {resultado}")
    return resultados

# Ejemplo: mostrar tabla del 2
print(f"Autores del código: {autores}")
print("\nTabla de multiplicar del 3:\n")
tabla_multiplicar(3)
