"""Modulo para calcular el promedio de una lista de numeros"""
def calcular_promedio(numeros):  
    if len(numeros) == 0:
        raise ValueError("La lista no puede estar vacía.")
    for valor in numeros:
        if not isinstance(valor, (int, float)):
            raise TypeError(f"El valor '{valor}' no es un numero.")
    return sum(numeros) / len(numeros)

if __name__ == "__main__":  
    notas = [8.5, 9.0, 7.5, 10.0]
    print(f"Notas: {notas}")
    print(f"Promedio: {calcular_promedio(notas)}")