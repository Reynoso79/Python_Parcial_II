from p2_p2Validaciones import validaciones   # Importa la clase validaciones desde otro archivo
val = validaciones()  # Crea un objeto de la clase validaciones


class principal(): 
    def __init__(self): 
        # constructor, primer código que siempre se ejecuta
        # aquí se cargan las variables necesarias
        self.lista = []   # lista vacía para guardar calificaciones
        self.num = 0      # contador de cuántas calificaciones se han ingresado
        self.a = ""       # variable para guardar la calificación temporal


    def inicio(self):
        self.a = input("Escribe una calificacion: \n")  # pide una calificación al usuario
        if val.validarNumeros(self.a):  # valida si el dato ingresado es un número
            self.num += 1  # incrementa el contador en 1
            self.lista.append(int(self.a))  # convierte la entrada a entero y la agrega a la lista

            if self.num >= 5:  # cuando ya se ingresaron 5 calificaciones
                print(self.lista)  # imprime la lista de calificaciones
                print(val.Promedio(self.lista))  # llama la función Promedio para calcular el promedio
            else:
                return self.inicio()  
                # se vuelve a llamar a sí misma hasta llegar a 5
                # ya no se necesita pasar parámetros porque las variables están en el objeto
        else:
            print('No es un numero')  # si el dato no es número
            self.inicio()  # vuelve a pedir la calificación


if __name__== "__main__":  
    app = principal()   # crea un objeto de la clase principal
    app.inicio()        # ejecuta el programa
    # no se necesita pasar parámetros porque las variables están en el objeto