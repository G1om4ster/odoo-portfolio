# -*- coding: utf-8 -*-
# Copyright 2026 Giovanny Lopez <giomarin89@gmail.com>
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).

from odoo import models, fields


class SoftwareLicense(models.Model):
    """Model representing a software license.

    Each license is linked to a sale order line containing
    a product from the 'licenses' category. Licenses are
    created automatically when a sale order is confirmed.

    States flow:
        created → active → suspended → cancelled
    """

    _name = "software.license"
    _description = "Software License"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _rec_name = "name"
    _order = "create_date desc"

    name = fields.Char(
        string="Nombre",
        required=True,
        tracking=True,
        help="Nombre descriptivo de la licencia",
    )
    partner_id = fields.Many2one(
        comodel_name="res.partner",
        string="Cliente",
        required=True,
        tracking=True,
        help="Cliente titular de la licencia",
    )
    product_id = fields.Many2one(
        comodel_name="product.template",
        string="Producto",
        required=True,
        help="Producto de tipo licencia asociado",
    )
    sale_order_line_id = fields.Many2one(
        comodel_name="sale.order.line",
        string="Línea de venta",
        help="Línea de la orden de venta que generó esta licencia",
    )
    sale_order_id = fields.Many2one(
        comodel_name="sale.order",
        string="Suscripción",
        tracking=True,
        help="Orden de venta / suscripción asociada",
    )
    state = fields.Selection(
        selection=[
            ("created", "Creada"),
            ("active", "Activa"),
            ("suspended", "Suspendida"),
            ("cancelled", "Cancelada"),
        ],
        string="Estado Licencia",
        default="created",
        required=True,
        tracking=True,
        help="Estado actual de la licencia:\n"
        "- Creada: Generada, pendiente de activación\n"
        "- Activa: En uso por el cliente\n"
        "- Suspendida: Pausada temporalmente\n"
        "- Cancelada: Terminada definitivamente",
    )
    date_start = fields.Date(
        string="Fecha Inicio",
        tracking=True,
        help="Fecha de inicio de vigencia de la licencia",
    )
    date_end = fields.Date(
        string="Fecha Fin",
        tracking=True,
        help="Fecha de vencimiento de la licencia",
    )
    user_id = fields.Many2one(
        comodel_name="res.users",
        string="Responsable",
        default=lambda self: self.env.user,
        tracking=True,
        help="Usuario responsable de gestionar esta licencia",
    )

    def action_activate(self):
        """Activate the license changing state to active."""
        self.write({"state": "active"})

    def action_suspend(self):
        """Suspend the license temporarily."""
        self.write({"state": "suspended"})

    def action_cancel(self):
        """Cancel the license permanently."""
        self.write({"state": "cancelled"})
