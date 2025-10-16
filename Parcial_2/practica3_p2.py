from tkinter import * 
from tkinter import messagebox   # Importa el módulo para mostrar mensajes emergentes


from tkinter import * 
from tkinter import messagebox   # Importa el módulo para mostrar mensajes emergentes


def Ventana():

    def revisar():
        try:
            u = str(us.get())   # obtiene el texto escrito en la caja de usuario
            p = str(pas.get())  # obtiene el texto escrito en la caja de contraseña
            if u == "" or p == "":  # valida que no estén vacíos
                messagebox.showerror("Error", "Faltan datos")  # muestra error si faltan datos
            else: 
                if u == "admin" and p == "12345":  # validación simple de usuario y contraseña
                    messagebox.showinfo("Validacion", "Usuario y contrasela Correctos")  
                    # muestra mensaje de éxito
                else:
                    messagebox.showerror('Error', 'Usuario y/o contraseña incorrectos')
                    # muestra error si usuario o contraseña son incorrectos
            
        except ValueError:
            messagebox.showerror('Error', 'Introduce datos')  
            # en caso de que haya un error inesperado con los datos


    ven = Tk()  # crea la ventana principal
    ven.title('Programa 1 con Ventanas')  # título de la ventana
    ven.geometry('400x200')  # define el tamaño de la ventana

    # todo debe ir dentro de aquí
    # pack solo permite un elemento por renglón

    Label(ven, text="Usuario: ").pack(pady=10)  # etiqueta para el usuario
    us = Entry(ven)  # caja de texto para usuario
    us.pack(pady=3)

    Label(ven, text="Pasword: ").pack(pady=10)  # etiqueta para contraseña
    pas = Entry(ven)  # caja de texto para contraseña
    pas.pack(pady=5)

    boton = Button(ven, text='Aceptar', command=revisar)  
    # botón que llama a la función revisar
    boton.pack(pady=3)
    
    ven.mainloop()  # mantiene la ventana abierta hasta que se cierre


if __name__ == "__main__":
    Ventana()  # ejecuta la función principal
# no se necesita pasar parámetros porque las variables están en el objeto   