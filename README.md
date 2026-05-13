# ⚙️ KRAFTBOOST BACKEND

**KRAFTBOOST Backend** es la API principal que da soporte a toda la plataforma e-commerce de KRAFTBOOST.  
Está desarrollada con **Django** y **Django REST Framework**, ofreciendo una arquitectura robusta, segura y escalable para gestionar autenticación, productos, pedidos, usuarios y administración avanzada.

La API se encarga de toda la lógica de negocio, autenticación mediante JWT, gestión de roles, envío automático de emails y comunicación directa con el frontend desarrollado en Next.js.

⚠️ **Dependencia:** Este backend está diseñado para funcionar junto al frontend de KRAFTBOOST.

---

# 🚀 Funcionalidades Principales

## 🔐 Sistema de Autenticación

- Registro e inicio de sesión de usuarios.
- Autenticación mediante JWT.
- Gestión de sesiones mediante cookies seguras.
- Recuperación y reseteo de contraseña mediante email.
- Middleware de autenticación personalizado.
- Sistema de permisos y control de acceso por roles.

---

## 👤 Gestión de Usuarios

La aplicación `accounts` se encarga de toda la lógica relacionada con usuarios:

- Gestión de perfiles.
- Edición y eliminación de cuentas.
- Gestión de direcciones de envío.
- Gestión de administradores y clientes.
- Sistema de roles:
  - Usuario
  - Administrador
  - Super Administrador

---

## 🛍️ Gestión de Productos

La aplicación `products` administra:

- Catálogo de productos.
- Creación y edición de productos.
- Activación y desactivación de productos.
- Filtrado y búsqueda avanzada.
- Gestión de stock y categorías.

---

## 📦 Gestión de Pedidos

La aplicación `orders` permite:

- Crear pedidos.
- Visualizar historial de compras.
- Eliminar pedidos.

---

## ❤️ Sistema de Favoritos

La aplicación `favorites` gestiona:

- Añadir productos a favoritos.
- Eliminar favoritos.
- Visualizar productos guardados por usuario.

---

## 🛠️ Sistema de Administración

La aplicación `adminsystem` centraliza la administración global de la plataforma:

- Gestión de usuarios.
- Gestión de productos.
- Gestión de pedidos.
- Control de permisos administrativos.
- Acciones exclusivas para super administradores.

---

# ⚙️ Arquitectura y Tecnologías

## 🧩 Stack Principal

- **Django 5**
  - Framework backend principal.
  - Arquitectura robusta y escalable.

- **Django REST Framework**
  - Construcción de la API REST.
  - Uso de serializers, views y authentication classes.

- **PostgreSQL**
  - Base de datos principal del proyecto.

- **SQLite**
  - Utilizada para pruebas y desarrollo local rápido.

- **PyJWT**
  - Gestión de tokens JWT para autenticación.

- **Brevo API**
  - Servicio utilizado para el envío automático de emails.

---

# 📦 Librerías Destacadas

### `djangorestframework`
Framework REST utilizado para:

- Construcción de endpoints.
- Serialización de datos.
- Validaciones.
- Sistema de autenticación y permisos.

---

### `django-cors-headers`
Configuración CORS para permitir la comunicación segura entre frontend y backend.

---

### `psycopg2`
Driver utilizado para la conexión con PostgreSQL.

---

### `python-dotenv`
Carga y gestión de variables de entorno.

---

### `sib-api-v3-sdk`
SDK oficial de Brevo utilizado para:

- Emails de bienvenida.
- Recuperación de contraseña.
- Confirmaciones automáticas de pedidos.

---

### `pytest` y `pytest-django`
Sistema de testing utilizado para validar:

- Endpoints.
- Lógica de negocio.
- Funcionalidades críticas de autenticación y permisos.

---

# 🔒 Seguridad y Autenticación

El backend implementa distintas capas de seguridad:

- JWT Authentication.
- Cookies HTTPOnly.
- Authentication Classes personalizadas.
- Permission Classes para roles y accesos.
- Protección de rutas administrativas.
- Validación de permisos por endpoint.

---

# 🧠 Aspectos Técnicos

- Arquitectura modular basada en aplicaciones Django.
- Uso del ORM de Django para consultas optimizadas.
- Serializers reutilizables y escalables.
- Separación clara entre lógica de negocio y presentación.
- Sistema preparado para producción y despliegue cloud.
- Comunicación segura entre frontend y backend.
- API REST estructurada y mantenible.

---

# 📁 Aplicaciones del Proyecto

```bash
accounts       # Usuarios, autenticación, perfiles y direcciones
products       # Gestión de productos
orders         # Gestión de pedidos
favorites      # Productos favoritos
adminsystem    # Administración global
```

---

# 🔐 Variables de Entorno

Para ejecutar correctamente el proyecto, es necesario crear un archivo `.env` en la raíz del backend.

```env
DEBUG=True

SECRET_KEY=

LOCAL_FRONTEND_URL=
PRODUCTION_FRONTEND_URL=
PRODUCTION_URL=

BREVO_API_KEY=
EMAIL_SENDER=

JWT_SECRET_KEY_RESET_PASSWORD=
JWT_SECRET_KEY_SESSION=

DB_HOST=
DB_USER=
DB_PASSWORD=
DB_NAME=

PRODUCTION_DB_HOST=
PRODUCTION_DB_USER=
PRODUCTION_DB_PASSWORD=
PRODUCTION_DB_NAME=
```

## Variables utilizadas

- `SECRET_KEY` → Clave principal de seguridad de Django.
- `BREVO_API_KEY` → API Key de Brevo para envío de emails.
- `JWT_SECRET_KEY_RESET_PASSWORD` → Token JWT para recuperación de contraseña.
- `JWT_SECRET_KEY_SESSION` → Token JWT para autenticación de sesión.
- `DB_*` → Configuración de base de datos local.
- `PRODUCTION_DB_*` → Configuración de base de datos en producción.
- `LOCAL_FRONTEND_URL` → URL del frontend en desarrollo.
- `PRODUCTION_FRONTEND_URL` → URL del frontend en producción.

⚠️ Nunca subas el archivo `.env` al repositorio.

---

# 📁 Instalación y Ejecución

## Instalar dependencias

```bash
pip install -r requirements.txt
```

## Ejecutar migraciones

```bash
python manage.py migrate
```

## Iniciar servidor

```bash
python manage.py runserver
```

---

# 🧪 Testing

El proyecto utiliza `pytest` y `pytest-django` para testing automatizado.

## Ejecutar tests

```bash
pytest
```

---

# 📌 Objetivo del Proyecto

KRAFTBOOST Backend ha sido desarrollado como una API REST moderna y escalable orientada a e-commerce, implementando autenticación avanzada, control de roles, automatización de procesos y una arquitectura preparada para crecimiento y despliegue profesional.
