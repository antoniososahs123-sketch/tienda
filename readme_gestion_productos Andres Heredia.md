Andres Heredia/30.524.288

# Gestion Productos 🛒

Proyecto web desarrollado con **Django 5.2.7** y **Python 3.14** para la gestión de productos.  
Implementa un **CRUD completo** (Crear, Leer, Actualizar, Eliminar) usando vistas basadas en clases y plantillas HTML de Django.

---

## 📂 Estructura del Proyecto

```
gestion_productos/
│
├── gestion_productos/       # Configuración principal de Django
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── productos/              # Aplicación principal de gestión de productos
│   ├── migrations/
│   ├── templates/productos/
│   │   ├── producto_list.html
│   │   ├── producto_detail.html
│   │   ├── producto_form.html
│   │   └── producto_confirm_delete.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
└── db.sqlite3
```

---

## ⚙️ Requisitos

- Python 3.14
- Django 5.2.7
- pip (gestor de paquetes de Python)

---

## 🛠️ Instalación y Configuración

1. **Clonar el repositorio**

```bash
git clone <URL_DEL_REPOSITORIO>
cd gestion_productos
```

2. **Crear un entorno virtual**

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
```

3. **Instalar dependencias**

```bash
pip install Django==5.2.7
```

4. **Migrar la base de datos**

```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Crear un superusuario (opcional, para el panel de administración)**

```bash
python manage.py createsuperuser
```

---

## 🚀 Ejecutar el servidor de desarrollo

```bash
python manage.py runserver
```

Luego abre tu navegador en:

```
http://127.0.0.1:8000/productos/
```

---

## 📋 Funcionalidades del CRUD

- **Crear productos**: Añadir un nuevo producto con nombre, descripción, precio y stock.
- **Leer productos**: Listar todos los productos y ver detalles de cada uno.
- **Actualizar productos**: Editar los datos de un producto existente.
- **Eliminar productos**: Confirmar y eliminar un producto del sistema.

---

## 📌 URLs principales

| Función          | URL                          |
|-----------------|-----------------------------|
| Listar productos | `/productos/`               |
| Ver detalle      | `/productos/<id>/`          |
| Crear producto   | `/productos/crear/`         |
| Editar producto  | `/productos/<id>/editar/`  |
| Eliminar producto| `/productos/<id>/eliminar/`|

---

## 🧰 Panel de administración de Django

- URL: `/admin/`
- Permite gestionar productos, usuarios y permisos directamente desde Django Admin.

---
