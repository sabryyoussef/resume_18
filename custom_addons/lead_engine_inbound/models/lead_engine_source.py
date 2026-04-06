# -*- coding: utf-8 -*-

from odoo import fields, models


class LeadEngineSource(models.Model):
    _inherit = "lead.engine.source"

    inbound_api_token = fields.Char(
        copy=False,
        groups="lead_engine_core.group_lead_engine_manager",
        help="Bearer token for POST /lead_engine/v1/intake. Leave empty to disable HTTP intake for this source.",
    )
