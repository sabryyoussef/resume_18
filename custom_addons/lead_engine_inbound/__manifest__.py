# -*- coding: utf-8 -*-
{
    "name": "Lead Engine Inbound",
    "summary": "HTTP intake, validation, and synchronous qualification orchestration",
    "version": "19.0.1.1.0",
    "category": "Sales/CRM",
    "author": "Lead Engine",
    "license": "LGPL-3",
    "depends": ["lead_engine_core", "lead_engine_qualification", "lead_engine_sequence"],
    "data": [
        "views/lead_engine_source_views.xml",
    ],
    "demo": [
        "data/demo_lead_engine_mvp.xml",
        "data/demo_hosp_inbound.xml",
    ],
    "installable": True,
    "application": False,
}
