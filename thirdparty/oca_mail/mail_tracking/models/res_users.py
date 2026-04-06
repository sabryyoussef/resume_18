# Copyright 2024 Tecnativa - David Vidal
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).
from odoo import models


class ResUsers(models.Model):
    _inherit = "res.users"

    def _init_messaging(self, store):
        res = super()._init_messaging(store)
        try:
            failed_count = self.env["mail.message"].get_failed_count()
        except Exception:
            failed_count = 0
        store.add_global_values(
            failed={
                "id": "failed",
                "model": "mail.box",
                "counter": failed_count,
            }
        )
        return res
