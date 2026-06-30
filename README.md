# 🤖 ChatSIA - Sistema gestion de archivos y uso Inteligente de Chat con IA

ChatSIA es un sistema web desarrollado en **Django** que permite la comunicación entre usuarios y una inteligencia artificial integrada mediante **webhooks (n8n)**, además de gestión de documentos y chats por usuario.

---

## 🚀 Características

- 🔐 Sistema de usuarios (login obligatorio)
- 💬 Chats individuales por usuario
- 🤖 Integración con IA mediante webhook (n8n)
- 📁 Gestión, carga de documentos por usuarios
- 🧠 Respuestas automáticas de IA en tiempo real
- 🗂 Historial de conversaciones
- 🌐 Frontend con HTML, CSS y JavaScript

---

## 🏗 Arquitectura del sistema
estructura del proyecto
IA/
 ├── apps/
 │   ├── chatbot/
 │   ├── archivos/
 │   └── users/
 ├── templates/
 │   └── chatbot/
 ├── IA/
 │   ├── settings.py
 │   ├── urls.py
 │   └── wsgi.py
 ├── manage.py

---

## 🛠 Tecnologías usadas

- Python 3.14
- Django
- JavaScript (Fetch API)
- HTML / CSS
- n8n (automatización de flujos)
- Requests (HTTP client)
- SQLite (por defecto en desarrollo)

---

## 📦 Instalación del proyecto
# Clonar repositorio
git clone https://github.com/Miguelmaquera94/Practica_Laboral_Planificaion.git

# Entrar al proyecto
cd IA

# Crear entorno virtual
python -m venv venv

# Activar entorno (Windows)
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Migraciones
python manage.py migrate

# Ejecutar servidor
python manage.py runserver
```bash
