

Instalacion

1| Crear el enterno virtual


python -m venv venv



2| Intalar las dependencias


pip install -r requirements.txt


3| Aplicar migraciones


python manage.py migrate


4| Crear superusuario(Admin)


python manage.py createsuperuser


5| Ejecutar el server


python manage.py runserver


Accedé a [http://127.0.0.1:8000](http://127.0.0.1:8000)

---


Funcionalidades

Autenticacion
- Registro con username, email y contraseña
- Login / Logout
- Cambio de contraseña en sesión activa

Perfil de Usuario
- Ver y editar: nombre, apellido, email, avatar, biografía, fecha de nacimiento, ubicación

Articulos
- Listado con buscador (por título y subtítulo)
- Detalle completo con texto enriquecido (CKEditor)
- Crear, editar y eliminar (solo usuarios autenticados y autores)
- Mensaje "No hay páginas aún" cuando no existe contenido
- Paginación de 6 artículos por página

Mensajeria
- Enviar mensajes a cualquier usuario registrado
- Bandeja de entrada con indicador de mensajes sin leer
- Ver mensajes enviados
- Responder directamente desde el detalle
- Eliminar mensajes

