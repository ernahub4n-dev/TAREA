!!!!!!!!ANKIIII + MNEMOTECNIAS!!!
########################TEMA 1. ESTRUCTURAS DE DATOS########################
############################1. Sets#################################
#__________________________1______________________ Creación y propiedades
#__________________________2______________________ Métodos básicos de set           ,                   AÚR-De  Add, Update, remove, discard

#__________________________3______________________ Operaciones entre conjuntos.                         UIDD
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
A | B # Unión      {1, 2, 3, 4, 5, 6}
A & B # Intersección   {3, 4}
A - B # Diferencia   {1, 2} solo elementos unicos al primer conjunto. (Solo A)
A ^ B # Diferencia simétrica {1, 2, 5, 6}

###########################2. Compresión de listas##########################
#__________________________4______________________ Lista comprimida básica x for x...
#__________________________5______________________ Compresión con condición.
#__________________________6______________________ Compresión de sets y diccionarios.
set_cadenas = {"abc", "rst"}
print({letra.upper() for letra in set_cadenas})  # Output: {"RST", "ABC"}

diccnotas = {"Ana": 9, "Luis": 4, "Marta": 7, "Pedro": 3}
aprobados = {alumno: nota for alumno, nota in diccnotas.items() if nota >= 5} #u can also nota: alumno so it would reverse the key value
subir_1_usandocompresion = {alumno: nota + 1 for alumno, nota in diccnotas.items()}


###########################3. Carácteres de escape########################
#__________________________7______________________ Uso de escapes
print("Nombre:\tAna\nEdad:\t25\nCiudad:\tMadrid")
#__________________________8______________________ Raw strings
print(r"Hola\nBienvenidos\nPython")  # Si queremos ignorar las barras y los caracteres de escape: r

###########################4. Métodos de strings#########################
#__________________________9______________________ Métodos booleanos     ,                   SALUDAT 
texto = "Python123"

print(texto.isspace()) #True if all the characters in the string are whitespace characters (spaces, tabs, newlines)
print(texto.isalpha())  # False.     True would be if it only contained letters
print(texto.islower())  # False, because there are uppercase letters
print(texto.isupper())  # False, because there are lowercase letters 
print(texto.isdecimal()) #True if all the characters in the string are decimal characters (0-9)
print(texto.isalnum())  # True, because it contains only letters and numbers
print(texto.istitle()) #True if first letter of each word capitalized and the rest lowercase

#_________________________10______________________ Startswith y endswith
#_________________________11______________________ Split and join
texto = "Aprender Python es divertido" 
palabras = texto.split() # ['Aprender', 'Python', 'es', 'divertido']   Aqui convertimos un STR a LISTA 
nuevo = "-".join(palabras)  # "Aprender-Python-es-divertido"             Aqui convertimos una LISTA a STR

########################TEMA 2. EXPRESIONES REGULARES########################
#_________________________16______________________ Regex básico          1. patron     2. resultado     3. findall solo reemplaza .search
#Busca la palabra "python" dentro de: "Estoy aprendiendo Python"
import re
patron = re.compile("python") 
resultado = patron.search("Estoy aprendiendo Python") #ponemos el texto donde buscar
print(resultado.group()) #y esa busqueda/resultado la ponemos en un grupo    #python

#_________________________17______________________ Símbolos regex
#Crear una expresión regular para:            Van dentro de re.compile(r"\d{3}"), re.search, re.match, re.findall

########################TEMA 3. ARCHIVOS Y DIRECTORIOS########################          1. os.getcwd()   2. os.makedirs("")  3. if ruta.is_absolute()
#_________________________19______________________ Directorio de trabajo
import os 
print("Directorio actual:", os.getcwd()) 

#_________________________20______________________Crear carpetas
os.makedirs("C:\\CarpetaEjemplo\\NuevaCarpeta") 
#_________________________21______________________Rutas absolutas y relativas
if ruta.is_absolute(): #Obvio devuelve true false


#_________________________22______________________Validez de archivos                         EFD , aqui si usamos os.path 
#1. Comprueba si un ARCHIVO o DIRECTORIO existe .       Dentro de () se pone la ruta
os.path.exists("archivo.txt")  
#2. Comprueba si un elemento es un archivo 
os.path.isfile("archivo.txt")
#3. Comprobar si un elemento es un directorio
os.path.isdir("mi_carpeta")

#4. Obtén su tamaño
os.path.getsize("archivo.txt")
#5. Lista el contenido de un directorio
contenido = os.listdir(".") #Lista archivos y carpetas en el directorio actual. Si la ruta no existe evidentenement error
contenido = os.listdir("..") #Lista archivos y carpetas en el directorio padre
print(os.listdir("../directorio/micarpeta")) #también se puede poner una ruta concreta

 
#_________________________23______________________ Lectura de archivos           read, readlines, for linea in f
#Leer un archivo.
with open("C:Users\\Nahuel\\archivo.txt") as f:  #Por defecto open abre el archivo en modo "r"
    contenido = f.read()  #lee todo el archivo y lo devuelve como un string gigante. Útil para regex, .replace()...  
    lineas = contenido.splitlines()
    secuencia_arn = "".join(lineas[1:])     #Así lo obtenemos en una cadena de str

#Leer obteniendo lista
with open("C:Users\\Nahuel\\archivo.txt") as f:
    lineas = f.readlines()  #Cada línea del archivo es un elemento de la lista, incluyendo los tabs. 
    secuencia_arn = "".join(linea.strip() for linea in lineas[1:])
#Iterar línea a línea.
with open("C:Users\\Nahuel\\archivo.txt") as f:
    for linea in f:
        print(linea.strip())  # .strip() para eliminar saltos de línea y espacios en blanco
                            # here we could write if startswith continue so we can ignore that line.


#_________________________24______________________Escritura de archivos            f.write directamente 
with open("C:Users\\Nahuel\\archivo_salida.txt", "w") as f:  
    f.write("Primera línea\n") 
    f.write("Segunda línea\n")

#_________________________25______________________JSON
#Lectura de un fichero JSON.
import json
with open("datos.json", "r") as f:
    datos = json.load(f.read()) 
#Escritura de un fichero JSON.
import json
contenido = {"nombre": "Ana", "edad": 30, "ciudad": "Madrid"}
with open("datos.json", "w") as f:
    json.dump(contenido, f)

########################TEMA 4.  MANEJO DE EXCEPCIONES.########################
#_________________________26______________________ TRY & EXCEPT basic
#_________________________27______________________Múltiples excepciones
try:
    int("a")
except (ValueError, ZeroDivisionError):
    print("Error controlado")
#_________________________28______________________Finally, very easy, try:  except ... finally
#_________________________29______________________Excepción personalizada
class AgeError(Exception):  #normal exception like ValueError for example
    pass #this means nothing, just empty block-placeholder
 #Decide WHEN TO TRIGGER IT:   RAISE!
age = int(input("Enter age: "))
if age < 0:
    raise AgeError("Age cannot be negative") #like a normal exception, it stops the program and shows a traceback

########################TEMA 5 DEBUGGING########################
#_________________________30______________________Traceback
#_________________________31______________________Assertions
x = -1
assert x > 0, "El número debe ser positivo" #If x <= 0, raises AssertionError with the message and shows a traceback
#_________________________32______________________Logging .
import logging

logging.basicConfig(level=logging.INFO)

class Calculadora:
    def sumar(self, a, b):
        try:
            resultado = a + b
            logging.info(f"Suma exitosa: {a} + {b} = {resultado}")
            return resultado
        except Exception as e:
            logging.error(f"Error en la suma: {e}")
            return None

    def restar(self, a, b):
        try:
            resultado = a - b
            logging.info(f"Resta exitosa: {a} - {b} = {resultado}")
            return resultado
        except Exception as e:
            logging.error(f"Error en la resta: {e}")
            return None

    def multiplicar(self, a, b):
        try:
            resultado = a * b
            logging.info(f"Multiplicación exitosa: {a} * {b} = {resultado}")
            return resultado
        except Exception as e:
            logging.error(f"Error en la multiplicación: {e}")
            return None

    def dividir(self, a, b):
        try:
            if b == 0:
                raise ValueError("No se puede dividir por cero.")
            resultado = a / b
            logging.info(f"División exitosa: {a} / {b} = {resultado}")
            return resultado
        except Exception as e:
            logging.error(f"Error en la división: {e}")
            return None
# Ejemplo de uso
calculadora = Calculadora()
# Operaciones válidas
resultado_suma = calculadora.sumar(10, 5)
resultado_resta = calculadora.restar(10, 5)
resultado_multiplicacion = calculadora.multiplicar(10, 5)
resultado_division = calculadora.dividir(10, 2)
# Operación inválida (división por cero)
resultado_division_invalida = calculadora.dividir(10, 0)





