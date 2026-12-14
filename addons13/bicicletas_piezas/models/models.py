# -*- coding: utf-8 -*-
from odoo import models, fields


class Bicicleta(models.Model):
    _name = 'bicicletas_piezas.bicicleta'
    _description = 'Bicicleta'

    name = fields.Char(string='Nombre')
    marca = fields.Char(string='Marca')
    fecha_compra = fields.Date(string='Fecha de compra')
    es_segunda_mano = fields.Boolean(string='Segunda mano')
    observaciones = fields.Text(string='Observaciones')
    pieza_ids = fields.One2many('bicicletas_piezas.pieza', 'bicicleta_id', string='piezas')


class Pieza(models.Model):
    _name = 'bicicletas_piezas.pieza'
    _description = 'Pieza'

    name = fields.Char(string='Nombre')
    tipo = fields.Selection([
        ('manillar', 'Manillar'),
        ('sillin', 'Sillin'),
        ('ruedas', 'Ruedas'),
        ('frenos', 'Frenos'),
        ('amortiguadores', 'Amortiguadores'),
        ('cuadro', 'Cuadro'),

    ], string='Tipo')
    comodidad = fields.Integer(string='Comodidad de 1/5')
    precio = fields.Float(string='Precio')
    bicicleta_id = fields.Many2one('bicicletas_piezas.bicicleta', string='Bicicleta')
