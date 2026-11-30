# -*- coding: utf-8 -*-
from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Libro(models.Model):
    """Libro: tiene uno o varios autores (N:M)."""
    _name = 'bibliotecamuchosmuchos.libro'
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

    # Relación N:M con Autor: misma tabla intermedia, columnas al revés.
    autor_ids = fields.Many2many('bibliotecamuchosmuchos.autor',
                                 'bibliotecamuchosmuchos_autor_libro_rel',
                                 'libro_id', 'autor_id',
                                 string='Autores')

    num_autores = fields.Integer(string='N.º de autores',
                                 compute='_compute_num_autores')

    _sql_constraints = [
        ('isbn_unique', 'UNIQUE(isbn)', 'El ISBN debe ser único.'),
    ]

    @api.depends('autor_ids')
    def _compute_num_autores(self):
        for libro in self:
            libro.num_autores = len(libro.autor_ids)

    @api.constrains('paginas')
    def _check_paginas(self):
        for libro in self:
            if libro.paginas < 0:
                raise ValidationError('El número de páginas no puede ser negativo.')
