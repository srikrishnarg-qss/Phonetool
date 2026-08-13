app_name = "phonetool"
app_title = "PhoneTool"
app_publisher = "Your Company"
app_description = "In-house employee directory and org chart tool"
app_email = "admin@yourcompany.com"
app_license = "MIT"

# Required apps
required_apps = ["frappe", "erpnext"]

# --- Website / Portal ---

website_route_rules = [
    # Serve the Vue SPA for all /phonetool/* routes
    {"from_route": "/phonetool/<path:app_path>", "to_route": "phonetool"},
    {"from_route": "/phonetool", "to_route": "phonetool"},
]

# --- Doc Events ---
# Auto-create and sync Phonetool Profile when Employee records change

doc_events = {
    "Employee": {
        "after_insert": "phonetool.phonetool.utils.create_phonetool_profile",
        "on_update": "phonetool.phonetool.utils.sync_phonetool_profile",
    }
}

# --- Scheduler Events ---

scheduler_events = {
    "daily": [
        "phonetool.phonetool.utils.send_celebration_notifications"
    ]
}

# --- Fixtures ---
# Export custom fields, property setters, etc. for portability

fixtures = []

# --- Jinja ---

# jinja = {
#     "methods": [],
#     "filters": [],
# }

# --- Permissions ---
# Define default permission rules for custom DocTypes

# has_permission = {
#     "Phonetool Profile": "phonetool.phonetool.permissions.has_phonetool_profile_permission",
# }

# --- Override Whitelisted Methods ---

# override_whitelisted_methods = {}

# --- Build Assets ---

app_include_css = []
app_include_js = []
