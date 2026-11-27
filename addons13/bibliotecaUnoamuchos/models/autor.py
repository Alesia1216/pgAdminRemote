# -*- coding: utf-8 -*-
from odoo import api, fields, models


class Autor(models.Model):
    """Autor: escribe muchos libros; cada libro tiene un solo autor (1:N)."""
    _name = 'bibliotecaunoamuchos.autor'
    _description = 'Autor'
    _order = 'name'

    name = fields.Char(string='Nombre completo', required=True)
    nacionalidad_id = fields.Many2one('res.country', string='Nacionalidad')
    fecha_nacimiento = fields.Date(string='Fecha de nacimiento')
    biografia = fields.Text(string='Biografía')

    # Lado "1" de la relación 1:N. El campo inverso es autor_id en Libro.
    # Un One2many no crea columna en la tabla: lee los libros cuyo autor_id es este autor.
    libro_ids = fields.One2many('bibliotecaunoamuchos.libro', 'autor_id',
                                string='-------------------')

    num_libros = fields.Integer(string='N.º de libros',
                                compute='_compute_num_libros')

    @api.depends('libro_ids')
    def _compute_num_libros(self):
        for autor in self:
            autor.num_libros = len(autor.libro_ids)
