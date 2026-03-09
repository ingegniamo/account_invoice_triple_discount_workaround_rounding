# -*- coding: utf-8 -*-
import logging

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
from odoo.tools import float_round, sql
from odoo.addons.account_invoice_triple_discount import Triple
_logger = logging.getLogger(__name__)



class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'
    _sql_constraints = [
        (
            "discount1_limit",
            "CHECK (discount1 <= 101.0)",
            "Discount 1 must be lower than 100%.",
        ),
        (
            "discount2_limit",
            "CHECK (discount2 <= 101.0)",
            "Discount 2 must be lower than 100%.",
        ),
        (
            "discount3_limit",
            "CHECK (discount3 <= 101.0)",
            "Discount 3 must be lower than 100%.",
        ),
    ]
    # def init(self):
    #     super().init()
    #     if sql.constraint_definition(self.env.cr, 'account_move_line', 'account_move_line_discount1_limit'):
    #         sql.drop_constraint(self.env.cr, 'account_move_line', 'account_move_line_discount1_limit')
    #     if sql.constraint_definition(self.env.cr, 'account_move_line', 'account_move_line_discount2_limit'):
    #         sql.drop_constraint(self.env.cr, 'account_move_line', 'account_move_line_discount2_limit')
    #     if sql.constraint_definition(self.env.cr, 'account_move_line', 'account_move_line_discount3_limit'):
    #         sql.drop_constraint(self.env.cr, 'account_move_line', 'account_move_line_discount3_limit')
