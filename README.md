# Reemplazo de SQLite por SQLAlchemy

En esta tarea se muestra una aplicación de línea de comandos para gestionar una biblioteca personal, modificada para usar **MariaDB** como base de datos y **SQLAlchemy** como Object-Relational Mapper (ORM).

## Características

* **Agregar Libro**: Añade nuevos libros con título, autor, género y estado de lectura.
* **Actualizar Libro**: Modifica detalles de un libro existente por su ID.
* **Eliminar Libro**: Borra un libro registrado por su ID.
* **Ver Listado**: Muestra todos los libros en la biblioteca.
* **Buscar Libros**: Permite búsquedas por título, autor o género.

## Requisitos

* **Python 3.x**
* **MariaDB Server**: Un servidor de base de datos MariaDB funcionando.
* **Dependencias de Python**: Listadas en `requirements.txt`.

## Instalación y Configuración de MariaDB

### 1. Descargar e Instalar MariaDB Server

1.  Descarga el instalador de MariaDB Server desde la [página oficial de descargas](https://mariadb.org/download/).
2.  Ejecuta el instalador. Durante el proceso:
    * Elige la instalación "Typical".
    * **Configura una contraseña para el usuario `root`** (¡recuérdala!). Puedes usar `root` para desarrollo si lo deseas.
    * Deja el puerto predeterminado (`3306`).
    * Asegúrate de marcar "Install as a service" y "Start as a service".
3.  Finaliza la instalación.

### 2. Crear la Base de Datos y Usuario en MariaDB

1.  Abre el **Símbolo del Sistema (CMD)** o **PowerShell** como **Administrador**.
2.  Conéctate a MariaDB con el usuario `root` y la contraseña que configuraste:
    ```bash
    mysql -u root -p
    ```
    (Ingresa tu contraseña cuando se te solicite).
3.  Dentro del cliente de MariaDB, ejecuta los siguientes comandos para crear la base de datos y un usuario para la aplicación (puedes adaptar `abel123` y `passwordALK`):
    ```sql
    CREATE DATABASE IF NOT EXISTS biblioteca_db;
    USE biblioteca_db;
    CREATE USER 'adel123'@'localhost' IDENTIFIED BY 'passwordALK';
    GRANT ALL PRIVILEGES ON biblioteca_db.* TO 'abel123'@'localhost';
    FLUSH PRIVILEGES;
    EXIT;
    ```
    **¡Asegúrate de que el usuario y la contraseña aquí coincidan con los que usarás en `database.py`!**

## Configuración del Proyecto Python

1.  **Clona este repositorio** (o descarga los archivos y colócalos en una carpeta `tar3`).
2.  **Abre la carpeta `tar3` en VS Code.**
3.  **Crea y activa un entorno virtual**:
    ```bash
    python -m venv venv
    .\venv\Scripts\Activate   # Para PowerShell en Windows
    # venv\Scripts\activate   # Para CMD en Windows
    ```
    (Verás `(venv)` en tu prompt si está activo).
4.  **Instala las dependencias de Python**:
    ```bash
    pip install -r requirements.txt
    ```
    Esto instalará `SQLAlchemy` y `PyMySQL`.

5.  **Configura la Cadena de Conexión en `database.py`**:
    * Abre el arhoja `database.py`.
    * En la línea `DATABASE_URL`, **asegúrate de que el usuario, contraseña y nombre de la base de datos coincidan** con los que creaste en MariaDB:
        ```python
        DATABASE_URL = "mysql+pymysql://abel123:passwordALK@localhost:3306/biblioteca_db"
        ```

## Cómo Ejecutar la Aplicación

1.  **Asegúrate de que tu servidor MariaDB esté corriendo.**
2.  **Abre tu terminal** (PowerShell) y **navega a la carpeta `tar3`** del proyecto.
3.  **Activa tu entorno virtual** si aún no lo está.
4.  **Ejecuta la aplicación**:
    ```bash
    python .\app.py
    ```
    (Si `python` no funciona, prueba con `py .\app.py`).

El programa iniciará y mostrará el menú interactivo.

## Estructura del Proyecto