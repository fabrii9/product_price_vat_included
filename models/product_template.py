from odoo import api, fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    price_vat_included = fields.Monetary(
        string="Precio con IVA",
        compute='_compute_price_vat_included',
        currency_field='currency_id',
        store=True,
    )

    @api.depends('list_price', 'taxes_id', 'taxes_id.amount', 'taxes_id.price_include')
    def _compute_price_vat_included(self):
        for product in self:
            if product.taxes_id:
                taxes = product.taxes_id.compute_all(
                    product.list_price,
                    currency=product.currency_id,
                    quantity=1.0,
                    product=product,
                )
                product.price_vat_included = taxes['total_included']
            else:
                product.price_vat_included = product.list_price
