# -*- coding: utf-8 -*-
from odoo import api, fields, models
from datetime import date


class Intermedia(models.Model):
    """Tabla intermedia que relaciona autores y libros"""
    _name = 'bibliotecaintermedia.intermedia'
    _description = 'Intermedia'
    _order = 'name'

    libro_id = fields.Many2one('bibliotecaintermedia.libro', string='Libro',
                                   required=True, ondelete='restrict')
    autor_id = fields.Many2one('bibliotecaintermedia.autor', string='Autor',
                                   required=True, ondelete='restrict')

    fecha_publicacion = fields.Date(
        string = 'Fecha de Publicacion',
        default = lambda self: date.today(),
        required = True
    )

    