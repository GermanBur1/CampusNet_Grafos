Crea un proyecto en python con arquitectura MVC llamado CampusNet_Grafos. debe simular una red social dirigida (CampusNet) segun estas reglas:
cada usuario es un vertice (id,nombre,rol: estudiante,profesor,egresado).
cada relacion A->B se interpreta como A sigue a B.
el grafo es dirigido, sin duplicados.
Usar lista de adyacencia (diccionario:{usuario:[seguidos]}).
Implementar BFS y DFS.
Mostrar usuarios sin seguidores, mas influyentes y mas activos.


Estructura de carpetas:
model/
view/
controller/
main.py

Dentro del proyecto:
1. model/graph.py ->clases Vertex y Graph
2. view/view.py ->impresion de resultados.
3. controller/controller.py ->logica BFS, DFS, CRUD y consultas.
4. main.py ->solo invoca al controlador

Usa nombres de variables claros y comentarios explicativos.

