# -*- coding: utf-8 -*-
# Copyright 2026 Giovanny Lopez <giomarin89@gmail.com>
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).
{
    "name": "Custom Licenses",
    "version": "17.0.1.0.0",
    "category": "Sales/Subscriptions",
    "summary": "License management integrated with subscriptions",
    "description": """
        Manages software licenses linked to sale orders.
        - License model with states
        - Auto-creation on sale order confirmation
        - Contract sending via email
    """,
    "author": "Giovanny Lopez",
    "website": "https://github.com/G1om4ster",
    "license": "LGPL-3",
    "development_status": "Beta",
    "depends": [
        "sale_management",
        "product",
        "mail",
    ],
    "data": [
        "security/ir.model.access.csv",
        "data/mail_template.xml",
        "views/license_views.xml",
        "views/menu.xml",
    ],
    "installable": True,
    "auto_install": False,
}
