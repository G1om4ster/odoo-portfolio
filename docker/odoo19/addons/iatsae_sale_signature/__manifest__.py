# -*- coding: utf-8 -*-
{
    "name": "iatsae sale signature",
    "summary": "Automatic signature request flow for license products on sale confirmation.",
    "version": "19.0.1.0.0",
    "category": "Sales",
    "author": "IATSAE Networks",
    "website": "https://iatsae.com",
    "license": "OPL-1",
    "depends": [
        "sale_management",
        "sign"
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/views.xml",
    ],
    "installable": True,
    "application": False,
}