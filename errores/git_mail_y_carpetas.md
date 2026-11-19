# Git: el mail equivocado y las carpetas que no se suben

## El commit con el mail equivocado

**Cómo se manifiesta.** Mis primeros commits aparecían en GitHub con mi
usuario personal y no con el mail de la facultad.

**Cómo lo detecté.** Revisando el autor de los commits en el historial
(`git log`).

**Qué aprendí.** Git firma cada commit con el nombre y el mail configurados en
la computadora. Para usar el mail de la facultad solo en un repositorio, se
configura dentro de ese repositorio, sin `--global`. Lo dejé en
`recetas/empezar_repo_vscode.md`.

## Las carpetas vacías no se suben

**Cómo se manifiesta.** Creé las carpetas `diario/`, `errores/`, `recetas/` y
`funciones/`, hice commit y en GitHub no aparecían.

**Por qué pasa.** Git guarda archivos, no carpetas. Una carpeta vacía no
tiene nada que guardar.

**Qué aprendí.** Las carpetas aparecen en GitHub cuando tienen al menos un
archivo adentro.
