# Biblioteca Muchos a Muchos (Odoo 13)

Módulo de ejemplo con dos modelos relacionados N:M: `bibliotecamuchosmuchos.autor` y `bibliotecamuchosmuchos.libro`.

- Autor N — M Libro: `libro_ids` en Autor y `autor_ids` en Libro, ambos Many2many.
- Tabla intermedia en PostgreSQL: `bibliotecamuchosmuchos_autor_libro_rel` (columnas `autor_id` y `libro_id`).
- Solo vistas de lista (tree) y formulario (form).
- Grupo **Biblioteca N:M / Administrador** con permisos totales, asignado al usuario admin.
- Datos de demostración: 5 autores y 5 libros; dos libros tienen dos autores.

## Instalación
1. Copiar la carpeta `bibliotecamuchosmuchos` a una carpeta del `addons_path`.
2. Reiniciar Odoo.
3. Activar el modo desarrollador › Aplicaciones › Actualizar lista de aplicaciones.
4. Buscar «muchos» (sin el filtro «Aplicaciones») › Instalar.

## Comprobar en pgAdmin
```sql
SELECT a.name AS autor, l.name AS libro
FROM bibliotecamuchosmuchos_autor_libro_rel r
JOIN bibliotecamuchosmuchos_autor a ON a.id = r.autor_id
JOIN bibliotecamuchosmuchos_libro l ON l.id = r.libro_id
ORDER BY l.name, a.name;
```
