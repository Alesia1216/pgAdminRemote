# -*- coding: utf-8 -*-
from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Libro(models.Model):
    """Libro: pertenece a una editorial (N:1) y tiene un solo autor (N:1)."""
    _name = 'bibliotecaunoamuchos.libro'
    _description = 'Libro'
    _order = 'name'

    name = fields.Char(string='Título', required=True)
    isbn = fields.Char(string='ISBN', size=17)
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
    active = fields.Boolean(string='Activo', default=True)

    # Lado "N" de la relación 1:N con Editorial.
    # ondelete='restrict': no se puede borrar una editorial que tenga libros.
    editorial_id = fields.Many2one('bibliotecaunoamuchos.editorial', string='Editorial',
                                   required=True, ondelete='restrict')

    # Lado "N" de la relación 1:N con Autor: cada libro tiene UN autor.
    # ondelete='restrict': no se puede borrar un autor que tenga libros.
    autor_id = fields.Many2one('bibliotecaunoamuchos.autor', string='Autor',
                               required=True, ondelete='restrict')

    _sql_constraints = [
        ('isbn_unique', 'UNIQUE(isbn)', 'El ISBN debe ser único.'),
    ]

    @api.constrains('paginas')
    def _check_paginas(self):
        for libro in self:
            if libro.paginas < 0:
                raise ValidationError('El número de páginas no puede ser negativo.')
