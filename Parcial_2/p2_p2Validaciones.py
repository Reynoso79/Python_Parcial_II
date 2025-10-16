
# Español: Clase para validaciones y cálculos
class validaciones():
    # Español: Método constructor para inicializar variables de instancia
    def __init__(self):
        # Español: Variable para almacenar la suma de números
        self.suma = 0
        # Español: Variable para almacenar el promedio
        self.prom = 0.0

    # Español: Método para validar si una cadena contiene solo dígitos
    def validarNumeros(self,valor):
        # Español: Verifica si la cadena consiste solo de dígitos
        if valor.isdigit():
            # Español: Retorna True si es un número válido
            return True
        # Español: Retorna False si no es un número válido
        return False
    
    # Español: Método para calcular el promedio de una lista de números
    def Promedio(self, lista):
        # Español: Itera a través de cada elemento en la lista
        for i in lista:
            # Español: Acumula la suma de todos los elementos
            self.suma += i
        
        # Español: Calcula el promedio (suma dividida por el número de elementos)
        self.prom = self.suma / len(lista)
        # Español: Retorna el promedio calculado
        return self.prom