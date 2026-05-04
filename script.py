import math
#exo 5
x=float(input("Entrez la valeur du cote ;"))
a=math.pi * x ** 2
print("L aire du du cercle vaut : ", a)

y=float(input("Entrez une valeur ; "))
p = 2 * math.pi * y
print("Le perimetre vaut ; ", p)

#exo6
L=float(input("Entrez la longueur ; "))
l=float(input("Entrez la longueur ; "))
A = L*l
print("Aire d un rectangle ; ", A)

#exo7
h=int(input("Heure ; "))
m=int(input("Minute ; "))
s=int(input("Seconde ; "))

T=3600*h +60*m +s
print("total en secondes ;", T)
