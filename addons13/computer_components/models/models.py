# -*- coding: utf-8 -*-
from odoo import models, fields


class Computer(models.Model):
    _name = 'computer_components.computer'
    _description = 'Ordenador'

    name = fields.Char(string='Nombre')
    marca = fields.Char(string='Marca')
    fecha_compra = fields.Date(string='Fecha de compra')
    es_portatil = fields.Boolean(string='Portátil')
    horas_autonomia = fields.Integer(string='Autonomía (horas)')
    observaciones = fields.Text(string='Observaciones')
    componente_ids = fields.One2many('computer_components.component', 'ordenador_id', string='Componentes')


class Component(models.Model):
    _name = 'computer_components.component'
    _description = 'Componente'

    name = fields.Char(string='Nombre')
    tipo = fields.Selection([
        ('cpu', 'Procesador'),
        ('ram', 'Memoria RAM'),
        ('disco', 'Disco duro'),
        ('otro', 'Otro'),
    ], string='Tipo')
    capacidad_gb = fields.Integer(string='Capacidad (GB)')
    precio = fields.Float(string='Precio')
    fecha_instalacion = fields.Date(string='Fecha de instalación')
    ordenador_id = fields.Many2one('computer_components.computer', string='Ordenador')
