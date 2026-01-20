print("Hello, World!")
#listas
#declarcion de la lista e imprimir 
a=[]
print(a)
a=["hola", "buenos dias"]
print(a)
print(a[0])
print(a[1])
#modificar elementos de la lista
a[0]="adios"
print(a)
#agregar elementos a la lista
a.append("buenas tardes")
print(a)
a.insert(1,"buenas noches")#insertar en una posicion especifica
print(a)
#eliminar elementos de la lista
a.pop()#elimina el ultimo elemento
print(a)
a.remove("adios")#elimina un elemento especifico
print(a)
a.clear()#elimina todos los elementos de la lista
print(a)
print()
print()

#funcines 
a=["buenos dias","nice day","bounjour","bounjour"]
print(a)
#comtr un elemento 
print(a.count("bounjour"))
#conatar todos los elementos de la lista
print(len(a))
#contar en que posicion esta un elemento
print(a.index("nice day"))
#ordenar una lista
a=[8,3,1,5,2,4,7,6]
a.sort()
print(a)