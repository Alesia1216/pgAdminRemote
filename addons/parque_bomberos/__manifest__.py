# -*- coding: utf-8 -*-
{
    'name': "parque_bomberos",

    'summary': """
        Gestión de parques de bomberos, bomberos y camiones""",

    'description': """
        Módulo para gestionar parques, bomberos y camiones.
    """,

    'author': "My Company",
    'website': "http://www.yourcompany.com",

    'category': 'Uncategorized',
    'version': '0.1',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        #yo si le tengo que poner la seguridad porque tengo oodo19
        'views/views.xml',
        'views/templates.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],

    'application': True,
    'installable': True,
}