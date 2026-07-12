# PracticaDockerMsql

# Práctica Docker Compose: Aplicación Web con MySQL

Este proyecto consiste en una aplicación web básica de "Hola Mundo" desarrollada con Python y Flask, la cual se conecta a una base de datos MySQL utilizando Docker Compose.

## Objetivo

Crear una aplicación web simple que se ejecute en un contenedor y que pueda conectarse a una base de datos MySQL ejecutada en otro contenedor mediante Docker Compose.

## Tecnologías utilizadas

* Python
* Flask
* MySQL
* Docker
* Docker Compose
* GitHub

## Estructura del proyecto

```text
PracticaDockerMySQL/
│
├── src/
│   └── app.py
│
├── Dockerfile
├── requirements.txt
├── docker-compose.yml
├── README.md
└── .gitignore
```

## Descripción de los archivos

* `src/app.py`: contiene el código fuente de la aplicación web.
* `Dockerfile`: define cómo se construye la imagen de la aplicación.
* `requirements.txt`: contiene las dependencias necesarias para ejecutar la aplicación.
* `docker-compose.yml`: define los servicios de la aplicación web y la base de datos MySQL.
* `README.md`: documentación del proyecto.

## Servicios definidos en Docker Compose

El proyecto utiliza dos servicios principales:

### Servicio de aplicación

Ejecuta la aplicación web desarrollada en Flask.

* Puerto local: `5000`
* URL de acceso: `http://localhost:5000`

### Servicio de base de datos

Ejecuta un servidor MySQL dentro de un contenedor.

Configuración utilizada:

* Base de datos: `practica_db`
* Usuario: `app_user`
* Contraseña: `app_password`
* Host interno: `db`

## Ejecución del proyecto

Para construir y ejecutar los contenedores, usar el siguiente comando:

```bash
docker compose up -d --build
```

Luego abrir en el navegador:

```text
http://localhost:5000
```

Si todo funciona correctamente, la aplicación mostrará un mensaje de "Hola Mundo" y confirmará la conexión exitosa con la base de datos MySQL.

## Verificar contenedores activos

```bash
docker compose ps
```

## Detener los contenedores

```bash
docker compose down
```

## Resultado esperado

La aplicación debe mostrar un mensaje similar a:

```text
Hola mundo desde Flask y Docker
Conexión exitosa a MySQL.
Base de datos conectada: practica_db
```

## Autor

Jean Luis
