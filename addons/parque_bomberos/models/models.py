# -*- coding: utf-8 -*-
from odoo import models, fields, api


class Parque(models.Model):
    _name = 'parque_bomberos.parque'
    _description = 'parque_bomberos.parque'

    name = fields.Char(string="Nombre", required=True)
    m2 = fields.Integer(string="Metros cuadrados")
    localidad = fields.Char(string="Localidad")
    direccion = fields.Char(string="Direccion")
    fechaInauguracion = fields.Date(string="Fecha de inauguracion")
    clausurado = fields.Boolean(string="Clausurado", default=False)

    bomberos_ids = fields.One2many('parque_bomberos.bombero', 'parque_id', string='Bomberos')
    camiones_ids = fields.One2many('parque_bomberos.camion', 'parque_id', string='Camiones')


class Bombero(models.Model):
    _name = 'parque_bomberos.bombero'
    _description = 'parque_bomberos.bombero'

    name = fields.Char(string="Nombre", required=True)
    edad = fields.Integer(string="Edad")
    foto = fields.Image(string="Foto")
    fecha_nacimiento = fields.Date(string="Fecha de Nacimiento")
    sexo = fields.Selection([('Hombre', 'Hombre'), ('Mujer', 'Mujer')], string="Sexo")
    veterano = fields.Boolean(string="Veterania", default=False)

    parque_id = fields.Many2one('parque_bomberos.parque', string='Parque')
    camion_id = fields.Many2one('parque_bomberos.camion', string='Camion')


class Camion(models.Model):
    _name = 'parque_bomberos.camion'
    _description = 'parque_bomberos.camion'

    name = fields.Char(string="Nombre", required=True)
    matricula = fields.Char(string="Matrícula", required=True)
    color = fields.Char(string="Color")
    capacidadLitros = fields.Integer(string="Capacidad tanque de agua litros")
    revisado = fields.Boolean(string="Revisado", default=True)
    tipo = fields.Char(string="Tipo de camion")

    parque_id = fields.Many2one('parque_bomberos.parque', string='Parque')
    bomberos_ids = fields.One2many('parque_bomberos.bombero', 'camion_id', string='Bomberos')