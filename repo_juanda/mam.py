def sumar(num1, num2):
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))
    
    # función de sumar
    resultado = num1 + num2
    
    # Mostrar el resultado
    print(f"La suma de {num1} + {num2} = {resultado}")
    
    return resultado

if __name__ == "__main__":
    print("Calculadora de suma")
    print("-" * 20)
    sumar(0, 0)  # Los parámetros no importan ya que se solicitan dentro
