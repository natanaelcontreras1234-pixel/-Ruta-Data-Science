# Los condicionales son super buenos e importantes , ya que ellas soy muy utiles
# Se escuentra el if , elif y else 
# donde if es si , elif es si no , else demas , de otro modo 
# ejercicios para prac

# 1️⃣ Edad para votar

# Pide la edad de una persona.

# Si tiene 18 años o más → mostrar que puede votar.
# edad = int(input("cual es tu edad :"))

# if edad >= 18:
#     print("puede votar")
# else:
#     print("no puede votar")

# 2️⃣ Número positivo o negativo

# Pide un número.

# Si es mayor que cero → decir "Número positivo".

# numero = int (input("ingrese un numero :"))
# if numero > 0:
#     print("numero positivo")
# else:
#     print("Es negativo")

# 3️⃣ Control de acceso

# Pide una contraseña.

# Si la contraseña es "python123" → acceso permitido.
# contrasena = str (input("ingrese la contrasena"))
# if contrasena == "python123":
#     print("correcto")
# else:
#     print("vuelva de nuevo")



# 4️⃣ Temperatura

# Pide la temperatura actual.

# Si es mayor a 30 → mostrar "Hace mucho calor".
# temperatura = int(input("cual es la tempearatura actual :"))
# if temperatura > 30 :
#     print("hace calor")
# else:
#     print("hace frio")


# 5️⃣ Par o impar

# Pide un número.

# Mostrar si es par o impar.

# (Pista: hay una operación matemática para saber eso).

# numero = int(input("ingrese un numero para saber si es par/impar"))
# if numero % 2 == 0:
#     print("es par")
# else:
#     print("es impar")

# 6️⃣ Nota del estudiante

# Pide una calificación.

# Si es 70 o más → aprobado

# Si es menor de 70 → reprobado

# nota = int(input("coloque su calificacion"))
# if nota >= 70 :
#     print("aprovado")
# else:
#     print("reprobado")



# 7️⃣ Descuento en tienda

# Pide el monto de compra.

# Si compra más de 5000 → recibe descuento

# Si no → no recibe descuento

# compra = int (input("cual es el monto de la compra"))
# if compra >= 5000:
#     print("recibe descuento")
# else:
#     print("no recibe descuento")


# 8️⃣ Mayor de dos números

# Pide dos números.

# Mostrar cuál es mayor.

# numero1 = int (input("ingrese un numero :"))
# numero2 = int (input("ingrese otro numero :"))
# if numero1 > numero2:
#     print("El numero 1 es mayor")
# else :
#     print("El numero 2 es mayor")


# 9️⃣ Sistema de calificaciones completo

# Pide una nota del 0 al 100.

# Mostrar:

# 90–100 → Excelente

# 70–89 → Aprobado

# 60–69 → Recuperación

# Menos de 60 → Reprobado

# nota = int (input("ingrese su nota : "))
# if nota >= 90 :
#     print("EXCLENTE")
# elif nota >= 70 and nota <= 89:
#     print("APROVADO")
# elif nota >= 60 and nota <= 69:
#     print("reprovado")
# else:
#     print("recuperacion ")




# cceso con usuario y contraseña

# Pedir:

# Usuario

# Contraseña

# Condiciones:

# Si ambos son correctos → acceso permitido

# Si alguno es incorrecto → acceso denegado

# usuario = "nata"
# contrasena = 1234
# usuario01 = (input("ingrese su usuario : "))
# contrasena02 = int(input("ingrese su contrasena :"))
# if usuario01 == usuario and contrasena02 == contrasena:
#     print("acceso permitido")
# else :
#     print("acceso denegado")


# 1️⃣1️⃣ Año bisiesto

# Pide un año.

# Determina si es bisiesto.

# (Este es más difícil porque usa varias condiciones juntas 👀)
# ano = int (input("introduce el ano : "))
# if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0 :
#     print (f"el {ano} es bisiesto")
# else:
#     print (F"el {ano} no es bisiesto ")
    


# 🔥 Ejercicio 12 — Calculadora simple

# Pedir:

# Número 1

# Número 2

# Operación (+, -, *, /)

# Mostrar el resultado según la operación elegida.

# numero1 = int (input("ingrese el primer numero : "))
# numero2 = int (input("ingrese el segundo numero : "))
# if numero1 + numero2 :
#     print (f"El resultado es {numero2 + numero1}")
# if numero1 - numero2 :
#     print(f"el resultado es {numero2 - numero1}")
# if numero1 * numero2 :
#     print (f"el resultado es {numero1*numero2}")
# if numero1 / numero1 :
#     print(f"el resultado es {numero1 / numero2}")



# 🔥 Ejercicio 13 — Entrada a discoteca

# Pedir:

# Edad

# Si tiene identificación (si / no)

# Condiciones:

# 👉 Puede entrar si tiene 18 o más y tiene identificación.

# print ("Entrada a discoteca")
# edad = int(input("Cual es su edad : "))
# cedula = int (input("tiene cedula marque 1 , si no tiene 2  : "))
# if edad >= 18 and cedula == 1:
#     print("Puede entrar a la discoteca")
# else:
#     print("No puedes entrar ")



# 🔥 Ejercicio 14 — Clasificador de número

# Pedir un número y decir si es:

# Positivo par

# Positivo impar

# Negativo par

# Negativo impar

# Cero

numero = int (input("ingrese un numero : "))
if numero == 0:
    print("El numero es cero")

elif numero > 0:
    if numero % 2 == 0:
        print (" El numero es postivo par")
    else:
        print("El numero es positivo impar")

else:
    if numero % 2 == 0:
        print("El numero es negativo par")
    else:
        print("El numero es nregativo impar")
