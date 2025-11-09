# CampusNet - Red Social Académica

## Descripción del Programa

CampusNet es una red social académica desarrollada en Python que utiliza estructuras de grafos para modelar las relaciones entre diferentes miembros de una comunidad educativa (estudiantes, profesores y egresados). El sistema permite gestionar usuarios, establecer relaciones de seguimiento y realizar análisis de la red social mediante algoritmos de recorrido de grafos.

## Características Técnicas

- **Arquitectura**: Modelo-Vista-Controlador (MVC)
- **Estructura de Datos**: Grafo dirigido implementado con listas de adyacencia
- **Algoritmos Implementados**:
  - BFS (Breadth-First Search)
  - DFS (Depth-First Search)
- **Análisis de Red**:
  - Identificación de usuarios sin seguidores
  - Cálculo de usuarios más influyentes
  - Detección de usuarios más activos

## Integrante del Equipo

### Germán Buriticá Quimbayo
- **Rol Principal**: Desarrollador Full Stack
- **Responsabilidades Específicas**:
  - **Lógica del Grafo**: Diseño e implementación de la estructura de datos del grafo, incluyendo las clases `Vertex` y `Graph`.
  - **Controlador**: Desarrollo del módulo controlador que gestiona la interacción entre la vista y el modelo.
  - **Vista**: Implementación de la interfaz de usuario por línea de comandos.
  - **Integración**: Conexión entre todos los componentes del sistema.
  - **Documentación**: Elaboración de manuales y guías de usuario.

## Estructura del Proyecto

```
CampusNet_Grafos/
├── controller/           # Lógica de control
│   ├── __init__.py
│   └── controller.py    # Controlador principal
├── model/               # Modelo de datos
│   ├── __init__.py
│   └── graph.py         # Clases Vertex y Graph
├── view/                # Capa de presentación
│   ├── __init__.py
│   └── view.py          # Funciones de visualización
└── main.py              # Punto de entrada
```

## Instrucciones de Ejecución

### Requisitos Previos
- Python 3.6 o superior
- Terminal o línea de comandos

### Pasos para Ejecutar

1. **Clonar el Repositorio** (si no lo has hecho):
   ```bash
   git clone https://github.com/tu-usuario/CampusNet_Grafos.git
   cd CampusNet_Grafos
   ```

2. **Ejecutar la Aplicación**:
   ```bash
   python main.py
   ```

3. **Uso del Menú Interactivo**:
   Al iniciar, verás un menú numerado. Ingresa el número de la opción deseada:
   ```
   === CAMPUSNET SOCIAL NETWORK ===
   1. Agregar Usuario
   2. Eliminar Usuario
   3. Seguir a un Usuario
   4. Dejar de Seguir
   5. Ver Detalles de Usuario
   6. Listar Todos los Usuarios
   7. Mostrar Seguidores
   8. Mostrar Usuarios Seguidos
   9. Recorrido BFS
   10. Recorrido DFS
   11. Usuarios sin Seguidores
   12. Usuarios más Influyentes
   13. Usuarios más Activos
   0. Salir
   ```

## Características Principales

- Gestión de usuarios con diferentes roles (estudiante, profesor, egresado)
- Sistema de seguimiento entre usuarios
- Algoritmos de recorrido de grafos (BFS y DFS)
- Análisis de la red social:
  - Identificación de usuarios sin seguidores
  - Cálculo de usuarios más influyentes
  - Detección de usuarios más activos

## Ejemplo de Uso

1. **Agregar un nuevo usuario**:
   ```
   Seleccione una opción: 1
   Ingrese ID de usuario: est1
   Ingrese nombre: María García
   Ingrese rol (estudiante/profesor/egresado): estudiante
   ```

2. **Establecer una relación de seguimiento**:
   ```
   Seleccione una opción: 3
   Ingrese ID del seguidor: est1
   Ingrese ID del usuario a seguir: prof1
   ```

3. **Ver usuarios influyentes**:
   ```
   Seleccione una opción: 12
   Cantidad de usuarios a mostrar (default: 3): 5
   ```

## Documentación Adicional

Para más detalles sobre el funcionamiento interno del sistema, consulta los archivos de documentación:
- `DOCS.md` - Documentación técnica detallada
- `MANUAL.md` - Guía completa de usuario

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

Desarrollado por Germán Buriticá Quimbayo - 2023


## evidencia de ejecucion

C:\Users\Sistemas\PycharmProjects\CampusNet_Grafos\.venv\Scripts\python.exe C:\Users\Sistemas\PycharmProjects\CampusNet_Grafos\main.py 
=== Welcome to CampusNet Social Network ===
Loading application...

C:\Users\Sistemas\PycharmProjects\CampusNet_Grafos\.venv\Scripts\python.exe C:\Users\Sistemas\PycharmProjects\CampusNet_Grafos\main.py 
=== Welcome to CampusNet Social Network ===
Loading application...


=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 001
Enter user name: German Buritica Quimbayo
Enter user role (estudiante/profesor/egresado): estudiante

User German Buritica Quimbayo added successfully with ID: 001

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: Angelica arango noreña
Enter user name: angelica arango noreña
Enter user role (estudiante/profesor/egresado): estudiante

User angelica arango noreña added successfully with ID: Angelica arango noreña

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 002
Enter user name: juan camilo torres
Enter user role (estudiante/profesor/egresado): estudiante

User juan camilo torres added successfully with ID: 002

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 003
Enter user name: johan steven buritica 
Enter user role (estudiante/profesor/egresado): estuainate

Error: Role must be 'estudiante', 'profesor', or 'egresado'

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 004
Enter user name: andres felipe nariño
Enter user role (estudiante/profesor/egresado): estudiante

User andres felipe nariño added successfully with ID: 004

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 005
Enter user name: maria camila gomez
Enter user role (estudiante/profesor/egresado): profesor

User maria camila gomez added successfully with ID: 005

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 006
Enter user name: Angela maria gomez
Enter user role (estudiante/profesor/egresado): egresado

User Angela maria gomez added successfully with ID: 006

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 007
Enter user name: Pedro antonio gomez
Enter user role (estudiante/profesor/egresado): egresado

User Pedro antonio gomez added successfully with ID: 007

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 008
Enter user name: juan fermin torres
Enter user role (estudiante/profesor/egresado): profesor

User juan fermin torres added successfully with ID: 008

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 009
Enter user name: marthe teresa perez
Enter user role (estudiante/profesor/egresado): profesor

User marthe teresa perez added successfully with ID: 009

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 010
Enter user name: juan felipe muñoz
Enter user role (estudiante/profesor/egresado): egresado

User juan felipe muñoz added successfully with ID: 010

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 011
Enter user name: maritza montes potrol
Enter user role (estudiante/profesor/egresado): egresado

User maritza montes potrol added successfully with ID: 011

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 012
Enter user name: fernando ancisar perez
Enter user role (estudiante/profesor/egresado): egresado

User fernando ancisar perez added successfully with ID: 012

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 013
Enter user name: matias gomez ramirez
Enter user role (estudiante/profesor/egresado): profesor

User matias gomez ramirez added successfully with ID: 013

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 1
Enter user ID: 014
Enter user name: german marin torres
Enter user role (estudiante/profesor/egresado): profesor

User german marin torres added successfully with ID: 014

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 2
Enter user ID to remove: angelica arango noreña

Error: User with ID angelica arango noreña not found

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 2
Enter user ID to remove: Angelica arango noreña

User Angelica arango noreña removed successfully

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 3
Enter number of top users to show (default: 3): 3

=== MOST ACTIVE USERS (FOLLOWING MOST USERS) ===
1. German Buritica Quimbayo - following 0 users - ID: 001
2. juan camilo torres - following 0 users - ID: 002
3. andres felipe nariño - following 0 users - ID: 004

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 3
Enter follower's user ID: 13
Enter user ID to follow: 13

Error: A user cannot follow themselves

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 4
Enter follower's user ID: 013
Enter user ID to unfollow: 014

User 013 was not following 014

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 4
Enter follower's user ID: 010
Enter user ID to unfollow: 012

User 010 was not following 012

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 3
Enter follower's user ID: 013
Enter user ID to follow: 016

Error: User 016 not found

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 5
Enter user ID to view: 014
ID: 014
Name: german marin torres
Role: Profesor
------------------------------

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 6

=== ALL USERS ===
1. German Buritica Quimbayo (Estudiante) - ID: 001
2. juan camilo torres (Estudiante) - ID: 002
3. andres felipe nariño (Estudiante) - ID: 004
4. maria camila gomez (Profesor) - ID: 005
5. Angela maria gomez (Egresado) - ID: 006
6. Pedro antonio gomez (Egresado) - ID: 007
7. juan fermin torres (Profesor) - ID: 008
8. marthe teresa perez (Profesor) - ID: 009
9. juan felipe muñoz (Egresado) - ID: 010
10. maritza montes potrol (Egresado) - ID: 011
11. fernando ancisar perez (Egresado) - ID: 012
12. matias gomez ramirez (Profesor) - ID: 013
13. german marin torres (Profesor) - ID: 014

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 7
Enter user ID to see followers: 004

User 004 has no followers.

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 7
Enter user ID to see followers: 014

User 014 has no followers.

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 3
Enter follower's user ID: 011
Enter user ID to follow: 009

User 011 is now following 009

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 9
Enter starting user ID for BFS: 008

=== BFS TRAVERSAL FROM USER 008 ===
1. 008

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 10
Enter starting user ID for DFS: 0011

Error: User 0011 not found

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 10
Enter starting user ID for DFS: 011

=== DFS TRAVERSAL FROM USER 011 ===
1. 011
2. 009

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 11

=== USERS WITHOUT FOLLOWERS ===
1. German Buritica Quimbayo (Estudiante) - ID: 001
2. juan camilo torres (Estudiante) - ID: 002
3. andres felipe nariño (Estudiante) - ID: 004
4. maria camila gomez (Profesor) - ID: 005
5. Angela maria gomez (Egresado) - ID: 006
6. Pedro antonio gomez (Egresado) - ID: 007
7. juan fermin torres (Profesor) - ID: 008
8. juan felipe muñoz (Egresado) - ID: 010
9. maritza montes potrol (Egresado) - ID: 011
10. fernando ancisar perez (Egresado) - ID: 012
11. matias gomez ramirez (Profesor) - ID: 013
12. german marin torres (Profesor) - ID: 014

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 12
Enter number of top users to show (default: 3): 4

=== MOST INFLUENTIAL USERS (MOST FOLLOWERS) ===
1. marthe teresa perez - 1 followers - ID: 009
2. German Buritica Quimbayo - 0 followers - ID: 001
3. juan camilo torres - 0 followers - ID: 002
4. andres felipe nariño - 0 followers - ID: 004

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 13
Enter number of top users to show (default: 3): 5

=== MOST ACTIVE USERS (FOLLOWING MOST USERS) ===
1. maritza montes potrol - following 1 users - ID: 011
2. German Buritica Quimbayo - following 0 users - ID: 001
3. juan camilo torres - following 0 users - ID: 002
4. andres felipe nariño - following 0 users - ID: 004
5. maria camila gomez - following 0 users - ID: 005

=== CAMPUSNET SOCIAL NETWORK ===
1. Add User
2. Remove User
3. Follow User
4. Unfollow User
5. View User Details
6. List All Users
7. Show User's Followers
8. Show Who a User Follows
9. BFS Traversal
10. DFS Traversal
11. Show Users Without Followers
12. Show Most Influential Users
13. Show Most Active Users
0. Exit
------------------------------

Enter your choice (0-13): 