# Hola Mundo DevOps (Python + Docker + GitHub Actions + Render)

Aplicación web sencilla en **Python (Flask)** empaquetada con **Docker**, publicada en **Docker Hub** y desplegada automáticamente en **Render** mediante **GitHub Actions**.

## Estructura del proyecto

- `app.py`: servidor web con la ruta `/` que devuelve el mensaje de Hola Mundo.
- `requirements.txt`: dependencias de Python (`flask`).
- `Dockerfile`: instrucciones para construir la imagen de la aplicación.
- `.github/workflows/deploy.yml`: workflow de CI/CD que construye, sube y despliega cada cambio en `main`.

## Cómo funciona el flujo completo

1. **Desarrollo local:** se crea la app en Python y se define su entorno en el `Dockerfile`.
2. **Imagen en Docker Hub:** se construye la imagen (`docker build`) y se sube al repositorio público en Docker Hub (`carlosirodriguezc/hola-mundo-devops`).
3. **Automatización con GitHub Actions:** al hacer `git push` a la rama `main`, el workflow:
   - Descarga el código del repositorio.
   - Inicia sesión en Docker Hub usando los secretos configurados.
   - Construye y sube la imagen actualizada (`:latest` y `:${{ github.sha }}`).
   - Dispara el despliegue en Render.
4. **Despliegue en producción (Render):** Render descarga la nueva imagen desde Docker Hub y actualiza el servicio web público.

## Secretos en GitHub

- `DOCKERHUB_USERNAME`: nombre de usuario de Docker Hub.
- `DOCKERHUB_TOKEN`: token de acceso personal de Docker Hub.
- `RENDER_DEPLOY_HOOK_URL` (o `RENDER_API_KEY` y `RENDER_SERVICE_ID`, según el método de despliegue configurado).
