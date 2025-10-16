from tkinter import *
from tkinter import messagebox
# from ValidarRepaso import Validaciones  # 📘 Importa la clase Validaciones desde otro archivo

# --- Clase Principal que define la estructura y comportamiento de la ventana ---
class Principal():
    # --- Método constructor: se ejecuta al crear un objeto de la clase Principal ---
    def __init__(self): # solo se ejecuta una vez
        self.ventana = Tk()   # 🪟 Crea la ventana principal
        self.ventana.title("Validador y Lista") # Agrega un título a la ventana
        self.ventana.geometry("550x250") # tamaño de ventana
        
        # --- Variables de instancia para manejar el estado y los datos ---
        self.lista = []   # 📋 Lista interna para guardar los datos concatenados
        self.est = False  # Una bandera (booleano) para saber si la validación fue exitosa
        self.contador = 0 # Contador para el número de elementos en la lista
        self.conConincidencias = 0 # Contador auxiliar para las funciones de validación recursivas
        
        self.inicio() # Llama al método que construye la interfaz gráfica

    # --- Método para crear y posicionar todos los widgets (elementos gráficos) en la ventana ---
    def inicio(self):
        
        # --- Creación de etiquetas y cajas de texto (Entry) ---
        Label(self.ventana, text= "Letras minusculas").place(x = 10, y = 20)
        self.minus = Entry(self.ventana)
        self.minus.place(x = 10, y = 50)
        
        Label(self.ventana, text= "Letras mayusculas").place(x = 150, y = 20)
        self.mayus = Entry(self.ventana)
        self.mayus.place(x = 150, y = 50)
        
        Label(self.ventana, text= "Numeros").place(x = 300, y = 20)
        self.num = Entry(self.ventana)
        self.num.place(x = 300, y = 50)
        
        # --- Creación del Listbox para mostrar los elementos agregados ---
        self.listview = Listbox(self.ventana, width= 15, bg= "black", activestyle= "dotbox", fg="white")
        self.listview.place(x=450, y = 20)
        
        # --- Etiqueta para mostrar el contador de elementos ---
        self.pritnCont = Label(self.ventana, text= "0")
        self.pritnCont.place(x = 150, y = 80)
        
        # --- Creación de los botones con sus respectivas funciones ---
        Button(self.ventana, text= "Validar", command= self.validar).place(x = 120, y = 120)
        Button(self.ventana, text= "Agregar", command= self.agregar).place(x = 200, y = 120)

        # --- Inicia el bucle principal de la ventana para que sea visible y responda a eventos ---
        self.ventana.mainloop()

    # --- Método que se ejecuta al presionar el botón "Validar" ---
    def validar(self):
        try:
            # --- Obtiene el texto de cada caja ---
            min = self.minus.get()
            may = self.mayus.get()
            nu = self.num.get()

            # --- Llama a los métodos de validación para cada caja de texto ---
            if self.validmin(min, 0) and self.validMay(may, 0) and self.validNum(nu):
                self.est = True # Si todo es correcto, cambia el estado a True
                messagebox.showinfo("Completo", "Datos validos")
            else:
                # Si alguna validación falla, el estado se mantiene o se vuelve False
                self.est = False
                messagebox.showerror("Error", "Uno o más datos no son válidos. Los campos incorrectos han sido borrados.")

        except Exception as e: # Captura cualquier error inesperado
            messagebox.showerror("Error", f"Ha ocurrido un error: {e}")
    
    # --- Método que se ejecuta al presionar el botón "Agregar" ---
    def agregar(self):
        try: 
            # --- Verifica si la validación fue exitosa (si self.est es True) ---
            if self.est: 
                # Concatena los datos validados
                registro = self.palMinus + self.palMayus + str(self.palNumero)
                
                # --- Agrega el registro a la lista interna y al Listbox visible ---
                self.lista.append(registro)
                self.listview.insert(END, registro) # Inserta el elemento al final del Listbox
                
                self.est = False # Resetea el estado de validación para el próximo ingreso
                self.contador += 1 # Incrementa el contador
                
                # --- Limpia las cajas de texto para el siguiente ingreso ---
                self.minus.delete(0, END)
                self.mayus.delete(0, END)
                self.num.delete(0,END)
                
                # --- Actualiza la etiqueta que muestra el número de elementos ---
                self.pritnCont.config(text = str(self.contador))
            else:
                # Muestra un error si se intenta agregar sin haber validado correctamente antes
                messagebox.showerror("Error", "Debe validar los datos antes de agregar")
            
        except Exception as e: # Captura cualquier error
            messagebox.showerror("Error", f"No se pudo registrar el dato: {e}")

    # --- Función recursiva para validar que todos los caracteres sean minúsculas ---
    def validmin(self, letr, cnt):
        if cnt < len(letr): # Mientras no se haya recorrido toda la cadena
            # Comprueba si el caracter actual está en el rango de 'a' a 'z' usando su valor ASCII
            if ord(letr[cnt]) >= 97 and ord(letr[cnt]) <= 122:
                self.conConincidencias += 1 # Si es minúscula, incrementa el contador de coincidencias
            
            # Llama a la misma función para el siguiente caracter
            return self.validmin(letr, cnt + 1)

        # Cuando se ha recorrido toda la cadena, compara si el número de coincidencias es igual al largo de la cadena
        elif self.conConincidencias == len(letr) and len(letr) > 0:
            self.palMinus = letr # Guarda la palabra si es válida
            self.conConincidencias = 0 # Reinicia el contador para la próxima validación
            return True # Retorna verdadero
        
        # Si no fue válido (o estaba vacío)
        self.conConincidencias = 0 # Reinicia el contador
        if len(letr) > 0: self.minus.delete(0,END) # Borra la caja de texto si contenía algo inválido
        return False # Retorna falso

    # --- Función recursiva para validar que todos los caracteres sean mayúsculas ---
    def validMay(self, letr, cnt):
        if cnt < len(letr): # Mientras no se haya recorrido toda la cadena
            # Comprueba si el caracter actual está en el rango de 'A' a 'Z'
            if ord(letr[cnt]) >= 65 and ord(letr[cnt]) <= 90:
                self.conConincidencias += 1 # Si es mayúscula, incrementa el contador
            
            # Llama a la misma función para el siguiente caracter
            return self.validMay(letr, cnt + 1)

        # Al terminar, comprueba si todos los caracteres fueron mayúsculas
        elif self.conConincidencias == len(letr) and len(letr) > 0:
            self.palMayus = letr # Guarda la palabra si es válida
            self.conConincidencias = 0 # Reinicia el contador
            return True # Retorna verdadero
        
        # Si no fue válido (o estaba vacío)
        self.conConincidencias = 0
        if len(letr) > 0: self.mayus.delete(0,END) # Borra la caja de texto
        return False # Retorna falso

    # --- Función para validar si el texto es un número (entero o decimal) ---
    def validNum(self, caracter):
        try:
            # Intenta convertir el texto a un número flotante (esto acepta enteros y decimales)
            float(caracter)
            if len(caracter) > 0:
                self.palNumero = caracter # Si tiene éxito y no está vacío, guarda el número
                return True # Retorna verdadero
            else:
                return False # Si está vacío, es inválido
        except ValueError:
            # Si la conversión falla, significa que no es un número
            self.num.delete(0,END) # Borra la caja de texto
            return False # Retorna falso


# --- Punto de entrada del programa ---
if __name__=="__main__":
    # Crea una instancia de la clase Principal, lo que inicia la aplicación
    app = Principal()