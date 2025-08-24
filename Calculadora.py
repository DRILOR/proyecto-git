def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    return a / b if b != 0 else "Error: división por cero"

print("Suma:", suma(5, 3))
print("Resta:", resta(5, 3))
print("Multiplicación:", multiplicacion(5, 3))
print("División:", division(5, 3))
def potencia(a, b):
    return a ** b

print("Potencia:", potencia(2, 3))
