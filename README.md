# TICONS API

## Descripción del Proyecto

Esta API proporciona endpoints para automatizar y optimizar el proceso de fabricación de hormigón, desde la gestión de
pedidos y choferes hasta el control de la producción, entregas y generación de reportes.

## Tecnologías Utilizadas

* Django 5.1
* Django REST Framework 3.15
* Python 3.12
* PostgreSQL 17.x

## Instalación

1. Clona el repositorio: `git clone https://gitlab.azcuba.cu/python/ticons.git`
2. Crea un entorno virtual: `python -m venv venv`
3. Activa el entorno virtual: `source venv/bin/activate` (Linux) o `venv\Scripts\activate` (Windows)
4. Instala las dependencias: `pip install -r requirements.txt`
5. Configura las variables de entorno (ver la sección "Configuración de Variables de Entorno").
6. Ejecuta las migraciones: `python manage.py migrate`

## Configuración de Variables de Entorno

Para configurar la aplicación, necesitas crear un archivo `.env` en la raíz del proyecto. Este archivo contendrá las
variables de entorno necesarias para la ejecución de la aplicación.

1. **Crear el archivo `.env`:**

    * En la raíz del proyecto, crea un archivo llamado `.env`.
    * Añade las siguientes variables de entorno al archivo, reemplazando los valores de ejemplo con tus propios valores:

   ```
   DJANGO_SECRET_KEY=tu_clave_secreta_generada
   DEBUG=True
   ALLOWED_HOSTS=['*']
   ```

2. **Pasos para generar tu clave secreta:**

    * Abre tu terminal o línea de comandos.
    * Ejecuta el siguiente comando:
   ````
   python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
   ````
    * Copia la cadena de caracteres en el archivo `.env` reemplazandola por **tu_clave_secreta_generada**, incluirle
      comillas simples a ambos lados.

* **¡Importante!** Asegúrate de añadir el archivo `.env` a tu `.gitignore` para evitar que se suba al repositorio.

## Ejecutar la Aplicación

* `python manage.py runserver`

## Pruebas de API con APITestCase

Este proyecto utiliza `APITestCase` de Django REST Framework para las pruebas de API.

#### Ejecución de Pruebas

Para ejecutar las pruebas de API, utiliza el siguiente comando:

```bash
python manage.py test