# Custom Addons

Addons custom mantenidos para IATSAE Networks.

## Modulos

- `iatsae_partner_referrals`: campos y relacion de referidos en contactos.
- `iatsae_license_management`: modelo de licencias generado desde lineas de venta.
- `iatsae_sale_signature`: envio automatico de contratos de firma para productos de licencias.
- `iatsae_commissions`: tarifas de comision y comisiones por pagar.

Cada modulo debe mantener bajo acoplamiento, dependencias explicitas en `__manifest__.py`, seguridad en CSV y vistas XML versionadas.