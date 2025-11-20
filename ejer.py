def contar_formas_escalera(n):

    if n == 0:
        return 1 
    if n == 1:
        return 1  
    if n == 2:
        return 2 
    
    escalon = [0] * (n + 1)
    

    escalon[0] = 1  
    escalon[1] = 1  
    escalon[2] = 2  
    

    
    for i in range(3, n + 1):
        escalon[i] = escalon[i - 1] + escalon[i - 2] + escalon[i - 3]
    
    
    return escalon[n]



print(" EJERCICIO: CAMINANDO EN ESCALERA - PROGRAMACIÓN DINÁMICA")

print("Descripción del problema:")
print("Tienes una escalera con N escalones.")
print("Puedes subir 1, 2 o 3 escalones a la vez.")
print("¿De cuántas formas distintas puedes llegar al escalón final?")

n = -1
while n < 0:
    n = int(input("Ingresa el número de escalones (N): "))
    if n < 0:
        print("Por favor, ingresa un número no negativo")


print(f"Calculando para N = {n} escalones")



resultado = contar_formas_escalera(n)


print(f" RESULTADO: Hay {resultado} formas distintas de subir la escalera")
print()



print("EJEMPLOS DE REFERENCIA:")

ejemplos = [
    (1, "(1)", 1),
    (2, "(1, 1), (2)", 2),
    (3, "(1, 1, 1), (1, 2), (2, 1), (3)", 4),
    (4, "(1, 1, 1, 1), (1, 1, 2), (1, 2, 1), (2, 1, 1), (2, 2), (1, 3), (3, 1)", 7)
]

for ej_n, formas, total in ejemplos:
    print(f"\nN = {ej_n}:")
    print(f"  Formas: {formas}")
    print(f"  Total: {total}")




