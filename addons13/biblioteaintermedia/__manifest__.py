# -*- coding: utf-8 -*-
{
    'name': 'Biblioteca Intermedia',
    'version': '13.0.1.0.0',
    'summary': 'Ejemplo de relación con tabla intermedia: libros y autores',
    'description': """
Biblioteca Intermedia
==========================
Módulo de ejemplo para Odoo 13 con una relación con tabla intermedia:

* Autor (1) -- (M) Autorlibro (M) -- (1) Libro

Solo incluye vistas de lista (tree) y formulario (form), menús, seguridad
y datos de demostración.
    """,
    'author': 'Alesia Sera',
    'category': 'Biblioteca',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        #'security/bibliotecaintermedia_security.xml',
        #'security/ir.model.access.csv',
        'views/autor_views.xml',
        'views/libro_views.xml',
        'views/intermedia_views.xml',
        'views/menu.xml',
    ],
    'demo': [
        'demo/bibliotecaintermedia_demo.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
}
