# -*- coding: utf-8 -*-
{
    'name': 'Biblioteca uno a muchos',
    'version': '19.0.1.0.0',
    'summary': 'Autores, libros y editoriales con relaciones uno a muchos (1:N)',
    'description': """
Biblioteca uno a muchos
=======================
Módulo de ejemplo para Odoo 13 con tres modelos relacionados:

* Editorial (1) ---- (N) Libro
* Autor     (1) ---- (N) Libro   (cada libro tiene un solo autor)

Incluye seguridad (grupo Administrador con permisos totales),
vistas de lista, formulario y búsqueda, menús y datos de demostración
(5 registros por tabla).
    """,
    'author': 'Departamento de Informática',
    'category': 'Biblioteca 1:N',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/biblioteca_security.xml',
        'security/ir.model.access.csv',
        'views/editorial_views.xml',
        'views/autor_views.xml',
        'views/libro_views.xml',
        'views/menu.xml',
    ],
    'demo': [
        'demo/biblioteca_demo.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
}
