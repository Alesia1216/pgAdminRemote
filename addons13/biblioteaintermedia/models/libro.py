# -*- coding: utf-8 -*-
from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Libro(models.Model):
    """Libro: tiene uno o varios autores (N:M)."""
    _name = 'bibliotecaintermedia.libro'
    _description = 'Libro'
    _order = 'name'

    name = fields.Char(string='Título', required=True)
    isbn = fields.Char(string='ISBN', size=17)
    editorial = fields.Char(string='Editorial')
    anio_publicacion = fields.Integer(string='Año de publicación')
    paginas = fields.Integer(string='Páginas')
    precio = fields.Float(string='Precio (€)', digits=(6, 2))
    genero = fields.Selection([
        ('novela', 'Novela'),
        ('fantasia', 'Fantasía'),
        ('infantil', 'Infantil y juvenil'),
        ('ensayo', 'Ensayo'),
        ('poesia', 'Poesía'),
    ], string='Género', default='novela')
    sinopsis = fields.Text(string='Sinopsis')

    _sql_constraints = [
        ('isbn_unique', 'UNIQUE(isbn)', 'El ISBN debe ser único.'),
    ]

    @api.constrains('paginas')
    def _check_paginas(self):
        for libro in self:
            if libro.paginas < 0:
                raise ValidationError('El número de páginas no puede ser negativo.')
