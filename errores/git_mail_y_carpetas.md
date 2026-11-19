# Git: el mail equivocado y las carpetas que no se suben

## El mail equivocado

Mis primeros commits aparecían en GitHub con mi usuario personal y no con el mail de la facultad. Lo vi revisando el autor de los commits con git log.

Git firma cada commit con el nombre y el mail que tiene configurados. Para usar el mail de la facultad solo en un repositorio, hay que configurarlo dentro de ese repositorio, sin --global. Lo dejé anotado en la receta empezar_repo_vscode.

## Las carpetas vacías

Creé las carpetas diario, errores, recetas y funciones, hice commit y en GitHub no aparecían.

Pasa porque Git guarda archivos, no carpetas. Una carpeta vacía no tiene nada que guardar, así que aparece recién cuando tiene al menos un archivo adentro.
