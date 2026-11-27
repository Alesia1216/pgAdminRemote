# -*- coding: utf-8 -*-
from odoo import api, fields, models


class Editorial(models.Model):
    """Editorial: publica muchos libros (relación 1:N con Libro)."""
    _name = 'bibliotecaunoamuchos.editorial'
    _description = 'Editorial'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    ciudad = fields.Char(string='Ciudad')
    pais_id = fields.Many2one('res.country', string='País')
    telefono = fields.Char(string='Teléfono')
    email = fields.Char(string='Correo electrónico')
    web = fields.Char(string='Sitio web')

    # Lado "1" de la relación 1:N. El campo inverso es editorial_id en Libro.
    libro_ids = fields.One2many('bibliotecaunoamuchos.libro', 'editorial_id',
                                string='Libros publicados')

    # Campo calculado (no se guarda en la base de datos)
    num_libros = fields.Integer(string='N.º de libros',
                                compute='_compute_num_libros')

    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Ya existe una editorial con ese nombre.'),
    ]

    @api.depends('libro_ids')
    def _compute_num_libros(self):
        for editorial in self:
            editorial.num_libros = len(editorial.libro_ids)
