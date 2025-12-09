# -*- coding: utf-8 -*-
{
    'name': "motsoft_sale",

    'summary': "Mejoras a la funcionalidad de Ventas/Pedidos",

    'description': """
Permite trabajar con los pedidos de manera más eficiente.
    * Evita poder crear pedidos en años que no sean el de trabajo.
    * Pedidos de hoy.
    * Pedidos de hoy a facturar.
    * Imprimir los pedidos de hoy.
    """,

    'author': "David Sanromá",
    'website': "",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Sales',
    'version': '17.0.0.1',

    # any module necessary for this one to work correctly
    'depends': [
        'base',
        'sale',
        'motsoft_min_date',
    ],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/sale_order.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
    ],
}
