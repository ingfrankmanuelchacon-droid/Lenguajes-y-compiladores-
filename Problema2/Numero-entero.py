import time


# Función para generar coeficientes del triángulo de Pascal
def generar_coeficientes(n):
    # Empezamos con la primera fila [1] que es (x+1)^0
    coeficientes = [1]
    
    # Construimos fila por fila
    for i in range(1, n + 1):
        nueva_fila = [1]  # Cada fila empieza con 1
        
        # Los números del medio son la suma de los dos de arriba
        for j in range(1, i):
            nuevo_numero = coeficientes[j - 1] + coeficientes[j]
            nueva_fila.append(nuevo_numero)
            
        nueva_fila.append(1)  # Cada fila termina con 1
        coeficientes = nueva_fila
    
    return coeficientes


# Función para evaluar el polinomio paso a paso
def evaluar_polinomio(coeficientes, x):
    total = 0
    n = len(coeficientes) - 1
    
    print(f"\n Calculando (x+1)^{n} para x = {x}:")
    print("=" * 40)
    
    for i, coef in enumerate(coeficientes):
        # Calcular término: coeficiente * x^i
        termino = coef * (x ** i)
        print(f"Término {i}: {coef} × {x}^{i} = {coef} × {x**i} = {termino}")
        total += termino
    
    print("=" * 40)
    print(f" Resultado final: {total}")
    return total


# Programa principal
def main():
# Pedir el valor de n al usuario
    n = int(input("Ingresa el valor de n: "))
    x = float(input("Ingresa el valor de x: "))
    # n = 3
    # x = 5
    
    inicio = time.time()
    coeficientes = generar_coeficientes(n)
    tiempo = time.time() - inicio
    
    # Mostrar resultados
    print(f"\n Coeficientes para (x+1)^{n}:")
    print(coeficientes)
    
    print(f"\n Tiempo de generación: {tiempo:.6f} segundos")
    
    # Evaluar el polinomio
    evaluar_polinomio(coeficientes, x)
    
    # Guardar en archivo
    with open("coeficientes_python.txt", "w") as archivo:
        for coef in coeficientes:
            archivo.write(f"{coef}\n")
    print(f"\n Coeficientes guardados en 'coeficientes_python.txt'")


# Ejecutar el programa
if __name__ == "__main__":
    main()
