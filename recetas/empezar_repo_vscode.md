# Empezar un repositorio y trabajar desde VS Code

1. Crear el repositorio en github.com, con New repository. Ponerle nombre y elegir si es privado.

2. Clonarlo: en VS Code, Ctrl + Shift + P, buscar Git: Clone, pegar la dirección del repositorio y elegir la carpeta. La primera vez pide permiso para conectarse con GitHub.

3. Configurar el mail solo para este repositorio. En una terminal, parado en la carpeta del repositorio:

        git config user.name "Juan Bentancourt"
        git config user.email "mi-mail-de-la-facultad"

   Sin --global, vale solo para este repositorio. Para ver si quedó bien: git config user.email

4. Guardar y subir los cambios:

        git status
        git add .
        git commit -m "agrega entrada"
        git push

   status muestra qué cambió, add prepara los cambios, commit los guarda en el historial y push los sube a GitHub. Antes de subir, git log -1 muestra el último commit con su autor.
