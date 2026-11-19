# Empezar un repositorio y trabajar con él desde VS Code

## 1. Crear el repositorio

En github.com: **New repository**, ponerle nombre (por ejemplo
`bitacora-bentancourt`) y elegir si es privado.

## 2. Clonarlo en la computadora

En VS Code: `Ctrl + Shift + P` → **Git: Clone** → pegar la dirección del
repositorio → elegir la carpeta donde guardarlo. La primera vez, VS Code pide
permiso para conectarse con GitHub.

## 3. Configurar el mail solo para este repositorio

En una terminal, dentro de la carpeta del repositorio:

```bash
git config user.name "Juan Bentancourt"
git config user.email "mi-mail-de-la-facultad"
```

Sin `--global`, el cambio vale solo para este repositorio. Para verificar:

```bash
git config user.email
```

## 4. Guardar y subir cambios

```bash
git status                      # qué cambió
git add .                       # preparar los cambios
git commit -m "agrega entrada"  # guardarlos en el historial
git push                        # subirlos a GitHub
```

Antes de subir, `git log -1` muestra el último commit con su autor y fecha.
