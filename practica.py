
#calculadora

# numero1 = int (input("ingerese el primer numero "))
# numero2 = int (input("ingerese el segundo numero "))

# suma = numero1 + numero2
# resta = numero1 - numero2
# multi = numero1 * numero2
# div = numero1 / numero2

# mensaje = f""" la suma es {suma}
# la resta es {resta}
# la multiplicacion es {multi}
# la divicion es {div}
# """
# print (mensaje)



# EJERCICIO 3 (hazlo tú)

# Crea un programa que:

# Guarde tu edad en una variable
# Evalúe:
# Si es menor de 18 → "Eres menor"
# Si está entre 18 y 25 → "Estás joven 😎"
# Si es mayor de 25 → "Adulto"

# edad = 18
# if edad < 18 :
#     print ("eres menor ")
# if edad == 18 and edad < 25:
#     print ("Estás joven 😎")
# if edad > 25:
#     print ("adulto")

# EJERCICIO 4

# Haz esto tú:

# 👉 Imprime los números del 1 al 10 usando for

# for i in range (1 , 11):
#     print(i)

#     EJERCICIO 5

# Crea una función que:

# Reciba tu nombre
# Imprima: "Hola, mi nombre es ___"

# def saludar (nombre):
#     print("Hola, mi nombre es" , nombre)

# saludar ("Natanel")

# EJERCICIO 6
# Crea una lista con 3 nombres (pueden ser amigos o familiares)
# Recorre la lista con un for
# Imprime cada nombre

# lista = ["nata" , "jose" , "maria"]
# for i in lista:
#     print(i)


# EJERCICIO 7

# Crea un diccionario con:

# tu nombre
# tu edad
# tu país

# Luego imprímelos con un for

# dic = {
#     "nombre" : "nata",
#     "edad"   : 20 ,
#     "pais"   : "REPDOM"
# }

# for clave , valor in dic.items ():
#     print (clave, ":" , valor )

# EJERCICIO 8
# Crea una tupla con 3 números
# Imprime el segundo número

# tupla = (1 , 445 , 566 )
# print (tupla[1])
# 
# 
# 🎯 OBJETIVO

# Crear un programa que permita:

# Agregar contacto
# Ver contactos
# Salir



contactos = []

def agregar_contacto():
    nombre = input("Nombre: ")
    if nombre == "":
        print("Nombre inválido")
        return
    telefono = input("Teléfono: ")
    
    contacto = {
        "nombre": nombre,
        "telefono": telefono
    }
    
    contactos.append(contacto)
    print("Contacto agregado")

def ver_contactos():
    if not contactos:
        print("No hay contactos")
    else:
        for c in contactos:
            print(c["nombre"], "-", c["telefono"])

while True:
    print("\n1. Agregar contacto")
    print("2. Ver contactos")
    print("3. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        agregar_contacto()    
    elif opcion == "2":
        ver_contactos()
    elif opcion == "3":
        print("saliendo...")
        break
    else:
        print("opcion invalidad")


