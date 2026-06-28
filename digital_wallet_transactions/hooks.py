app_name = "digital_wallet_transactions"
app_title = "Digital Wallet Transactions"
app_publisher = "Shan Marion Silveo"
app_description = "ERPNext application for Digital Wallet Cash In and Cash Out transactions"
app_email = "shan.silveo@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "digital_wallet_transactions",
# 		"logo": "/assets/digital_wallet_transactions/logo.png",
# 		"title": "Digital Wallet Transactions",
# 		"route": "/digital_wallet_transactions",
# 		"has_permission": "digital_wallet_transactions.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/digital_wallet_transactions/css/digital_wallet_transactions.css"
# app_include_js = "/assets/digital_wallet_transactions/js/digital_wallet_transactions.js"

# include js, css files in header of web template
# web_include_css = "/assets/digital_wallet_transactions/css/digital_wallet_transactions.css"
# web_include_js = "/assets/digital_wallet_transactions/js/digital_wallet_transactions.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "digital_wallet_transactions/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
	"Digital Wallet Provider": "public/js/digital_wallet_provider.js",
	"Digital Wallet Settings": "public/js/digital_wallet_settings.js",
	"Digital Wallet Transaction": "public/js/digital_wallet_transaction.js",
}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "digital_wallet_transactions/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "digital_wallet_transactions.utils.jinja_methods",
# 	"filters": "digital_wallet_transactions.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "digital_wallet_transactions.install.before_install"
# after_install = "digital_wallet_transactions.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "digital_wallet_transactions.uninstall.before_uninstall"
# after_uninstall = "digital_wallet_transactions.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "digital_wallet_transactions.utils.before_app_install"
# after_app_install = "digital_wallet_transactions.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "digital_wallet_transactions.utils.before_app_uninstall"
# after_app_uninstall = "digital_wallet_transactions.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "digital_wallet_transactions.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Digital Wallet Transaction": {
		"before_insert": "digital_wallet_transactions.events.digital_wallet_transaction.before_insert",
		"validate": "digital_wallet_transactions.events.digital_wallet_transaction.validate",
		"on_submit": "digital_wallet_transactions.events.digital_wallet_transaction.on_submit",
		"on_cancel": "digital_wallet_transactions.events.digital_wallet_transaction.on_cancel",
	}
}

fixtures = [
	{
		"dt": "DocType",
		"filters": [
			["module", "=", "Digital Wallet Transactions"],
		],
	}
]

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"digital_wallet_transactions.tasks.all"
# 	],
# 	"daily": [
# 		"digital_wallet_transactions.tasks.daily"
# 	],
# 	"hourly": [
# 		"digital_wallet_transactions.tasks.hourly"
# 	],
# 	"weekly": [
# 		"digital_wallet_transactions.tasks.weekly"
# 	],
# 	"monthly": [
# 		"digital_wallet_transactions.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "digital_wallet_transactions.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "digital_wallet_transactions.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "digital_wallet_transactions.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["digital_wallet_transactions.utils.before_request"]
# after_request = ["digital_wallet_transactions.utils.after_request"]

# Job Events
# ----------
# before_job = ["digital_wallet_transactions.utils.before_job"]
# after_job = ["digital_wallet_transactions.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"digital_wallet_transactions.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []
