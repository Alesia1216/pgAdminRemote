from odoo import models, fields, api, exceptions

class Parque(models.Model):
    _name = 'bomberos.parque'
    _description = 'bomberos.parque'

    name = fields.Char(string="Nombre del parque", required=True)
    localidad = fields.Char(string="Localidad")
    telefono = fields.Char(string="Teléfono")
    max_camiones = fields.Integer(string="Número máximo de camiones que caben en el parque")
    camiones_ids = fields.One2many('bomberos.camion', 'parque_id', string='Camiones del parque')
    num_camiones = fields.Integer(string='Número de camiones del parque' , compute='_compute_num_camiones')
    total_bomberos = fields.Integer(string='Suma de los bomberos de todos sus camiones' , compute='_compute_total_bomberos')
    completo = fields.Boolean(string='¿Esta completo?', default=False , compute='_compute_completo')

    #bomberos_ids = fields.One2many('bomberos.bombero', 'parque_id', string='Bomberos')


    @api.depends('camiones_ids')
    def _compute_num_camiones(self):
        for record in self:
            record.num_camiones = len(record.camiones_ids)
            println(len(record.camiones_ids))

            
    @api.depends('camiones_ids.num_bomberos')
    def _compute_total_bomberos(self):
        for record in self:
            total = 0
            for camion in record.camiones_ids:
                total += camion.num_bomberos
            record.total_bomberos = total

            
    @api.depends('num_camiones','max_camiones')
    def _compute_completo(self):
        for record in self:
            #record.completo = record.num_camiones >= record.max_camiones
            if record.num_camiones >= record.max_camiones:
                record.completo = True
            else:
                record.completo = False

    @api.constrains('max_camiones', 'num_camiones')
    def _check_max_camiones(self):
        if self.num_camiones > self.max_camiones:
            raise exceptions.ValidationError('No caben mas camiones')
