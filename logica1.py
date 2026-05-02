# Encontrar el segundo número mayor

# Pide 5 números al usuario y muestra:

# El número mayor

# El segundo número mayor

# 🚫 No puedes usar:

# sort()

# max()

# min()

# ✅ Debes usar:

# Variables

# Condicionales

# Bucle


numero = int(input ("ingrese un numero : " ))
Mayor = numero 
segundoMAYOR = numero
for i in range(4):
    numero = int(input ("ingrese un numero : " ))
    if Mayor > Mayor:
        Mayor = segundoMAYOR
        segundoMAYOR = Mayor
    if Mayor < Mayor and Mayor > segundoMAYOR:
        segundoMAYOR = Mayor
print(f"El nuemero mayor es {Mayor} y menor {segundoMAYOR}")

    
