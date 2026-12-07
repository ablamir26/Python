# Escribir un programa que almacene las asignaturas de un curso (por ejemplo 
# Matemáticas, Física, Química, Historia y Lengua) en una lista, pregunte al usuario la 
# nota que ha sacado en cada asignatura, y después las muestre por pantalla con el 
# mensaje En <asignatura> has sacado <nota> donde <asignatura> es 
# cada una des las asignaturas de la lista y <nota> cada una de las correspondientes 
# notas introducidas por el usuario. 
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = []

for asignatura in asignaturas:
    nota = input(f"¿Qué nota has sacado en {asignatura}? ")
    notas.append(nota)

print ("-" * 30)
for i in range(len(asignaturas)):
    print(f"En {asignaturas[i]} has sacado {notas[i]}")

# En cada vuelta del primer bucle, el método .append() añade la nota recién 
# introducida al final de la lista, manteniendo el mismo orden que las asignaturas.
# Si no lo añadimos da un error porquw en notas, no encontraria contenido asi que su valor 
# seria cero a perpetuidad