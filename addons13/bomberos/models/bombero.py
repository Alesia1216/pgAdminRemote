from odoo import models, fields, api, exceptions
from datetime import date

class Bombero(models.Model):
    _name = 'bomberos.bombero'
    _description = 'bomberos.bombero'

    name = fields.Char(string="Nombre y apellidos", required=True)
    dni = fields.Char(string="DNI")
    fecha_nacimiento = fields.Date(string="Fecha de nacimiento")
    edad = fields.Integer(string="Edad", compute='_compute_edad')
    categoria = fields.Selection([
        ('bombero','bombero'),
        ('conductor','conductor'),
        ('cabo','cabo'),
        ('sargento','sargento'),
    ], string="Categoría")
    fecha_ingreso = fields.Date(string="Fecha de ingreso")
    anyos_servicio = fields.Integer(string="Años de servicios", compute='_compute_anyos_servicio')
    camion_id = fields.Many2one('bomberos.camion', string='Camion')
    parque_id = fields.Many2one('bomberos.parque', string='Parque')
    foto = fields.Image(string="Foto")
    
    @api.depends('fecha_nacimiento')
    def _compute_edad(self):
        hoy = date.today()
        for record in self:
            if record.fecha_nacimiento:
                nac = record.fecha_nacimiento
                record.edad = hoy.year - nac.year - ((hoy.month, hoy.day) < (nac.month, nac.day))
            else:
                record.edad = 0

    @api.depends('fecha_ingreso')
    def _compute_anyos_servicio(self):
        hoy = date.today()
        for record in self:
            if record.fecha_ingreso:
                ingr = record.fecha_ingreso
                record.anyos_servicio = hoy.year - ingr.year - ((hoy.month, hoy.day) < (ingr.month, ingr.day))
            else:
                record.anyos_servicio = 0

    @api.constrains('edad')
    def _check_mayoria_edad(self):
        if self.edad < 18:
            raise exceptions.ValidationError('Los bomberos deben ser mayores de edad')
        