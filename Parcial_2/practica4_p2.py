from tkinter import * 
from tkinter import messagebox  # Importa módulo para mostrar mensajes emergentes

class Ventana():
    def __init__(self):
        # Crear ventana principal
        self.ven = Tk() 
        self.ven.title('Programa 1 con Ventanas')  # Título de la ventana
        self.ven.geometry('400x200')  # Tamaño de la ventana
        # todo debe ir dentro de aquí
        # pack solo permite un elemento por renglón
        # Label(ven, text = "Hola mundo").pack()
        self.inicio()  # Llama al método que crea los widgets
       
    def inicio(self):
        # Etiqueta y caja de texto para usuario
        Label(self.ven, text="Usuario: ").pack(pady=10)
        self.us = Entry(self.ven)  
        self.us.pack(pady=3)

        # Etiqueta y caja de texto para contraseña
        Label(self.ven, text="Pasword: ").pack(pady=10)  # pady: espacio vertical
        self.pas = Entry(self.ven)  
        self.pas.pack(pady=5)

        # Botón que ejecuta la validación
        self.boton = Button(self.ven, text='Aceptar', command=self.revisar)
        self.boton.pack(pady=3)
        
        self.ven.mainloop()  # Mantiene la ventana activa hasta que se cierre


    def revisar(self):
        # Función que valida los datos
        try:
            self.u = str(self.us.get())  # Obtiene lo escrito en usuario
            self.p = str(self.pas.get()) # Obtiene lo escrito en password

            if self.u == "" or self.p == "":  # Verifica que no estén vacíos
                messagebox.showerror("Error", "Faltan datos")
            else: 
                # Validación básica de usuario y contraseña
                if self.u == "admin" and self.p == "12345":
                    messagebox.showinfo("Validacion", "Usuario y contrasela Correctos")
                else:
                    messagebox.showerror('Error', 'Usuario y/o contraseña incorrectos')
            
        except ValueError:
            # Manejo de error si ocurre un problema inesperado
            messagebox.showerror
