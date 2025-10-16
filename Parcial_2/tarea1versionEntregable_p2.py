from tkinter import *
from tkinter import messagebox

# --- Clase principal que define la ventana y toda su funcionalidad ---
class Ventana():
    # --- Método constructor: se ejecuta al crear un objeto de la clase ---
    def __init__(self):
        # 📋 Lista principal para almacenar todos los registros de los alumnos
        self.lista = []

        # 🪟 Crea la ventana principal de Tkinter
        self.ven = Tk()
        self.ven.title("Registro de calificaciones")  # 🏷️ Título de la ventana
        self.ven.geometry("400x600")  # 📐 Tamaño de la ventana

        # 🚀 Llama al método que crea y posiciona todos los elementos gráficos (widgets)
        self.inicio()

    # --- Método para crear la interfaz gráfica ---
    def inicio(self):
        # --- Creación de etiquetas (Label) y cajas de texto (Entry) para cada dato ---
        # .pack() es el gestor de geometría que apila los elementos uno debajo del otro.
        # pady añade un pequeño espacio vertical para que no estén pegados.
        
        # 🧱 Etiqueta y caja de texto para el nombre
        Label(self.ven, text = "Nombre: ").pack(pady = 10)
        self.name = Entry(self.ven)
        self.name.pack(pady = 3)

        # 📚 Etiqueta y caja de texto para la calificación 1
        Label(self.ven, text = "Calificacion 1: ").pack(pady = 10)
        self.cal1 = Entry(self.ven)
        self.cal1.pack(pady = 3)

        # 📚 Etiqueta y caja de texto para la calificación 2
        Label(self.ven, text = "Calificacion 2: ").pack(pady = 10)
        self.cal2 = Entry(self.ven)
        self.cal2.pack(pady = 3)

        # 📚 Etiqueta y caja de texto para la calificación 3
        Label(self.ven, text = "Calificacion 3: ").pack(pady = 10)
        self.cal3 = Entry(self.ven)
        self.cal3.pack(pady = 3)

        # --- Creación de los botones y asignación de sus funciones ---
        # El parámetro 'command' indica qué método se debe ejecutar al hacer clic.

        # 🔘 Botón para agregar el registro actual y preparar el siguiente
        self.botonAg = Button(self.ven, text = "Agregar otro", command = self.estruct)
        self.botonAg.pack(pady = 2)

        # 🚪 Botón para finalizar el registro, mostrar todos los datos y cerrar
        self.botonSalir = Button(self.ven, text = "Salir", command = self.fin)
        self.botonSalir.pack(pady = 2)

        # ⏳ Inicia el bucle principal de la ventana. Sin esta línea, la ventana se cerraría al instante.
        self.ven.mainloop()
    
    # --- Método que se ejecuta al presionar el botón "Salir" ---
    def fin(self):
        # 💾 Llama a self.estruct() para guardar el último registro que esté en las cajas de texto
        self.estruct()

        # 📜 Muestra una ventana emergente con la lista completa de todos los registros guardados
        messagebox.showinfo("Registro Final", self.lista)

        # 📴 Cierra la aplicación por completo
        exit(0)

    # --- Método para estructurar y validar los datos de entrada ---
    def estruct(self):
        # Este método actúa como un controlador: recoge los datos y, si son válidos, llama a otro método para procesarlos.
        
        try: 
            # 🧾 Obtiene los valores de las cajas de texto y los convierte a su tipo de dato correcto
            self.nam = str(self.name.get())
            self.c1 = int(self.cal1.get())
            self.c2 = int(self.cal2.get())
            self.c3 = int(self.cal3.get())

            # ⚙️ Valida que ningún campo esté vacío antes de continuar
            if not(self.nam == "" or self.c1 == "" or self.c2 == "" or self.c3 == ""):
                # Si los datos son correctos, llama a la función para ordenar las calificaciones
                self.orden()
            else:
                # Si algún campo está vacío, muestra un error
                messagebox.showerror('Error','Todos los campos son obligatorios.')
                
        except ValueError:
            # ⚠️ Este error ocurre si en las cajas de calificación se introduce texto en lugar de números.
            messagebox.showerror('Error','Introduce solo números en las calificaciones.')

    # --- Método para ordenar las 3 calificaciones de mayor a menor ---
    def orden(self):
        # 📋 Lista temporal para almacenar los datos del alumno actual ya ordenados
        lista1 = []

        # 🔡 Asigna los valores de la clase a variables locales para un código más legible
        nom = self.nam
        c1 = self.c1
        c2 = self.c2
        c3 = self.c3

        # 🔄 Este bloque de condicionales anidados compara las 3 calificaciones para encontrar el orden correcto
        # Nota: Los 'print' que aparecen aquí solo se verán en la consola o terminal, no en la ventana.
        if (c1 > c2):
            if (c1 > c3):
                # c1 es la mayor
                lista1.append(nom)
                lista1.append(c1)
                if (c2 > c3):
                    # Orden: c1, c2, c3
                    lista1.append(c2)
                    lista1.append(c3)
                else:
                    # Orden: c1, c3, c2
                    lista1.append(c3)
                    lista1.append(c2)
            else:
                # c3 es la mayor, Orden: c3, c1, c2
                lista1.append(nom)
                lista1.append(c3)
                lista1.append(c1)
                lista1.append(c2)
        else:
            if (c2 > c3):
                # c2 es la mayor
                lista1.append(nom)
                lista1.append(c2)
                if (c1 > c3):
                    # Orden: c2, c1, c3
                    lista1.append(c1)
                    lista1.append(c3)
                else:
                    # Orden: c2, c3, c1
                    lista1.append(c3)
                    lista1.append(c1)
            else:
                # c3 es la mayor, Orden: c3, c2, c1
                lista1.append(nom)
                lista1.append(c3)
                lista1.append(c2)
                lista1.append(c1)

        # 💾 Una vez ordenada, la lista temporal se agrega a la lista principal de la clase
        self.lista.append(lista1)

        # ✅ Muestra un mensaje para confirmar que el registro actual se guardó
        messagebox.showinfo("Registro Guardado", f"Registro guardado: {lista1}")
        
        # Limpia los campos para el siguiente registro
        self.name.delete(0, END)
        self.cal1.delete(0, END)
        self.cal2.delete(0, END)
        self.cal3.delete(0, END)


# --- Punto de entrada del programa ---
# Este bloque se asegura de que el código solo se ejecute cuando el archivo es el principal
if __name__ == "__main__":
    # 🧠 Se crea una instancia (un objeto) de la clase Ventana, lo que inicia la aplicación.
    app = Ventana()
    ("Error", "Ocurrió un error inesperado")
    
