# -*- coding: utf-8 -*-
from odoo import api, fields, models


class Autor(models.Model):
    """Autor: escribe muchos libros y un libro puede tener varios autores (N:M)."""
    _name = 'bibliotecaintermedia.autor'
    _description = 'Autor'
    _order = 'name'

    name = fields.Char(string='Nombre completo', required=True)
    nacionalidad_id = fields.Many2one('res.country', string='Nacionalidad')
    fecha_nacimiento = fields.Date(string='Fecha de nacimiento')
    email = fields.Char(string='Correo electrónico')
    biografia = fields.Text(string='Biografía')

