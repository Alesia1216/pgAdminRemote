# bibliotecaUnoamuchos (Odoo 13)

Módulo de ejemplo con tres modelos: `bibliotecaunoamuchos.editorial`, `bibliotecaunoamuchos.autor` y `bibliotecaunoamuchos.libro`.

- Editorial 1 — N Libro (`editorial_id` / `libro_ids`)
- Autor 1 — N Libro (`autor_id` / `libro_ids`): cada libro tiene un solo autor.
- Grupo **Biblioteca 1:N / Administrador** con permisos totales, asignado al usuario admin.
- Datos de demostración: 5 editoriales, 5 autores y 5 libros (solo en bases de datos creadas con datos de demostración).

## Instalación
1. Copiar la carpeta `bibliotecaUnoamuchos` a una carpeta del `addons_path`.
2. Reiniciar Odoo.
3. Activar el modo desarrollador › Aplicaciones › Actualizar lista de aplicaciones.
4. Buscar «biblioteca» (sin el filtro «Aplicaciones») › Instalar.
