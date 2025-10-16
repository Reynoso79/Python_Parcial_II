class Validar():
    # Clase que contiene distintos métodos para validar el contenido de una cadena

    def __init__(self):
        # Constructor: inicializa atributos de la instancia
        self.index = 0  # índice usado por el método ValidarConString para recorrer la cadena

    def ValidarAscii(self, valor):
        # Método que valida si una cadena está compuesta sólo por números, sólo por letras,
        # o por una mezcla de letras y números comprobando los códigos ASCII de cada carácter.
        con = 0   # contador de caracteres numéricos (0-9)
        con2 = 0  # contador de caracteres alfabéticos (A-Z, a-z)
        for i in valor:  # recorre cada carácter de la cadena "valor"
            # ord(i) devuelve el código ASCII del carácter i
            if ord(i) >= 48 and ord(i) <= 57:  # si el ASCII está entre 48 y 57 -> dígito
                con += 1  # incrementa contador de dígitos
            if (ord(i) >= 65 and ord(i) <= 90) or (ord(i) >= 97 and ord(i) <= 122):
                # si el ASCII está entre 65-90 (mayúsculas) o 97-122 (minúsculas) -> letra
                con2 += 1  # incrementa contador de letras

        # Después de recorrer la cadena, comparamos los contadores con la longitud total
        if con == len(valor):
            # todos los caracteres eran dígitos
            return "Numeros"
        elif con2 == len(valor):
            # todos los caracteres eran letras
            return "Letras"
        else:
            # mezcla de letras y números (o caracteres fuera de los rangos considerados)
            return "Letras y numeros"


    def ValidarConError(self, valor):
        # Método que intenta convertir la cadena a entero o flotante usando try/except.
        # Devuelve distinto texto según el tipo detectado o si no es número.
        a = 0      # variable para almacenar valor entero si la conversión tiene éxito
        b = 0.0    # variable para almacenar valor float si la conversión tiene éxito
        try:
            a = int(valor)  # intenta convertir a entero (int)
            return "numeros"  # si no lanza excepción, es un entero
        except ValueError:
            # si la conversión a entero falla, intentamos convertir a float
            try:
                b = float(valor)  # intenta convertir a número real (con decimales)
                return "Es numero real o con decimales"  # conversión exitosa a float
            except ValueError:
                # si también falla la conversión a float, no es un número
                return "letras o numeros"
            
    def ValidarConString(self, valor):
        # Método recursivo que busca el carácter '@' en la cadena usando el índice
        # almacenado en self.index. Si encuentra '@' devuelve que es un correo,
        # si recorre toda la cadena sin encontrarlo devuelve que no es correo.
        print(valor)  # imprime la cadena recibida (útil para depuración)
        if self.index < len(valor):
            # si el índice todavía está dentro de los límites de la cadena
            if valor[self.index] == '@':
                # si el carácter en la posición actual es '@'
                self.index = 0  # resetear el índice para futuras llamadas
                return "se es un correo"  # indica que contiene '@' (posible correo)
            else:
                # si el carácter actual no es '@'
                if self.index < len(valor):
                    # incrementar índice y llamar recursivamente para revisar el siguiente carácter
                    self.index += 1
                    return self.ValidarConString(valor)
                else:
                    # caso redundante: si el índice ya alcanzó el final
                    self.index = 0
                    return "no es un correo"
        else:
            # si el índice ya está fuera de la cadena (caso base), no contiene '@'
            self.index = 0
            return "no es un correo"
        
        # Alternativa más simple (descomentada en el código original):
        # if "@" in valor:
        #     return "si es un correo"
        # else:
        #     return "no es in correo"
