# -*- coding: utf-8 -*-
from odoo import models, fields


class ResPartner(models.Model):
    # _inherit indica que estamos EXTENDIENDO un modelo existente
    # NO creamos una tabla nueva, agregamos columna a la existente
    _inherit = "res.partner"

    customer_type = fields.Selection(
        selection=[
            ("partner", "Partner"),
            ("franchise", "Franquiciados"),
            ("referral", "Referido"),
        ],
        string="Tipo de Cliente",
        default=False,
        tracking=True,
    )
