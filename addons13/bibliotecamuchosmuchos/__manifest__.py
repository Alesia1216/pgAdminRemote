# -*- coding: utf-8 -*-
{
    'name': 'Biblioteca Muchos a Muchos',
    'version': '13.0.1.0.0',
    'summary': 'Ejemplo de relación Many2many: libros y autores',
    'description': """
Biblioteca Muchos a Muchos
==========================
Módulo de ejemplo para Odoo 13 con una relación N:M:

* Autor (N) ---- (M) Libro

Un libro puede tener varios autores y un autor puede escribir varios libros.
La relación se guarda en la tabla intermedia bibliotecamuchosmuchos_autor_libro_rel.

Solo incluye vistas de lista (tree) y formulario (form), menús, seguridad
y datos de demostración.
    """,
    'author': 'Departamento de Informática',
    'category': 'Biblioteca',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/bibliotecamuchosmuchos_security.xml',
        'security/ir.model.access.csv',
        'views/autor_views.xml',
        'views/libro_views.xml',
        'views/menu.xml',
    ],
    'demo': [
        'demo/bibliotecamuchosmuchos_demo.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
}
