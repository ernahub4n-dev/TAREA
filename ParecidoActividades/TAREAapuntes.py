!!!!!!!!ANKIIII + MNEMOTECNIAS!!!
########################TEMA 1. ESTRUCTURAS DE DATOS########################
############################1. Sets#################################
#__________________________1______________________ Creación y propiedades       con {}  o set()
#__________________________2______________________ Métodos básicos de set           ,                   AÚR-De                 Add, Update, remove, discard

#__________________________3______________________ Operaciones entre conjuntos.                         UIDD
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
A | B # Unión      {1, 2, 3, 4, 5, 6}   s1.union(s2)
A & B # Intersección   {3, 4}    s1.intersection(s2)
A - B # Diferencia   {1, 2} solo elementos unicos al primer conjunto. (Solo A)  s1.difference(s2)
A ^ B # Diferencia simétrica {1, 2, 5, 6}         s1.symmetric_difference(s2)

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
########################################################################################################################
##############CÓDIGO EN BRUTO DE LOS PDFS. (Primeras unidades)
############################# Asignación con += en strings.
bienvenida = "Bienvenidos a "
bienvenida += "la asignatura "
bienvenida += "de programación I"

calificaciones = ["notable", "sobresaliente", "matricula de honor"]
calificaciones *=3  #It gives u a large list with the 3 elements repeated

###########################Concatenación y replicación de strings.
cadena1 = "Fundamentos de la " "Programación"
print(cadena1) #Fundamentos de la Programación

cadena2 = "Python" * 3
print(cadena2) #PythonPythonPython
############################## end="" y sep=""
frase = ["se", "muestra", "con", "guion"]
for palabra in frase:
    print(palabra, end="-")    #se-muestra-con-guion

print("se", "muestra", "con", "comas", sep = ",")     #se,muestra,con,comas

######################La función len() no es buena práctica usarlo para comprobar si esta vacio.
#versión incorrecta aunq funcione
if len(a) > 0:
    print("La variable A no esta vacía")

#Versión correcta
if a:
    print("La variable A no está vacía.")
###############Recuerda las funciones str() int() y float() para convertir a eso.

###################Funciones incorporadas en PYTH.  (hay algunos q me los salté por q yolo)

#  A A A        ALL or ANY of my ABS
# B B B         put the BYTED BOAL in a BIN
#  D D          reading a DICT in the gym DIR
#   R S T       un TIPO REDONDO hizo un SORTEo.

abs() #Devuelve el valor absoluto de un número
all() # Devuelve True si todos los elementos de la iteración son True
any() #Devuelve True si ALGÚN elemento de la iteración es True.

bin() #Convierte un nº entero en una cadena binaria
bool() #evuelve un valor booleano
bytes() #Devuelve un nuevo objeto de tipo bytes

dict() # Crea un nuevo diccionario
dir() #Devuelve el listado de nombres del directorio actual.

round() #Devuelve el número redondeado a n digitos
sorted() #Devuelve una lista ordenada de los elementos.
type() #Devuelve el tipo de un objeto
###########Funciones lambda
restar = lambda numero1, numero2 : numero1-numero2
resultado = restar(8, 2)

##################LISTAS
Lista = {"elemento1", "elemento2", "elemento3"]
for i, item in enumerate(Lista):
    print(f"{i}  :  item -> {item}")


Lista =  ["Elemento1", "elemento2", "elemento3"]
Muebles = ["mesa", "silla", "estanteria"]
for i, item in zip(Lista, Muebles):
    print(f"i: {i} - item: {item}")

#####################Manipulación de LISTAS  ->            P A R I D a S
######################Diccionarios métodos.
for value in diccionarioComidas.values():
    print(value) # it´ll print each value of the diccionar
for key in diccionarioComidas.keys():
    print(key)
    #and so on same analogy with .items() as u already know how to use.



#######método get() nos permite consultar el value para un key determinado
diccionarioComidas = {
    "entrante1":"ensalada",
    "entrante":"sopa",
    "main1":"carne",
    "main2":"pescado",
    "postre1":"fruta",
    "postre2":"helado"
}
print(diccionarioComidas.get("entrante1") #ensalada
######metodo del() elimina elementos del diccionario
del diccionarioComidas["postre2"]
                ##clear() ELIMINA todo el contenido del diccionario.


############Tuplas.    A diferencia de las listas, son inmutables. 
tupla = (1, 2, 3)
tupla = 1, 2, 3
#U can convert a list into a tuple with tuple()
#tuplas anidadas
tupla = 1, 2, ("a", "b"), 3
print(tupla[2][0]) #a
print(tupla[2][1]) #b
#Se puede iterar una tupla. y se puede asiganr el valor de una tupla a 3 elemntos.
tupla = (5, 2, 3)
x, y, z = tupla
#Método para tuplas, esta el count() de toda la vida,
# y el index() para obtener el índice de lo q le pases. En caso de no obtener se devuelve un ValueError.


#####################EJERCICIO PROFE.  # SI ESO MIRAR LOS OTROS POR ENCIMA DEL POWER LAS ULTIMAS PAGINAS. Y TAMBIEN MIRARSE EL POWER DE LA UD3
# Acceder a las calificaciones de un estudiante específico
print("La calificación de Maria es:", estudiantes['Maria'])

# Agregar un nuevo estudiante y su calificación al diccionario
estudiantes['Luis'] = 95

# Modificar la calificación de un estudiante
estudiantes['Pedro'] = 10000

# Eliminar a un estudiante del diccionario
del estudiantes['Carlos']

# Verificar si un estudiante está en el diccionario
if 'Ana' in estudiantes:
    print("Ana está en el diccionario.")
else:
    print("Ana no está en el diccionario.")









________________________________________________________________________________________________________________________
#EJERCICIOS DE CADENAS.
#Ejercicio 6
frase = input("Introduzca una frase:")
vocal = input("Introduzca una vocal")
frase_modificada = frase.replace(vocal, vocal.upper()) # Aqui estamos reemplazando la vocal que haya escrito con la vocal en mayúculas, dentro de la frase
print(f"Aquí esta su combinación: {frase_modificada}")

#EJERCICIOS DE CONDICIONALES.
#Ejercicio 6
name = input("¿Cómo te llamas? ")
gender = input("¿Cuál es tu sexo (M o H)? ").upper()
first_letter = name[0].lower()
if (gender == "M" and first_letter < 'm') or (gender == "H" and first_letter > 'n'):
    group = "A"
else:
    group = "B"

print("Tu grupo es " + group)

#  while sexo != "MUJER" or sexo != "HOMBRE":
#MAL!!, ES:
# while sexo != "MUJER" and sexo != "HOMBRE":


#Ejercicio 10
# 1️⃣ Elegir tipo de menú
decision = None  #Inicializa la variable primero, es obligatorio si luego pones el while deccision

while decision not in (1, 2):
    try:
        decision = int(input("Elige una opción (1- Vegetariana | 2- No vegetariana): "))
        if decision not in (1, 2):
            print("Debes elegir 1 o 2.\n")
    except ValueError:
        print("Introduce solo números.\n")


# 2️⃣ Configurar menú e ingredientes
if decision == 1:
    menu = "vegetariano"
    ingredientes = {
        "1": "Pimiento",
        "2": "Tofu"
    }
else:
    menu = "no vegetariano"
    ingredientes = {
        "1": "Peperoni",
        "2": "Jamón",
        "3": "Salmón"
    }
# 3️⃣ Elegir ingrediente (bucle limpio)
opcion = None

while opcion not in ingredientes:
    print(f"\nIngredientes disponibles:")
    for k, v in ingredientes.items():
        print(f"{k}- {v}")

    opcion = input("Elige un ingrediente: ") #the user must type only the number ("1", "2", "3").

    if opcion not in ingredientes:  
        print("Opción inválida, vuelve a intentarlo.\n")


decision_ingrediente = ingredientes[opcion]


# 4️⃣ Resumen final
print("\n--- RESUMEN DE TU PEDIDO ---")
print(f"Pizza {menu}")
print(f"Ingredientes: Mozzarella, Tomate y {decision_ingrediente}")







#EJERCICIOS DE BUCLES.   #range(1,5) empieza desde el 1 y acaba en 4)

#Ejercicio 4

#Otra version, si te fijas al final del 0 imprimiria una ,   esto lo corrige.
numero = int(input("Introduce un entero positivo: "))

while numero < 0:
    numero = int(input("INCORRECTO, introduce un entero positivo: "))

for x in range(numero, -1, -1): #fin es -1 , es decir 0.
    if x == 0:
        print(x)
    else:
        print(x, end=", ")

#Ejercicio 5
amount = float(input("¿Cantidad a invertir? "))
interest = float(input("¿Interés porcentual anual? "))   #user types 10%
years = int(input("¿Años?"))
for i in range(years):
    amount *= 1 + interest / 100 
    print("Capital tras " + str(i+1) + " años: " + str(round(amount, 2)))


#Ejercicio 9
key = "contraseña"
password = ""
while password != key:
    password = input("Introduce la contraseña: ")
print("Contraseña correcta")

#Ejercicio 10

numero = int(input("Introduce un número entero: "))
if numero <= 1:
    print("No es un número primo")
      #Sabemos que de 1 para abajo no nay numeros primos
else:
    es_primo = True
    for i in range(2, numero):  #va del rango del 2 al numero, sin contar numero.
        if numero % i == 0:     #Primo es si es divisible entre 1 y el mismo. Es decir que si un número de entre. YA ENTIENDO, A LA MINIMA QUE ENCUENTRE 
            #un numero que % == 0, break, x ej si es 8 a la minima en el 2 ya romperia el bucle
            es_primo = False     #el rango es divisible se invalidaria(divisible entre otro numero)
            break
    if es_primo:
        print("Es un número primo")
    else:
        print("No es un número primo")


#Ejercicio 12
frase = input("Introduce una frase: ").lower()
letra = input("Introduce una letra: ").lower()
veces_aparece = frase.count(letra)

print(f"La letra '{letra}' aparece {veces_aparece} veces en la frase.")


#EJERCICIOS DE LISTAS Y TUPLAS.

#Ejercicio 5
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in range(1, 11):
    print(numbers[-i], end=", ")

#Ejercicio 6
#Acuerdate que no podemos remover objetos de una lista que estamos recorriendo mientras. si hicieses eso, tendrías que poner []
# O no modificar la lista original mientras la recorres.
#Ejercicio 9
palabra = input("Introduce una palabra: ").lower()  
vocales = "aeiou"

for vocal in vocales:
    contador = palabra.count(vocal)
    print(f"La vocal '{vocal}' aparece {contador} veces")

#Ejercicio 10

lista = [50, 75, 46, 22, 80, 65, 8]
lista_ordenada = lista.sort()     #el método .sort() ordena la lista in situ y no devuelve nada
#si quieres que devuelva tienes que usar lista_ordenada = sorted(lista)
print(f"Aquí la lista ordenada {lista_ordenada}")

#Lo correcto sería :
lista = [50, 75, 46, 22, 80, 65, 8]
print(f"Aquí la lista ordenada {lista.sort()}")

#Métodos con punto (objeto.método()) como lista.sort() o lista.reverse() modifican la lista directamente y no devuelven nada → devuelven None.
#Funciones externas sin punto como min(lista), max(lista) o sorted(lista) devuelven un valor (un número o una nueva lista) y no modifican la original.

precios = [50, 75, 46, 22, 80, 65, 8]
precio_minimo = min(precios)
precio_maximo = max(precios)
print(f"El precio menor es: {precio_minimo}")
print(f"El precio mayor es: {precio_maximo}")

#Ejercicio 12

#Primero como seleccionamos los elementos de una fila o columna? 
a = (
    (1, 2, 3),
    (4, 5, 6)
)
a[i] → fila i
a[i][k] → elemento de la fila i, columna k
Ejemplos:
a[0]      # (1, 2, 3)  → fila 0
a[1]      # (4, 5, 6)  → fila 1
a[0][2]   # 3          → fila 0, columna 2 OJO, aqui no te da la columna entera(de la fila 0, agarramos el elemento 2)

#SEGUNDO, ahora como se calcula el producto matricial? 
# Cada número del resultado se obtiene multiplicando una FILA de A por una COLUMNA de B y sumando.
# Y asi obviamente el resultado será un 2X2.
Resultado =  ( ?  ? )
             ( ?  ? )

#TERCERO Vamos a calcular el primer número. FILA 1 X COLUMNA 1 . 
    # Fila 1 de A → (1, 2, 3)        # Columna 1 de B → (-1, 0, 1)
#1 × (-1)
#2 × 0
#3 × 1                  #y sumas los resultados , resultado = 2
#Fácil pues ahora con el siguiente : Posición (fila 1, columna 2)    Fila 1 de A → (1, 2, 3)     Columna 2 de B → (0, 1, 1)
#piensa en los numeros para identificar posiciones en la matriz

a = ((1, 2, 3),
     (4, 5, 6))
b = ((-1, 0),
     (0, 1),
     (1,1))
result = [[0,0],
          [0,0]]
for i in range(len(a)): # filas de A. len de A es 2 elementos                ->           i = 0(1era fila) i = 1, 
    for j in range(len(b[0])): # columnas de B, SIMPLEMENTE len(b[0]) para saber el nºcolumnas  j = 0 j= 1
        #una vez tenemos el nº de filas/columnas, tenemos que colocar los numeros en result[][] de tal manera que matchee la posición y operar
        for k in range(len(b)): #len b ahora normal te daria  k=0 k=1 k=2, k es para recorrer los 3 elementos de fila y columna . Piensa en 1 2 3    
            result[i][j] += a[i][k] * b[k][j]  
#vale y repetir el proceso ahora loopeando k, a[0][1] * b[1][0]. Y vamos sumando ese resultado a result.
#Cuando acabe con el loop de k, empezará con otro de j(1) y repetir asi el mismo proceso. result[0][1] += ...


#So let´s tuple the list [[0,0]],[[0,0]]
for i in range(len(result)):  #len(result) -> 0 , 1 or [], []
    result[i] = tuple(result[i]) #we tuple both filas,  0 and 1
result = tuple(result)  #finally we have [(0,0),(0,0)], so we need to tuple the entire matrix -> ((0,0),(0,0))
for i in range(len(result)): #and finally we show each fila tupllezied
    print(result[i])




#Ejercicio 13
entrada = input("Introduce números separados por comas: ")

numeros_str = entrada.split(",")   #Las , introducidas por el usuario las CORTAMOS, y .split devuelve los trozos restantes en una lista.
numeros = [float(x) for x in numeros_str]





#EJERCICIOS DE DICCIONARIOS,
#Cuando usas in con un diccionario, Python SOLO mira las claves (keys)
#MIS ERRORES: keys() no se llama con un argumento, devuelve todas las claves del diccionario. lo mismo con value()

#Exercise 5
#Otra version con el .items(), Te evitas repetir asignaturas[asignatura]: 
asignaturas = {
    'Matemáticas': 6,
    'Física': 4,
    'Química': 5
}
total_creditos = 0
for asignatura, creditos in asignaturas.items(): #asignaturas.items() devuelve algo así ->  [('Matemáticas', 6), ('Física', 4), ('Química', 5)]
    print(f"{asignatura} tiene {creditos} créditos") #si fuese for asignatura in asignaturas, aqui tendrías que poner asignaturas[asignatura] para obtener los créditos
    total_creditos += creditos  # vamos sumando los créditos
print(f"El número total de créditos del curso es {total_creditos}")
            
#Exercise 8
entrada = input("Introduce palabras y traducciones (es:en separadas por comas): ")

diccionario = {}

for par in entrada.split(","):
    esp, eng = par.split(":")
    diccionario[esp] = eng

frase = input("Introduce una frase en español: ")
traduccion = [] # 4. Traducimos palabra a palabra

for palabra in frase.split(): #Por defecto, split() separa la cadena por espacios en blanco:
    if palabra in diccionario:
        traduccion.append(diccionario[palabra]) #we r going to append the value of palabra(traducida)
    else:
        traduccion.append(palabra) #If a word is not in the dictionary we must leave it without traduction.
print(" ".join(traduccion)) # 5. Mostramos el resultado.  “Join all elements of the list into one string, putting a space between each word”

       
#Exercise 9     
#Mi código mejorado. SI CON EL CONTINUE VUELVE AL LOOP INICIAL
#CONTINUE SOLO SE PUEDE USAR CON FOR O WHILE.         #if decision != 1, 2, 3:       # if decision not in (1, 2, 3)!! 
diccionario_facturas = {}
cobrado = 0

while True:
    decision_usuario = input(
        "Introduzca decisión de factura (AÑADIR, PAGAR, TERMINAR): "
    ).upper()

    if decision_usuario == "AÑADIR":
        numero_factura = int(input("¿Cuál es el número de factura? "))
        coste = float(input("¿Cuál es el coste de la factura? "))
        diccionario_facturas[numero_factura] = coste

    elif decision_usuario == "PAGAR":
        factura_eliminada = int(input("¿Cuál es el número de factura a pagar? "))
        if factura_eliminada in diccionario_facturas:
            cobrado += diccionario_facturas[factura_eliminada]
            del diccionario_facturas[factura_eliminada] # en diccionarios no existe .remove()
        else:
            print("Esa factura no existe.")

    elif decision_usuario == "TERMINAR":
        break  #That break exits the while True loop, not just the elif.

    else:
        print("Opción no válida.") #Yo aqui pondria un continue ya el texto siguiente se printeraria
        continue
        
    pendiente = sum(diccionario_facturas.values())
    
    print("Cobrado hasta ahora:", cobrado)
    print("Pendiente de cobro:", pendiente)
    print("-" * 30)

#EJERCICIOS DE FUNCIONES.
#Exercise 3
def factorial(numero):
    resultado = 1
    for i in range(1, numero + 1):
        resultado *= i
    return resultado


numero = int(input("Introduce un número entero positivo: "))

while numero <= 0:
    numero = int(input("Debe ser positivo. Introduce otro: "))
    
print("El factorial es:", factorial(numero))
        


#12
def a(cadena):
    diccionario = {}

    for x in cadena:
        if x not in diccionario:
            diccionario[x] = 1
        else:
            diccionario[x] += 1
    return diccionario

def b(diccionario):
    palabra_masrepe = None
    frecuencia_masrepe = 0
#ahhh ya entiendo, Lo que pasa es que se va guardando siempre la mayor que hemos encontrado hasta ese momento.
    for palabra, frecuencia in diccionario.items():
        if frecuencia > frecuencia_masrepe
            frecuencia_masrepe = frecuencia
            palabra_masrepe = palabra
    return palabra_masrepe, frecuencia_masrepe




cadena = input("Introduce una frase: ").split()
diccionario = a(cadena)
resultado = b(diccionario)

print(diccionario)
print("La palabra más repetida es:", resultado[0])
print("Con frecuencia:", resultado[1])






