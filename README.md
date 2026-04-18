# Sistema de Registro de Puntos de Interés (Sistemas Operativos 2)

## Descripción
Aplicación web contenerizada para la gestión de puntos de interés con base de datos geoespacial.

## Requisitos
* Docker y Docker Compose
* WSL2 (Ubuntu 24.04)

## Instrucciones de construcción y uso
1. Clonar el repositorio.
2. Crear archivo `.env` con las credenciales necesarias.
3. Ejecutar el comando para levantar el sistema:
   ```bash
   docker compose up -d --build