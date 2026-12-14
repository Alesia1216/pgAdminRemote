from odoo import models, fields, api, exceptions

class Camion(models.Model):
    _name = 'bomberos.camion'
    _description = 'bomberos.camion'

    name = fields.Char(string="Matrícula", required=True)
    tipo = fields.Selection([
        ('autobomba','autobomba'),
        ('escala','escala'),
        ('forestal','forestal'),
        ('rescate','rescate'),
    ], string="Tipo")
    plazas = fields.Integer(string="Plazas")
    capacidad_agua = fields.Integer(string="Capacidad tanque de agua litros")
    fecha_revision = fields.Date(string="Fecha de revisión")
    estado = fields.Selection([
        ('disponible','disponible'),
        ('en_servicio','en_servicio'),
        ('mantenimiento ','mantenimiento')
    ], string="Estado", default='disponible')
    parque_id = fields.Many2one('bomberos.parque', string='Parque')
    bomberos_ids = fields.One2many('bomberos.bombero', 'camion_id', string='Bomberos')
    num_bomberos = fields.Integer(string='Número de bomberos asignados' , compute='_compute_num_bomberos')
    plazas_libres = fields.Integer(string='Plazas libres' , compute='_compute_plazas_libres')
    operativo = fields.Boolean(string='Operativo', default=False, compute='_compute_operativo')

    @api.depends('bomberos_ids')
    def _compute_num_bomberos(self):
        for record in self:
            record.num_bomberos = len(record.bomberos_ids)

            
    @api.depends('plazas', 'num_bomberos')
    def _compute_plazas_libres(self):
        for record in self:
            record.plazas_libres = record.plazas - record.num_bomberos


    @api.depends('estado','num_bomberos','bomberos_ids')
    def _compute_operativo(self):
        for record in self:
            hay_conductor = any(b.categoria == 'conductor' for b in record.bomberos_ids)
            record.operativo = record.estado == 'disponible' and hay_conductor


    @api.constrains('num_bomberos', 'plazas')
    def _check_max_bomberos(self):
        for record in self:
            if record.num_bomberos > record.plazas:
                raise exceptions.ValidationError('No hay mas plazas para bomberos')
            

    @api.constrains('plazas')
    def _check_min_plazas(self):
            if self.plazas <= 0:
                raise exceptions.ValidationError('Tiene que haber mínimo una plaza')

    @api.onchange('tipo', 'plazas', 'capacidad_agua')
    def _onchange_tipo_camion(self):
        valores = {
            'autobomba': (6, 3500),
            'escala': (3, 0),
            'forestal': (4, 2500),
            'rescate': (5, 0),
        }
        if self.tipo in valores:
            self.plazas, self.capacidad_agua = valores[self.tipo]

    """
    def _onchange_tipo_camion(self):
        match self.tipo:
            case 'autobomba':
                self.plazas = 6
                self.capacidad_agua = 3500
            case 'escala':
                self.plazas = 3
                self.capacidad_agua = 0
            case 'forestal':
                self.plazas = 4
                self.capacidad_agua = 2500
            case 'rescate':
                self.plazas = 5
                self.capacidad_agua = 0
            case _:
                self.plazas = 0
                self.capacidad_agua = 0
    """

    #Botones
    def action_disponible(self):
        for camion in self:
            camion.estado = 'disponible'

    def action_mantenimiento(self):
        for camion in self:
            camion.estado = 'mantenimiento'
 
    def action_en_servicio(self):
        for camion in self:
            if not camion.operativo:
                raise UserError('El camión no está operativo: le falta conductor.')
            camion.estado = 'en_servicio'

    def action_vaciar_dotacion(self):
        for camion in self:
            camion.bomberos_ids.write({'camion_id': False})
