from tkinter import *
from tkinter import messagebox


class Principal():
    def __init__(self):  #📒
        # Crear ventana principal
        self.ven = Tk() 
        self.ven.title('Programa 5 con Ventanas')  # Título de la ventana
        self.ven.geometry('450x250')  # Tamaño de la ventana
        # todo debe ir dentro de aquí
        # pack solo permite un elemento por renglón
        # Label(ven, text = "Hola mundo").pack()
        self.lista = []  # Lista donde se guardarán los promedios
        self.inicio()  # Llama al método que crea los widgets
    
    def inicio(self):
        # Creación de etiquetas y campos de texto
        l1 = Label(self.ven, text="Escribe un numero: ")
        l1.place(y=10, x=20)  # y = filas, x= columnas
        l2 = Label(self.ven, text="Escribe un numero")
        l2.place(y=50, x=20)
        self.n1 = Entry(self.ven)
        self.n1.place(y=10, x=130)  # y = ↕️ x = ↔️
        self.n2 = Entry(self.ven)
        self.n2.place(y=50, x=130)
        l3 = Label(self.ven, text="Escribe un numero: ")
        l3.place(y=90, x=20)
        l4 = Label(self.ven, text="Escribe un numero")
        l4.place(y=130, x=20)
        self.n3 = Entry(self.ven)
        self.n3.place(y=90, x=130)
        self.n4 = Entry(self.ven)
        self.n4.place(y=130, x=130)
        l5 = Label(self.ven, text="Promedio")
        l5.place(y=170, x=20)
        self.l6 = Label(self.ven, text="xx")  # Muestra el promedio actual
        self.l6.place(y=170, x=130)
        b1 = Button(self.ven, text="Promedio", command=self.promediar)  # Botón para calcular promedio
        b1.place(y=50, x=300)
        b2 = Button(self.ven, text="Salir", command=self.salir)  # Botón para cerrar programa
        b2.place(y=90, x=300)
        self.l7 = Label(self.ven, text="[]")  # Muestra la lista de promedios
        self.l7.place(y=200, x=200)
        self.l8 = Label(self.ven, text="Promedio general 0.0")  # Promedio acumulado
        self.l8.place(y=180, x=150)
        self.ven.mainloop()  # manda llamar ventana visual 👀

    def promediar(self):
        try:
            # Obtener los valores de las cajas de texto
            a = float(self.n1.get())
            b = float(self.n2.get())
            c = float(self.n3.get())
            d = float(self.n4.get())
            # Calcular promedio de los 4 números
            pro = (a + b + c + d) / 4
            self.l6.config(text=str(pro))  # Mostrar promedio
            self.lista.append(pro)  # Guardar promedio en la lista
            self.l7.config(text=str(self.lista))  # Mostrar lista actualizada
            # Limpiar cajas de texto
            self.n1.delete(0, END)  # 🌪️ borra caja de texto
            self.n2.delete(0, END)
            self.n3.delete(0, END)
            self.n4.delete(0, END)
            # Calcular promedio general
            suma = self.sumar()
            p = suma / (len(self.lista))
            self.l8.config(text=f"Promedio: {str(p)}")  # Mostrar promedio general

        except ValueError:
            # Si hay un error (por ejemplo texto no numérico)
            messagebox.showerror("Error", "Algun dato no es numero")  # Mensaje de error
            # Limpiar cajas de texto
            self.n1.delete(0, END)
            self.n2.delete(0, END)
            self.n3.delete(0, END)
            self.n4.delete(0, END)
           
    def salir(self):
        self.ven.destroy()  # Cierra la ventana
    
    def sumar(self):
        # Suma todos los promedios guardados en la lista
        s = 0.0
        for i in self.lista:
            s += i
        return s  # Devuelve la suma total


if __name__ == "__main__":
    app = Principal()  # Crea y ejecuta la aplicación
    ("Error", "Ocurrió un error inesperado")
