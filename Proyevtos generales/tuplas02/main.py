#tuplas
#crear y mostar una tupla
a=()
print(a)
a=("hello","hola","hallo","hallo")
print(a)
#mostrar un elemento de la tupla
print(a[1])
#modificar una tupla
#a[0]="hi" #esto no se puede hacer
#las tuplas son inmutables
#funciones de las tuplas
#contar elementos
print(a.count("hallo"))# cuantas veces se repite este elmeneto 
#cuantos elementos tiene euna tupla 
print(len(a))
#en qeu pissicion d una tupal esta un elemento
print(a.index("hola"))