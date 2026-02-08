# 1.Pedir una palabra y mostrarla en mayúsculas, minúsculas y con la primera letra en 
# mayúscula. 
# 2. Ingresar una frase y mostrar la cantidad de palabras que contiene. 
# 3. Escribir un programa que reemplace todas las vocales de una palabra por *

# palabra = input("Ingrese una palabra:")
# palabra.upper()
# palabra.lower()
# palabra.capitalize()
# print(palabra.upper())
# print(palabra.lower())
# print(palabra.capitalize())

# frase = input("Ingrese una frase: ")
# print(frase.split())
# cantidad = len(frase)
# print(f"La cantidad de palabras que contiene la frase es: {cantidad}")

# frase = input("Ingrese una frase: ")
# for vocal in "aeiouAEIOU":
    # frase = frase.replace(vocal, "*")
# print(frase)

# Slices:
# cadena1 = "Hola mundo"
# print(cadena1[3:])
# 
# cadena2 = "Hola capo"
# print(cadena2[2:6])
# cadena3 = "hola dani"
# print(cadena3[::])
# cadena4 = "hola master"
# print(cadena4[:])
# cadena5 = "Roma\paris"
# pr}int(cadena5[::-1])
# saludo = "hola a todos \nvirgolinis"
# print(saludo)
# print(list(cadena1))
# def split():
    # c = "una cadena con espacios."
    # return c.split()
# print(split())
# def join():
    # xs = ["a", "b", "c"]
    # return ", 1 ".join(xs)
# print(join())

# matriz = [[1,2,3],[4,5,6],[7,8,9]]
# print(matriz[1][2])"n\---"

# m = [[1, 2, 3], [4, 5, 6]]
# def imprimir_matriz_m(m):
    # cantidad_de_filas = len(m)
    # cantidad_de_columnas = len(m[0])
    # for f in range(cantidad_de_filas):
        # for c in range(cantidad_de_columnas):
            # print(m[f][c], end=" ")
        # print()
# imprimir_matriz_m(m)

# t = "t", "b","r",
# lista = []
# lista.append(t)
# print(lista)

# def contar_palabras(cadena):
    # cantidad_de_palabras = 0
    # palabras = cadena.split()
# 
    # for palabra in palabras:
        # if len(palabra) > 4:
            # cantidad_de_palabras +=1
# 
    # return cantidad_de_palabras
# 
# texto = "Hola mundo, este ejercicio estuvo un poco dificil."
# resultado = contar_palabras(texto)
# print(contar_palabras("hola mundo, tengo hambre, tengo ganas de comer un buen pancho."))
# print(f"La cantidad de palabras con más de 4 letras son: {resultado}")

# def contar_palabras_largas(cadena):
    # Separamos la cadena en una lista usando los espacios como división
    # palabras = cadena.split()
    # 
    # Inicializamos un contador
    # contador = 0
    # 
    # Recorremos cada palabra de la lista
    # for palabra in palabras:
        # Verificamos si tiene más de 4 letras
        # if len(palabra) > 4:
            # contador += 1
            # 
    # return contador

# Ejemplo de uso:
# texto = "Python es un lenguaje de programación muy potente"
# resultado = contar_palabras_largas(texto)
# print(f"Palabras con más de 4 letras: {resultado}")

# print("========= REGISTRO DE ALUMNOS INSCRIPTOS =========")
# numero_de_legajo = int(input("Inrgese su número de legajo o 0 para cerrar: "))
# lista_de_inscriptos = []
# 
# while numero_de_legajo > 0:
    # lista_de_inscriptos.append(numero_de_legajo)
    # numero_de_legajo = int(input("Ingrese su número de legajo (<=0 para terminar: "))
# print("Lista de inscriptos:", lista_de_inscriptos)

# cadena = input("Inrgese una palabra: ")
# print("Palabra en Mayúscula: ", cadena.upper())
# print("Palabra en minuúscula: ", cadena.lower())
# print("Con la primera letra en mayuscula: ", cadena.capitalize())
# 
# frase = input("Ingrese una frase: ")
# frase = frase.split()
# cantidad_de_palabras = len(frase)
# print("Cantidad de palabras que contiene: ",cantidad_de_palabras)

# def reemplazar_vocales(frase: str) -> str: 
    # vocales = {'a', 'e', 'i', 'o', 'u','A', 'E', 'I', 'O', 'U'}
    # resultado = []
    # for letra in frase:            
        # if letra in vocales:         
            # resultado.append('*')
        # else:
            # resultado.append(letra)
    # return ''.join(resultado)
# segunda_frase = input("Ingrese una nueva frase: ")
# print(reemplazar_vocales(segunda_frase))
# --------------------------

# lista_de_numeros = [] 
# for i in range(5):
    # num = int(input("Ingrese un numero: "))
    # print(num)
    # lista_de_numeros.append(num)
# print(f"""
# Lista de números: {lista_de_numeros}
# Maximo: {max(lista_de_numeros)}
# Mínimo: {min(lista_de_numeros)}
# """)

# lista_frutas = ["pera","banana", "manzana"]
# lista_frutas.remove("banana")
# lista_frutas.insert(2,"Uva")
# 
# lista_invertida = lista_frutas[::-1] 
# print(lista_invertida)
# --------------------------------

