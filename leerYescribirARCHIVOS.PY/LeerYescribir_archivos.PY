# # 📂 ¿Qué es trabajar con archivos en Python?

# # Un archivo es como un cuaderno en tu PC 📒
# # Python puede:

# # Crear archivos
# # Escribir dentro
# # Leer lo que hay dentro

# # Creacion de un archivo
# archivo = open("mi_archivo.txt", "w")
# archivo.write("Hola mundo")
# archivo.close()

# # ¿Qué significa esto?
# # open("mi_archivo.txt", "w")
# # "mi_archivo.txt" → nombre del archivo
# # "w" → modo escritura (write)
# # write() → escribe texto dentro
# # close() → cierra el archivo (IMPORTANTE)

# # Escribir varias líneas
# archivo = open("mi_archivo.txt", "w")

# archivo.write("Primera línea\n")
# archivo.write("Segunda línea\n")

# archivo.close()

# # Leer un archivo
# archivo = open("mi_archivo.txt", "r")

# contenido = archivo.read()
# print(contenido)

# archivo.close()

# "r" = read (leer)

# read() = lee TODO el archivo

# Agregar sin borrar

# ⚠️ IMPORTANTE:
# Si usas "w" otra vez → borra todo

# Para evitar eso usamos:

# archivo = open("mi_archivo.txt", "a")

# archivo.write("Nueva línea agregada\n")

# archivo.close()

# "a" = append

# 👉 Agrega sin borrar lo anterior






# EJERCICIO BÁSICO (nivel 1)

# 👉 Haz un programa que haga esto:

# 📌 PARTE 1 — Crear archivo
# Crea un archivo llamado: ejercicio.txt
# Escribe dentro:
# Hola
# Estoy aprendiendo Python
# 📌 PARTE 2 — Leer archivo
# Abre el mismo archivo
# Muestra el contenido en pantalla

# archivo = open ("ejercicio.txt" , "w")
# archivo.write("Hola /n")
# archivo.write("Estoy aprendiendo python")
# archivo.close()

# archivo = open (" ejercicio.txt" , "r")
# contenido = archivo.read()
# print(contenido)
# archivo.close()

# SIGUIENTE RETO (un poquito más difícil)

# Ahora haz esto:

# 👉 Que el programa escriba 3 líneas diferentes
# y luego las lea.

# Ejemplo:

# Línea 1
# Línea 2
# Línea 3

# archivo1 = open("Calificacion.txt" , "w")
# archivo1.write("manuel saco 100 \n")
# archivo1.write("manuel saco 90 \n")
# archivo1.write("manuel saco 89 \n")
# archivo1.write("manuel saco 34 \n")
# archivo1.close()

# archivo1 = open("Calificacion.txt","r")
# contenido = archivo1.read()
# print(contenido)
# archivo1.close()


# RETO (nivel siguiente)

# Modifica tu código para que:

# 👉 En vez de read()
# 👉 Use for linea in archivo1

# y lo imprima limpio con strip()

# archivo = open("expe.txt" , "w")
# archivo.write("nata saco 34\n")
# archivo.write("nata saco 100\n")
# archivo.write("nata saco 35\n")
# archivo.write("nata saco 89\n")
# archivo.close()

# archivo = open("expe.txt" , "r")
# for linea in archivo:
#     print(linea.strip())

# archivo.close()



# TU RETO AHORA

# Modifica tu código para que:

# 👉 Imprima SOLO los números:

# 34
# 100
# 35
# 89

# archivo = open("expe.txt" , "w")
# archivo.write("nata saco 34\n")
# archivo.write("nata saco 100\n")
# archivo.write("nata saco 35\n")
# archivo.write("nata saco 89\n")
# archivo.close()

# archivo = open("expe.txt" , "r")
# for linea in archivo:
#     partes = linea.split()
#     numero = int(partes[2])
#     print(numero)

# archivo.close()


# Cuando lo hagas

# Te llevo a esto:

# 🔥 Guardar esos números en una lista
# 🔥 Sacar promedio automáticamente

# Eso ya conecta con tu proyecto anterior 💻

# archivo = open("expe.txt" , "w")
# archivo.write("nata saco 34\n")
# archivo.write("nata saco 100\n")
# archivo.write("nata saco 35\n")
# archivo.write("nata saco 89\n")
# archivo.close()

# lista = []
# archivo = open("expe.txt" , "r")
# for linea in archivo:
#     partes = linea.split()
#     numero = int(partes[2])
#     print(numero)
#     lista.append(numero)
# promedio=sum(lista)/len(lista)
# print(f"la lista es {lista} y el promedio es {promedio}")

# archivo.close()





# mini proyecto
# MINI SISTEMA — INSTRUCCIONES

while True:
    print("___MENU DE OPCIONES___")
    print("1. Agregar nota")
    print("2. Ver notas")
    print("3. Ver promedio")
    print("4. Salir")

    opcion =input("ingrese una opcion :  ")

    if opcion == "1":
        try:
            nombre = input("ingrese su nombre : ")
            nota = int(input("ingrese una nota : "))
            variable1 = nombre + "," + str(nota)
            archivo = open("nota.txt" , "a")
            archivo.write(variable1 + "\n")
            archivo.close()
            print("Nombre guardada")
            print("Nota guardado")
        except ValueError:
            print("Error : (Error: debes ingresar un números)")
    elif opcion == "2":
        try:
            archivo = open("nota.txt", "r")
            for linea in archivo:
                linea_limpia = linea.strip()
                partes = linea_limpia.split(",")
                nombre = partes[0] 
                nota = int(partes[1])
                print(f"{nombre}--{nota}")
            archivo.close()
        except FileNotFoundError:
            print("Los archivos archivo no existe ")
    elif opcion == "3":
        try:
            archivo = open("nota.txt" , "r")
            lista = []
            for linea in archivo:
                linea_limpia = linea.strip()
                partes = linea_limpia.split(",")
                if linea_limpia:
                    nota = float(partes[1])
                    lista.append(nota)
            archivo.close()
            if len(lista) > 0:
                promedio = sum(lista) / len(lista)
                print(f"el promedio es {promedio}")
            else:
                print("no hay datos")
        except FileNotFoundError:
            print("El archivo no existe ")

    elif opcion == "4":
        print("saliendo")
        break
    else:
        print("opcion invalida")










