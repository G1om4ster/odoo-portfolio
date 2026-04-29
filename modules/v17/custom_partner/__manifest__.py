# -*- coding: utf-8 -*-
{
    "name": "Custom Partner",
    "version": "17.0.1.0.0",
    "category": "Contacts",
    "summary": "Adds customer type field to contacts",
    "description": """
        Extends res.partner model adding:
        - Customer Type field (Partner, Franchisee, Referral)
    """,
    "author": "Giovanny Lopez",
    "website": "https://github.com/G1om4ster",
    "license": "LGPL-3",
    "depends": ["contacts"],
    "data": [
        "security/ir.model.access.csv",
        "views/res_partner_views.xml",
    ],
    "installable": True,
    "auto_install": False,
}
