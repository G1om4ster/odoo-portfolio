# -*- coding: utf-8 -*-
# Copyright 2026 Giovanny Lopez <giomarin89@gmail.com>
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).

from odoo import models


class SaleOrder(models.Model):
    """Extension of sale.order to handle license automation.

    Overrides action_confirm to automatically:
    1. Create subscription (handled by sale_subscription module)
    2. Create license records for each license product line
    3. Send subscription contract for signature
    """

    _inherit = "sale.order"

    def action_confirm(self):
        """Override confirmation to trigger license automation.

        For each sale order line containing a product from
        the 'Licencias' category, creates a software.license
        record and sends the contract for signature.

        Returns:
            Result of super().action_confirm()
        """
        # Ejecuta la confirmación original de Odoo
        # Esto crea la suscripción automáticamente
        result = super().action_confirm()

        for order in self:
            # Filtra líneas con productos de categoría Licencias
            license_lines = order.order_line.filtered(
                lambda line: line.product_id.categ_id.name == "Licencias"
            )

            if not license_lines:
                continue

            # Crea un registro de licencia por cada línea
            for line in license_lines:
                self.env["software.license"].create(
                    {
                        "name": f"{line.product_id.name} - {order.name}",
                        "partner_id": order.partner_id.id,
                        "product_id": line.product_id.product_tmpl_id.id,
                        "sale_order_line_id": line.id,
                        "sale_order_id": order.id,
                        "state": "created",
                        "date_start": order.date_order.date(),
                        "user_id": order.user_id.id,
                    }
                )

            # Envía contrato para firma al cliente
            order._send_license_contract_for_signature()

        return result

    def _send_license_contract_for_signature(self):
        """Send subscription contract to customer for signature.

        Uses mail template to notify customer about
        the contract pending their signature.
        """
        template = self.env.ref(
            "custom_licenses.mail_template_license_contract",
            raise_if_not_found=False,
        )
        if template:
            template.send_mail(self.id, force_send=True)
