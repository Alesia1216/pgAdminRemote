# -*- coding: utf-8 -*-
from odoo import api, fields, models


class Autor(models.Model):
    """Autor: escribe muchos libros y un libro puede tener varios autores (N:M)."""
    _name = 'bibliotecamuchosmuchos.autor'
    _description = 'Autor'
    _order = 'name'

    name = fields.Char(string='Nombre completo', required=True)
    nacionalidad_id = fields.Many2one('res.country', string='Nacionalidad')
    fecha_nacimiento = fields.Date(string='Fecha de nacimiento')
    email = fields.Char(string='Correo electrónico')
    biografia = fields.Text(string='Biografía')

    # Relación N:M con Libro.
    # Argumentos: modelo relacionado, tabla intermedia,
    #             columna que apunta a ESTE modelo, columna que apunta al OTRO.
    # La misma tabla se declara en Libro con las dos columnas invertidas.
    libro_ids = fields.Many2many('bibliotecamuchosmuchos.libro',
                                 'bibliotecamuchosmuchos_autor_libro_rel',
                                 'autor_id', 'libro_id',
                                 string='Libros')

    # Campo calculado (no se guarda en la base de datos)
    num_libros = fields.Integer(string='N.º de libros',
                                compute='_compute_num_libros')

    @api.depends('libro_ids')
    def _compute_num_libros(self):
        for autor in self:
            autor.num_libros = len(autor.libro_ids)
