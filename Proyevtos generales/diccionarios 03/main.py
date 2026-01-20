#diccioanrio 
#crear y mostrar un diccionario
a={}
print(a)
a={
    "nombre":"sebas",
    "edad":18,
    "ciudad":"SJR",
    "telefono":"1234567890"
}
print(a)
#modificar un diccionario
a["edad"]=19
print(a)
#saberun elemento del diccionario
print(a["nombre"])
#eliminar un elemento del diccionario
del a["edad"]
print(a)
a.pop("nombre")#elimina el elemento que se le indique
print(a)
a.popitem()
print(a)#borra el ultimo elemento del diccionario
#agregar un elemento al diccionario
a["titulo"]="ing. en sistemas"
print(a)

a.keys()#muestra las llaves del diccionario
a.values()#muestra los valores del diccionario
a.items()#muestra los elementos del diccionario en tuplas
#print(a.keys())
#print(a.values())
#print(a.items())
for clave in a.keys():
    print(clave)
for valor in a.values():
    print(valor)
for clave,valor in a.items():
    print(clave,'-',valor)
    
    
b=[{
    "nombre":"sebas",
    "edad":18,
    "ciudad":"SJR",
    "telefono":["1234567890",["0987654321"],["1122334455"]]
    },
   {
    "nombre":"newton",
    "edad":65,
    "ciudad":"SJR",
    "telefono":["12345678888"]
    },
    {
    "nombre":"pascal",
    "edad":78,
    "ciudad":"SJR",
    "telefono":["12345555555"]
    }   
]
print()
print()
print()
print()
print("actividad")
#agregaar un diccionario a la listA
b.append({
    "nombre":"einstein",
    "edad":76,
    "ciudad":"SJR",
    "telefono":["1234432111"]
})
print(b)
print()
print()
#agregear un elemento a newton
b[1]["telefono"].append("5555555555")
print(b)
print()
print()
#borrar el ultimo elemento del arreglo
b.pop()
print(b)
print()
print()
#modifiucar la edad de sebas
b[0]["edad"]=19
print(b)
print()
print()
#mostar el segundo telefono de sebas
print(b[0]["telefono"][1])