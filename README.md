# Sistema de Gestión de Personal - FACISA

Sistema desarrollado en Flask para la Facultad de Ciencias de la Salud (FACISA), Universidad Galileo, Sede Quetzaltenango.

## Tecnologías

- Python
- Flask
- SQLAlchemy
- Flask-Migrate
- MySQL
- Bootstrap 5
- HTML
- CSS
- JavaScript

## Instalación

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate

pip install -r requirements.txt
```

Crear un archivo `.env` con las variables necesarias.

Ejecutar:

```bash
flask db upgrade
python app.py
```