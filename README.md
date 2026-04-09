# TuPrimeraPagina + [TuApellido] — Entrega Final

Proyecto Final del curso de Python en CoderHouse. Blog desarrollado con Django, patrón MVT, autenticación de usuarios y mensajería.

---

## 🗂️ Estructura del proyecto

```
BlogFinal/
├── blog/               ← App principal (posts, categorías)
├── accounts/           ← App de usuarios (login, registro, perfil)
├── mensajes/           ← App de mensajería entre usuarios
├── miblog/             ← Configuración del proyecto
├── templates/
│   ├── blog/
│   │   ├── base.html           ← Plantilla padre (herencia)
│   │   ├── home.html
│   │   ├── about.html          ← Ruta /about/
│   │   ├── lista_posts.html    ← Ruta /pages/
│   │   ├── detalle_post.html
│   │   ├── form_post.html
│   │   ├── buscar.html
│   │   ├── lista_categorias.html
│   │   ├── form_categoria.html
│   │   └── confirmar_eliminar.html
│   ├── accounts/
│   │   ├── registro.html
│   │   ├── login.html
│   │   ├── perfil.html
│   │   ├── editar_perfil.html
│   │   └── cambiar_password.html
│   └── mensajes/
│       ├── bandeja.html
│       ├── enviados.html
│       ├── leer.html
│       ├── enviar.html
│       └── confirmar_eliminar.html
├── static/
├── media/              ← NO se sube a GitHub (está en .gitignore)
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU_USUARIO/TuPrimeraPaginaApellido.git
cd TuPrimeraPaginaApellido

# 2. Crear entorno virtual
python -m venv venv

# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Aplicar migraciones
python manage.py makemigrations
python manage.py migrate

# 5. Crear superusuario
python manage.py createsuperuser

# 6. Correr el servidor
python manage.py runserver
```

Abrir en el navegador: **http://127.0.0.1:8000/**

---

## 🧭 Orden para probar las funcionalidades

### 1 — Registro e inicio de sesión
- Ir a `/accounts/registro/` → crear una cuenta
- Iniciar sesión en `/accounts/login/`

### 2 — Vista "Acerca de mí"
- Ir a `/about/` — accesible desde la navbar sin estar logueado

### 3 — Crear categoría
- Ir a `/categorias/nueva/` ← requiere login
- Crear una categoría con nombre y color

### 4 — Crear un post
- Ir a `/pages/nuevo/` ← requiere login
- Completar título, contenido, subir imagen (opcional), elegir categoría
- Cambiar estado a "Publicado" para que aparezca en home

### 5 — Ver listado de posts
- Ir a `/pages/` — filtrá por categoría con los botones de colores
- Hacé clic en "Leer más" para ver el detalle

### 6 — Buscar posts
- Ir a `/buscar/` — buscá por título o contenido

### 7 — Editar perfil
- Ir a `/accounts/perfil/` → "Editar Perfil"
- Agregar nombre, apellido, bio, avatar, fecha de nacimiento

### 8 — Mensajería
- Crear un segundo usuario en `/accounts/registro/`
- Desde el primer usuario ir a `/mensajes/enviar/`
- Elegir el segundo usuario como destinatario
- Iniciar sesión con el segundo usuario → `/mensajes/` para ver el mensaje recibido

### 9 — Panel de administración
- Ir a `/admin/` con el superusuario
- Todos los modelos están registrados: Post, Categoria, Perfil, Mensaje

---

## 📌 URLs importantes

| Sección | URL |
|---|---|
| Home | `/` |
| Acerca de mí | `/about/` |
| Posts (pages) | `/pages/` |
| Detalle post | `/pages/<id>/` |
| Crear post | `/pages/nuevo/` |
| Buscar | `/buscar/` |
| Registro | `/accounts/registro/` |
| Login | `/accounts/login/` |
| Perfil | `/accounts/perfil/` |
| Editar perfil | `/accounts/perfil/editar/` |
| Cambiar contraseña | `/accounts/perfil/password/` |
| Bandeja de mensajes | `/mensajes/` |
| Enviar mensaje | `/mensajes/enviar/` |
| Admin | `/admin/` |

---

## ✅ Requisitos cumplidos

- [x] Herencia de plantillas HTML (`base.html`)
- [x] Navbar con todos los accesos
- [x] Vista Home e inicio
- [x] Vista "Acerca de mí" en `/about/`
- [x] Posts en ruta `/pages/`
- [x] Modelo Post: 2 CharField, TextField, ImageField, DateTimeField
- [x] CRUD completo de posts
- [x] Mensaje "No hay páginas aún" cuando no hay posts
- [x] Editar/borrar requiere estar logueado
- [x] Mínimo 2 CBV (PostListView, PostDetailView, PostCreateView, PostUpdateView, PostDeleteView)
- [x] Mínimo 1 Mixin (LoginRequiredMixin en CBVs)
- [x] Mínimo 1 decorador (`@login_required` en vistas de categorías)
- [x] App `accounts`: login, logout, registro (username, email, password)
- [x] Perfil: nombre, apellido, email, avatar, bio, fecha nacimiento
- [x] Editar perfil + cambio de contraseña
- [x] App `mensajes`: enviar, recibir, leer, eliminar
- [x] Todos los modelos registrados en admin
- [x] `.gitignore` con `__pycache__`, `db.sqlite3`, `media/`
- [x] `requirements.txt` actualizado

---

*Proyecto Final — Curso Python CoderHouse*
