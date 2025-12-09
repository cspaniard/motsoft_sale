# -*- coding: utf-8 -*-

import logging

from pandas.io.formats.style import properties_args

from odoo import models, fields
from odoo import api
from odoo.exceptions import UserError
from datetime import datetime
from odoo.tools import format_date
import re

_logger = logging.getLogger(__name__)


class MotsoftSaleOrder(models.Model):
    _inherit = 'sale.order'

    active = fields.Boolean(string="Activo o no", store=True, default=True)

    @api.model
    def create(self, vals):

        lowest_working_date = self.env.user.lowest_working_date
        date_order = datetime.strptime(vals["date_order"], "%Y-%m-%d %H:%M:%S").date()

        if date_order < lowest_working_date:
            proper_date = format_date(self.env, lowest_working_date)
            raise UserError(f"La fecha del pedidos es anterior a la fecha mínima permitida: {proper_date}")

        return super(MotsoftSaleOrder, self).create(vals)

    def _prepare_invoice(self):

        invoice_vals = super(MotsoftSaleOrder, self)._prepare_invoice()

        journal_id = self.partner_id.sale_journal.id

        invoice_vals.update({
            'journal_id': journal_id
        })

        return invoice_vals

    def motsoft_invoice_orders(self):
        _logger.warning("deysanka_invoice_orders - Facturar Individualmente: {0}"
                        .format(self.env.user.name))

        # mensual_tag = self.env["ir.config_parameter"].get_param("deysanka_account.tag_name_mensual", default="")
        #
        # if mensual_tag == "":
        #     raise UserError("La etiqueta de facturación mensual no se ha especificado " +
        #                     "en los parámetros del sistema.\n\n" +
        #                     "No se puede seguir adelante.")
        #
        # sale_orders = self.search([['id', 'in', self.ids], ('partner_id.category_id', 'not ilike', mensual_tag)])
        # sale_orders = self.env['sale.order'].browse(self._context.get('active_ids', []))

        sale_orders = self.search(['id', 'in', self.ids])
        sale_orders._create_invoices(grouped=True, final=True)

        return sale_orders.action_view_invoice()

    @staticmethod
    def clean_tax_name(tax_name):
        return re.sub(r" \(.*\)", "", tax_name)
