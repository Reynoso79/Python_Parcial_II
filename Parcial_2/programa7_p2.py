from tkinter import *
from tkinter import messagebox
import random  # importar librería random

class Principal():
    def __init__(self):  
        # Crear ventana principal
        self.ven = Tk() 
        self.ven.title('Programa 10 con Ventanas')  # Título de la ventana
        self.ven.geometry('550x250')  # Tamaño de la ventana

        # Variables auxiliares y lista de datos
        self.lista = []  
        self.aux1 = 0  # Auxiliar para buscar el mayor
        self.aux2 = 0  # Auxiliar para buscar el menor
        self.con = 0   # Contador para recorrido recursivo

        # Crear interfaz
        self.inicio()

    def inicio(self):
        # Etiquetas
        Label(self.ven, text="Programa 10").place(x=220, y=20)
        Label(self.ven, text="Generar números aleatorios y buscar el mayor/menor").place(x=100, y=45)

        # Botones principales
        Button(self.ven, text="Agregar", command=self.agregar).place(x=100, y=100)
        Button(self.ven, text="Mayor", command=self.mayor).place(x=180, y=100)
        Button(self.ven, text="Menor", command=self.menor).place(x=260, y=100)
        Button(self.ven, text="Salir", command=self.salir).place(x=340, y=100, width=50)

        # Lista visual
        self.listview = Listbox(self.ven, width=15, bg="black", activestyle="dotbox", fg="white")
        self.listview.place(x=400, y=20)

        # Etiqueta que muestra la lista
        self.listaElem = Label(self.ven, text="Lista vacía")
        self.listaElem.place(x=20, y=200)

        # Inicia el ciclo de eventos de la interfaz
        self.ven.mainloop()

    def salir(self):
        self.ven.destroy()  # Destruye la ventana 💥

    def agregar(self):
        """Agrega un número aleatorio a la lista y lo muestra en pantalla"""
        try:
            num = random.randint(1, 100)
            self.lista.append(num)  # Agrega número a la lista
            self.listview.insert(END, num)  # Lo muestra en la lista visual
            self.listaElem.config(text=f"La lista: {self.lista}")  # Actualiza etiqueta
            self.aux1 = self.lista[0]  # Reinicia auxiliar para "mayor"
            self.aux2 = self.lista[0]  # Reinicia auxiliar para "menor"
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un problema: {e}")

    def mayor(self):
        """Encuentra el número mayor usando recursividad"""
        if len(self.lista) == 0:
            messagebox.showerror("Error", "Lista vacía")
            return
        
        # Comparación recursiva
        if self.aux1 < self.lista[self.con]:
            self.aux1 = self.lista[self.con]
        self.con += 1

        if self.con == len(self.lista):
            messagebox.showinfo("Resultado", f"El número mayor es: {self.aux1}")
            self.con = 0  # Reinicia contador
            self.aux1 = self.lista[0]  # Reinicia auxiliar
        else:
            return self.mayor()  # Llamada recursiva

    def menor(self):
        """Encuentra el número menor usando un método iterativo"""
        if len(self.lista) == 0:
            messagebox.showerror("Error", "Lista vacía")
            return
        
        self.aux2 = self.lista[0]
        for i in self.lista:
            if i < self.aux2:
                self.aux2 = i
        
        messagebox.showinfo("Resultado", f"El número menor es: {self.aux2}")

# --- Bloque principal ---
if __name__ == "__main__":
    app = Principal()
    app.inicio()
