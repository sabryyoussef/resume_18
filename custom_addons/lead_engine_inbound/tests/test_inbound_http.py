# -*- coding: utf-8 -*-
"""HTTP intake tests.

Run with a db-filter that includes the test database (or a single visible DB), e.g.::

    odoo-bin ... -d lead_engine_s2_b --db-filter='^lead_engine_s2_b$' --test-enable --test-tags=/lead_engine_inbound

Without this, Odoo may serve requests without a registry (404) or reject the session DB.
"""

import json

from odoo.tests import tagged
from odoo.tests.common import HttpCase


@tagged("post_install", "-at_install")
class TestLeadEngineInboundHttp(HttpCase):
    """HTTP intake needs a RW cursor; HttpCase test mode defaults to read-only."""

    readonly_enabled = False

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Source = cls.env["lead.engine.source"].sudo()
        cls.Log = cls.env["lead.engine.intake.log"].sudo()
        cls.Lead = cls.env["crm.lead"].sudo()
        cls.Source.search([("code", "=", "HTTP_INBOUND_TEST")]).unlink()
        cls.source = cls.Source.create(
            {
                "name": "HTTP Inbound Test",
                "code": "HTTP_INBOUND_TEST",
                "channel": "api",
                "company_id": cls.env.company.id,
                "inbound_api_token": "test-secret-token-123",
            }
        )

    def test_intake_success(self):
        payload = json.dumps(
            {
                "external_ref": "http-001",
                "name": "API Lead",
                "email_from": "api@example.com",
            }
        )
        res = self.url_open(
            "/lead_engine/v1/intake",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": "Bearer test-secret-token-123",
            },
        )
        self.assertEqual(res.status_code, 200, res.text)
        data = json.loads(res.text)
        self.assertTrue(data.get("ok"))
        self.assertEqual(data["result"]["state"], "success")
        self.assertTrue(data["result"]["intake_log_id"])
        lead = self.Lead.browse(data["result"]["lead_id"])
        self.assertTrue(lead.exists())
        self.assertEqual(lead.external_ref, "http-001")

    def test_intake_rejected(self):
        payload = json.dumps({"external_ref": "bad"})
        res = self.url_open(
            "/lead_engine/v1/intake",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": "Bearer test-secret-token-123",
            },
        )
        self.assertEqual(res.status_code, 400)
        data = json.loads(res.text)
        self.assertFalse(data.get("ok"))
        self.assertEqual(data["error"]["code"], "rejected")

    def test_intake_unauthorized(self):
        res = self.url_open(
            "/lead_engine/v1/intake",
            data="{}",
            headers={"Content-Type": "application/json"},
        )
        self.assertEqual(res.status_code, 401)

    def test_intake_idempotent_same_external_ref(self):
        """Second POST with same external_ref updates the same lead (upsert); created=False."""
        body = {
            "external_ref": "idem-http",
            "name": "First",
            "email_from": "idem@example.com",
        }
        headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer test-secret-token-123",
        }
        r1 = self.url_open("/lead_engine/v1/intake", data=json.dumps(body), headers=headers)
        self.assertEqual(r1.status_code, 200)
        d1 = json.loads(r1.text)
        lid = d1["result"]["lead_id"]
        r2 = self.url_open(
            "/lead_engine/v1/intake",
            data=json.dumps(
                {
                    "external_ref": "idem-http",
                    "name": "Second name",
                    "email_from": "idem@example.com",
                }
            ),
            headers=headers,
        )
        self.assertEqual(r2.status_code, 200, r2.text)
        d2 = json.loads(r2.text)
        self.assertTrue(d2["ok"])
        self.assertFalse(d2["result"]["created"])
        self.assertEqual(d2["result"]["lead_id"], lid)
        lead = self.Lead.browse(lid)
        self.assertEqual(lead.name, "Second name")
