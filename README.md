# resume_18

Odoo 19 upgrade workspace containing:

- `custom_addons/`: upgraded custom Lead Engine modules.
- `thirdparty/`: upgraded OCA/community dependencies used by this stack.

## Structure

- `custom_addons/lead_engine_core`
- `custom_addons/lead_engine_inbound`
- `custom_addons/lead_engine_qualification`
- `custom_addons/lead_engine_sequence`
- `custom_addons/lead_engine_dashboard`
- `custom_addons/lead_engine_campaign`
- `thirdparty/oca_automation`
- `thirdparty/oca_crm`
- `thirdparty/oca_mail`
- `thirdparty/oca_mass_mailing`

## Quick start

1. Ensure your `addons_path` includes:
   - this repo `custom_addons`
   - this repo `thirdparty` sub-repos as needed
2. Install dependencies from `requirements.txt`.
3. Update/install modules from Odoo Apps or CLI.

Example:

```bash
odoo-bin -c /path/to/odoo.conf -d <db_name> -u lead_engine_core,lead_engine_inbound,lead_engine_qualification,lead_engine_sequence,lead_engine_dashboard,lead_engine_campaign
```

## Notes

- This repository is source code only; database migration steps are handled separately.
- Keep secrets (API keys/tokens) in Odoo settings or environment variables, never in git.
