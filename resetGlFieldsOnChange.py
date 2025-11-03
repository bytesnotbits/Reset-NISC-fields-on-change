# --- Possible feature update: Before clearing all the fields, notate the before and after data in the chatter ---

# This rule resets all dependent NISC fields whenever the primary Transaction Type is changed.
# This prevents stale data (e.g., a Work Order number remaining when the type is switched to "Expense")
# from being saved, ensuring data integrity for the API and users.

# The 'record' variable is the Sales Order Line that the user is editing.

# Clear all the input and output fields.
record['x_studio_work_order'] = False
record['x_studio_gl_account'] = False
record['x_studio_exchange'] = False
record['x_studio_gl_division'] = False
record['x_studio_gl_department'] = False
record['x_studio_activity_code'] = False
record['x_studio_location_transfer'] = False
