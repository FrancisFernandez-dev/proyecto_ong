📘 README.md — ONG Project (Django)
🏷️ Descripción del Proyecto

Este es un sistema web desarrollado con Django para la gestión de voluntarios y eventos dentro de una ONG.
Permite registrar, editar, listar y eliminar voluntarios y eventos desde una interfaz web simple y clara.

El proyecto incluye:

CRUD de Voluntarios

CRUD de Eventos

Panel administrativo de Django

Templates organizados con HTML + Bootstrap

Base de datos SQLite lista para usar

🏗️ Estructura del Proyecto
ong_project/
│
├── manage.py
├── db.sqlite3
├── ong_project/          # Configuración principal del proyecto
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── app_voluntarios/      # Aplicación principal
│   ├── models.py         # Voluntarios y Eventos
│   ├── views.py          # Lógica de CRUD
│   ├── forms.py          # Formularios Django
│   ├── urls.py
│   ├── templates/
│   │   ├── inicio.html
│   │   ├── lista_voluntarios.html
│   │   ├── crear_voluntario.html
│   │   ├── editar_voluntario.html
│   │   ├── eliminar_voluntario.html
│   │   ├── lista_eventos.html
│   │   ├── crear_evento.html
│   │   ├── editar_evento.html
│   │   └── eliminar_evento.html
│   └── admin.py
│
└── static/ (si aplica)

🚀 Requisitos

Python 3.10+

Django 4.x o superior

Pip / Entorno virtual (recomendado)

🔧 Instalación y Ejecución
1. Crear entorno virtual
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

2. Instalar dependencias

Si no existe un requirements.txt, puedes generarlo con:

pip install django
pip freeze > requirements.txt

3. Aplicar migraciones
python manage.py migrate

4. Iniciar servidor de desarrollo
python manage.py runserver


Accede a la app en:
👉 http://127.0.0.1:8000/

🧩 Funcionalidades
✔️ Gestión de Voluntarios

Crear voluntarios

Editar información

Eliminar registros

Listado completo

✔️ Gestión de Eventos

Registrar nuevos eventos

Editar eventos existentes

Eliminar eventos

Listado de eventos

✔️ Django Admin

Disponible en:
👉 /admin/

🗂️ Modelos Principales
Voluntario

nombre

apellido

correo

teléfono

habilidades

Evento

nombre

fecha

ubicación

descripción

📄 Rutas Principales
Ruta	Descripción
/	Página de inicio
/voluntarios/	Lista de voluntarios
/voluntarios/crear/	Crear voluntario
/eventos/	Lista de eventos
/eventos/crear/	Crear evento
🎨 Frontend

Los templates usan HTML clásico con Bootstrap (o estilado simple según el proyecto).
Puedes reemplazarlos fácilmente por Tailwind o un frontend separado.

🛠️ Desarrollo
Crear superusuario
python manage.py createsuperuser

Ejecutar pruebas (si existieran)
python manage.py test

📦 Deployment

Puedo ayudarte a generar configuración para:

Docker

Railway

Render

DigitalOcean

Heroku (legacy)

Apache/Nginx + Gunicorn

Solo dímelo.

📜 Licencia

Este proyecto puede adaptarse a GNU, MIT o cualquier otra licencia según necesites.
