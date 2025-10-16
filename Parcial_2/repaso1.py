from tkinter import *                 # Importa todos los elementos del módulo tkinter (interfaz gráfica)
from tkinter import messagebox         # Importa el módulo para mostrar cuadros de mensaje (alertas)
from validarrepaso import Validar      # Importa la clase Validar desde el archivo validarrepaso.py


class Principal():                     # Define una clase llamada Principal que contiene la interfaz y la lógica del programa
    def __init__(self):                 # Método constructor: se ejecuta al crear un objeto de la clase
        self.ventana = Tk()             # Crea la ventana principal de la aplicación
        self.ventana.geometry("400x200")# Define el tamaño de la ventana (ancho x alto)
        self.lista = []                 # Crea una lista vacía para almacenar los datos ingresados
        self.valid = Validar()          # Crea un objeto de la clase Validar para usar sus métodos

    def inicio(self):                   # Método que configura los elementos gráficos (widgets)
        Label(self.ventana, text="Programa de python con TKInter").place(x=100, y=20)  
        # Crea una etiqueta con el texto indicado y la coloca en la posición (x=100, y=20)

        Label(self.ventana, text="Escribe un dato").place(x=50, y=50)
        # Crea otra etiqueta para indicar al usuario que debe escribir un dato

        self.dato = Entry(self.ventana) # Crea un campo de texto (entrada) para que el usuario escriba un dato
        self.dato.place(x=150, y=50, width=150)  # Coloca la caja de texto en la ventana en la posición y tamaño indicados

        Button(self.ventana, text="Validar", command=self.ValidarDatos).place(x=150, y=90, width=150)
        # Crea un botón con el texto “Validar”; al hacer clic ejecuta el método ValidarDatos

        self.mostrar = Label(self.ventana, text="ejemplo")  # Crea una etiqueta para mostrar resultados
        self.mostrar.place(x=20, y=150)  # Coloca la etiqueta en la ventana

        self.ventana.mainloop()          # Inicia el bucle principal de la ventana (mantiene la app abierta)

    def ValidarDatos(self):              # Método que se ejecuta al presionar el botón “Validar”
        val = self.dato.get()            # Obtiene el texto escrito por el usuario en la caja de entrada
        if val != "":                    # Verifica que la caja no esté vacía
            self.Revisar(val)            # Llama al método Revisar y le pasa el valor escrito
            self.lista.append(val)       # Agrega el dato ingresado a la lista
            self.dato.delete(0,END)      # Limpia el contenido de la caja de texto
            self.mostrar.config(text=f'{self.lista}')  # Muestra la lista actualizada en la etiqueta

            respuesta = self.valid.ValidarAscii(val)     # Ejemplo: llamaría a un método para validar caracteres ASCII
            # respuesta = self.valid.ValidarConError(val)  # Ejemplo: validación con manejo de errores
            # respuesta = self.valid.ValidarConString(val)   # Llama al método ValidarConString del objeto valid

            messagebox.showinfo("Validar Datos", f'El dato es {respuesta}')
            # Muestra un cuadro de diálogo informativo con el resultado de la validación
        else:
            messagebox.showerror("Error","Caja de texto esta vacia")
            # Si la caja está vacía, muestra un mensaje de error

    def Revisar(self, v):                # Método auxiliar que recibe un valor y lo imprime
        print(v)                         # Imprime el valor recibido (solo para depuración)


if __name__=='__main__':                # Verifica si el archivo se está ejecutando directamente
    app = Principal()                   # Crea un objeto de la clase Principal
    app.inicio()                        # Llama al método inicio para mostrar la interfaz
