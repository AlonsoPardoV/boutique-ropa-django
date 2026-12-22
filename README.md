# Boutique de Ropa

Aplicación web académica desarrollada con **Python y Django** para administrar una boutique de ropa. El proyecto integra una interfaz web para la gestión de prendas y una **API REST** protegida mediante autenticación JWT.

> Proyecto colaborativo desarrollado en el contexto académico de Analista Programador en INACAP.

## Descripción

La aplicación permite gestionar un catálogo de prendas de vestir y contempla funcionalidades de autenticación para usuarios. Incluye operaciones CRUD desde la aplicación web, endpoints REST para la gestión de prendas y documentación interactiva de la API.

## Tecnologías utilizadas

- **Python**
- **Django 5.0.14**
- **Django REST Framework 3.15.2**
- **Simple JWT 5.4.0** para autenticación basada en tokens
- **drf-spectacular 0.28.0** para documentación OpenAPI y Swagger
- **MySQL / MariaDB**
- **HTML y CSS** para la interfaz web

## Funcionalidades

### Aplicación web
- Registro de usuarios.
- Inicio y cierre de sesión.
- Gestión de prendas: listar, crear, editar y eliminar.
- Gestión de sesiones de usuario almacenadas en la base de datos.

### API REST
- Endpoints para operaciones sobre prendas.
- Autenticación mediante JSON Web Tokens (JWT).
- Endpoint para obtener y renovar tokens.
- Endpoint protegido para consultar el perfil del usuario autenticado.
- Documentación interactiva con Swagger UI.

## Estructura general

```text
boutique-ropa-django/
├── boutique/
│   ├── settings.py
│   ├── urls.py
│   ├── auth_urls.py
│   ├── auth_views.py
│   └── auth_web_views.py
├── prendas/
│   ├── models.py
│   ├── views.py
│   ├── api_views.py
│   └── urls.py
├── manage.py
└── requirements.txt
```

## Requisitos previos

- Python 3.10 o superior.
- MySQL o MariaDB.
- Git.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/AlonsoPardoV/boutique-ropa-django.git
cd boutique-ropa-django
```

### 2. Crear y activar un entorno virtual

En Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

En Windows (CMD):

```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Crear la base de datos

Desde MySQL o MariaDB, crear la base de datos:

```sql
CREATE DATABASE boutique_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

La configuración de conexión se encuentra en `boutique/settings.py`. Ajusta los valores de conexión a tu entorno local antes de ejecutar el proyecto. No publiques contraseñas ni claves secretas en el repositorio.

### 5. Aplicar migraciones

```bash
python manage.py migrate
```

### 6. Crear un usuario administrador (opcional)

```bash
python manage.py createsuperuser
```

### 7. Iniciar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

## Rutas principales

| Recurso | Ruta |
|---|---|
| Inicio | `/` |
| Listado de prendas | `/prendas/` |
| Crear prenda | `/prendas/crear/` |
| Panel de administración | `/admin/` |
| Registro web | `/auth/web/registro/` |
| Inicio de sesión web | `/auth/web/login/` |
| Cierre de sesión web | `/auth/web/logout/` |

## API REST

| Recurso | Ruta | Descripción |
|---|---|---|
| Prendas | `/api/prendas/` | Endpoint de gestión de prendas |
| Obtener token | `/auth/token/` | Obtener Access y Refresh Token |
| Renovar token | `/auth/token/refresh/` | Renovar Access Token |
| Perfil | `/auth/perfil/` | Consultar perfil autenticado |
| Esquema OpenAPI | `/api/schema/` | Obtener esquema de la API |
| Swagger UI | `/api/docs/` | Documentación interactiva |

La API utiliza JWT. Para acceder a los endpoints protegidos, se debe enviar el token de acceso en el encabezado:

```http
Authorization: Bearer <access_token>
```

## Participación en el proyecto

Proyecto realizado de manera colaborativa. Mi participación se enfocó principalmente en el módulo de **autenticación web y gestión de sesiones**, incluyendo:

- Implementación del registro de usuarios.
- Desarrollo del inicio y cierre de sesión.
- Integración de la autenticación con el sistema de usuarios de Django.
- Validación de contraseñas y administración del estado de las sesiones.

El proyecto también contempla el desarrollo de la API REST y la gestión CRUD de prendas como parte del trabajo del equipo.

## Propósito académico

Este proyecto permitió aplicar conocimientos de desarrollo backend con Django, integración con bases de datos relacionales, autenticación, gestión de sesiones y construcción de servicios API REST.

---

**Estado:** Proyecto académico.  
**Repositorio:** [AlonsoPardoV/boutique-ropa-django](https://github.com/AlonsoPardoV/boutique-ropa-django)
