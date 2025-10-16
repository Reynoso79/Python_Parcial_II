from tkinter import *
from tkinter import messagebox

class Principal():
    def __init__(self):  # 📒
        # Crear ventana principal
        self.ven = Tk() 
        self.ven.title('Programa 6 con Ventanas')  
        self.ven.geometry('450x350')  
        
        # Todo debe ir dentro de aquí
        self.lista = []  # Lista para almacenar los números ingresados
        self.a = 0  # Variable auxiliar para primer número
        self.b = 0  # Variable auxiliar para segundo número
        self.lista = []  # Lista principal donde se guardan los valores
        self.aux1 = 0  # Auxiliar para buscar el mayor
        self.aux2 = 0  # Auxiliar para buscar el menor
        self.con = 0   # Contador para el recorrido recursivo

    def inicio(self):
        # Etiquetas y cajas de texto usando grid
        l1 = Label(self.ven, text="Programa 9")
        l1.grid(row=1, column=2)
        Label(self.ven, text=" ").grid(row=2, column=2)  # Espaciador visual
        l2 = Label(self.ven, text="Escribe un número")
        l2.grid(row=3, column=1, padx=15, pady=10)
        self.n1 = Entry(self.ven)
        self.n1.grid(row=3, column=2)
        Label(self.ven, text=" ").grid(row=4, column=2)
        l3 = Label(self.ven, text="Escribe otro número")
        l3.grid(row=5, column=1, padx=5, pady=5)
        self.n2 = Entry(self.ven)
        self.n2.grid(row=5, column=2)

        # Botones con sus comandos
        b1 = Button(self.ven, text="Agregar", command=self.agregar)
        b1.grid(row=6, column=1, pady=10)
        b2 = Button(self.ven, text="Mayor", command=self.mayor)
        b2.grid(row=6, column=2)
        b3 = Button(self.ven, text="Menor", command=self.menor)
        b3.grid(row=6, column=3)
        b4 = Button(self.ven, text="Salir", command=self.salir)
        b4.grid(row=6, column=4, padx=25)

        # Etiquetas y lista visual
        self.listaElem = Label(self.ven, text=" ")  # Muestra lista completa
        self.listaElem.grid(row=8, column=2, pady=15)
        self.listview = Listbox(self.ven, width=15, bg="black", activestyle="dotbox", fg="white")  
        self.listview.grid(row=2, column=4)

        self.ven.mainloop()  # Inicia el ciclo principal de la interfaz
    
    def salir(self):
        self.ven.destroy()  # Destruye la ventana 💥💣

    def mayor(self):
        # Determina el número mayor de forma recursiva
        if len(self.lista) > 0:
            if self.aux1 < self.lista[self.con]:
                self.aux1 = self.lista[self.con]
            self.con += 1
            if len(self.lista) - 1 == self.con:
                messagebox.showinfo("El Mayor", f"El mayor es: {self.aux1}")  
                self.con = 0  # Reinicia el contador
            else:
                return self.mayor()  # Llamada recursiva
        else:
            messagebox.showerror("Error", "Lista vacía")  

    def menor(self):
        # Determina el número menor de forma iterativa
        if len(self.lista) > 0:
            self.aux2 = self.lista[0]  
            for i in self.lista:
                if self.aux2 > i:
                    self.aux2 = i
            messagebox.showinfo("El Menor", f"El menor es {self.aux2}")  
        else:
            messagebox.showerror("Error", "Lista vacía")  

    def agregar(self):
        # Agrega los números de las cajas de texto a la lista
        try:
            self.a = int(self.n1.get())  
            self.lista.append(self.a)
            self.listview.insert((self.listview.size() + 1), self.a)
            self.n1.delete(0, END)
            self.b = int(self.n2.get())  
            self.lista.append(self.b)
            self.listview.insert((self.listview.size() + 1), self.b)
            self.n2.delete(0, END)
            self.listaElem.config(text=f"La lista: {self.lista}")  
            self.aux1 = self.lista[0]  
        except ValueError:
            messagebox.showerror("Error", "Algún dato no es número")  


if __name__ == "__main__":
    app = Principal()  
    app.inicio()       
