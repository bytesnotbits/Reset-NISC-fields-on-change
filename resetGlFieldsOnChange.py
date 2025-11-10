# Runs after the transaction type field is updated (set in "When updating").
# Consolidate a single audit note to the Sales Order and then clear dependent fields.

def _disp(val):
    if not val:
        return ""
    try:
        return val.display_name
    except Exception:
        return str(val)

fields_map = {
    'x_studio_work_order': 'Work Order',
    'x_studio_gl_account': 'GL Account',
    'x_studio_exchange': 'Exchange',
    'x_studio_gl_division': 'GL Division',
    'x_studio_gl_department': 'GL Department',
    'x_studio_activity_code': 'Activity Code',
    'x_studio_location_transfer': 'Location Transfer',
}

# Collect non-empty values BEFORE clearing
items = []
for f, label in fields_map.items():
    val = getattr(record, f, False)
    if val:
        items.append(f"<li><b>{label}</b>: {_disp(val)} → <i>cleared</i></li>")

# Clear the fields (single write avoids partial saves)
if fields_map:
    record.write({f: False for f in fields_map.keys()})

# Post a single consolidated note to the parent order's chatter
if items and record.order_id:
    body = (
        "<p><b>NISC reset</b>: Transaction Type changed; dependent fields were cleared on a sales order line.</p>"
        f"<ul>{''.join(items)}</ul>"
    )
    record.order_id.message_post(body=body, message_type="comment", subtype_xmlid="mail.mt_note")


# This rule resets all dependent NISC fields whenever the primary Transaction Type is changed.
# This prevents stale data (e.g., a Work Order number remaining when the type is switched to "Expense")
# from being saved, ensuring data integrity for the API and users.

# The 'record' variable is the Sales Order Line that the user is editing.

# Clear all the input and output fields.
# record['x_studio_work_order'] = False
# record['x_studio_gl_account'] = False
# record['x_studio_exchange'] = False
# record['x_studio_gl_division'] = False
# record['x_studio_gl_department'] = False
# record['x_studio_activity_code'] = False
# record['x_studio_location_transfer'] = False
