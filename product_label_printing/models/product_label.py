from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class ProductLabelPrinting(models.Model):
    _name = 'product.label.printing'
    _description = 'Custom Product Label Printing'
    _order = 'create_date desc'
    _check_company_auto = True

    name = fields.Char(
        string='Name',
        compute='_compute_name',
        store=True
    )

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        check_company=True
    )

    production_date = fields.Date(
        string='Production Date',
        required=True
    )

    expiration_date = fields.Date(
        string='Expiration Date',
        required=True
    )

    country_id = fields.Many2one(
        'res.country',
        string='Country of Origin',
        required=True
    )

    batch_reference = fields.Char(
        string='Batch Reference'
    )

    number_of_labels = fields.Integer(
        string='Number of Labels',
        default=1,
        required=True
    )

    barcode_value = fields.Char(
        string='Barcode',
        related='product_id.default_code',
        readonly=True
    )

    currency_id = fields.Many2one(
        'res.currency',
        related='company_id.currency_id',
        readonly=True
    )

    price_excl = fields.Monetary(
        string='Price Excluding VAT',
        compute='_compute_prices',
        currency_field='currency_id'
    )

    vat_amount = fields.Monetary(
        string='VAT Amount',
        compute='_compute_prices',
        currency_field='currency_id'
    )

    price_incl = fields.Monetary(
        string='Price Including VAT',
        compute='_compute_prices',
        currency_field='currency_id'
    )

    @api.depends(
        'product_id.name',
        'product_id.default_code',
        'batch_reference'
    )
    def _compute_name(self):
        for record in self:
            if record.product_id:
                name = record.product_id.display_name

                if record.batch_reference:
                    name += ' - ' + record.batch_reference

                record.name = name
            else:
                record.name = _('New Label')

    @api.depends(
        'product_id',
        'product_id.lst_price',
        'product_id.taxes_id',
        'product_id.taxes_id.amount',
        'company_id'
    )
    def _compute_prices(self):
        for record in self:
            record.price_excl = 0.0
            record.vat_amount = 0.0
            record.price_incl = 0.0

            if not record.product_id:
                continue

            product = record.product_id.with_company(
                record.company_id
            )

            taxes = product.taxes_id._filter_taxes_by_company(
                record.company_id
            )

            result = taxes.compute_all(
                product.lst_price,
                currency=record.currency_id,
                quantity=1.0,
                product=product
            )

            record.price_excl = result['total_excluded']
            record.price_incl = result['total_included']

            record.vat_amount = (
                record.price_incl - record.price_excl
            )

    @api.constrains('production_date', 'expiration_date')
    def _check_dates(self):
        for record in self:
            if (
                record.production_date
                and record.expiration_date
                and record.expiration_date < record.production_date
            ):
                raise ValidationError(
                    _('Expiration date cannot be before production date.')
                )

    @api.constrains('number_of_labels')
    def _check_number_of_labels(self):
        for record in self:
            if not 1 <= record.number_of_labels <= 500:
                raise ValidationError(
                    _('Number of labels must be between 1 and 500.')
                )
