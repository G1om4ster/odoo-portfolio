# -*- coding: utf-8 -*-
{
    "name": "iatsae commissions",
    "summary": "Commission tariffs and payable commissions for prescriptors.",
    "version": "19.0.1.0.0",
    "category": "Sales/Commissions",
    "author": "IATSAE Networks",
    "website": "https://iatsae.com",
    "license": "OPL-1",
    "depends": [
        "sale_management",
        "contacts",
        "iatsae_partner_referrals"
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/views.xml",
    ],
    "installable": True,
    "application": False,
}