app_name = "agro_biofoundry"
app_title = "Agro Biofoundry"
app_publisher = "Pragati Dike"
app_description = "Agro Biofoundry"
app_email = "pragati.mail@hybrowlabs.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "agro_biofoundry",
# 		"logo": "/assets/agro_biofoundry/logo.png",
# 		"title": "Agro Biofoundry",
# 		"route": "/agro_biofoundry",
# 		"has_permission": "agro_biofoundry.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/agro_biofoundry/css/agro_biofoundry.css"
# app_include_js = "/assets/agro_biofoundry/js/agro_biofoundry.js"

# include js, css files in header of web template
# web_include_css = "/assets/agro_biofoundry/css/agro_biofoundry.css"
# web_include_js = "/assets/agro_biofoundry/js/agro_biofoundry.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "agro_biofoundry/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "agro_biofoundry/public/icons.svg"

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
# 	"methods": "agro_biofoundry.utils.jinja_methods",
# 	"filters": "agro_biofoundry.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "agro_biofoundry.install.before_install"
# after_install = "agro_biofoundry.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "agro_biofoundry.uninstall.before_uninstall"
# after_uninstall = "agro_biofoundry.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "agro_biofoundry.utils.before_app_install"
# after_app_install = "agro_biofoundry.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "agro_biofoundry.utils.before_app_uninstall"
# after_app_uninstall = "agro_biofoundry.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "agro_biofoundry.notifications.get_notification_config"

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

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"agro_biofoundry.tasks.all"
# 	],
# 	"daily": [
# 		"agro_biofoundry.tasks.daily"
# 	],
# 	"hourly": [
# 		"agro_biofoundry.tasks.hourly"
# 	],
# 	"weekly": [
# 		"agro_biofoundry.tasks.weekly"
# 	],
# 	"monthly": [
# 		"agro_biofoundry.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "agro_biofoundry.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "agro_biofoundry.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "agro_biofoundry.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["agro_biofoundry.utils.before_request"]
# after_request = ["agro_biofoundry.utils.after_request"]

# Job Events
# ----------
# before_job = ["agro_biofoundry.utils.before_job"]
# after_job = ["agro_biofoundry.utils.after_job"]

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
# 	"agro_biofoundry.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

