import frappe


APP_NAME = "vivira_custom"
ICONS = (
	{
		"label": "Vehicle Fuel Management",
		"workspace": "Vehicle Fuel Management",
		"link": "/app/vehicle-fuel-management",
		"logo_url": "/assets/vivira_custom/images/vehicle_fuel_management.svg",
		"icon": "fuel-pump",
		"idx": 30,
	},
	{
		"label": "Rooms Management",
		"workspace": "Rooms Management",
		"link": "/app/rooms-management",
		"logo_url": "/assets/vivira_custom/images/rooms_management.svg",
		"icon": "home",
		"idx": 31,
	},
)


def execute():
	for config in ICONS:
		ensure_workspace_sidebar(config)
		ensure_icon(config)
	frappe.cache.delete_key("desktop_icons")


def ensure_workspace_sidebar(config):
	values = {
		"title": config["workspace"],
		"module": config["workspace"],
		"app": APP_NAME,
		"header_icon": config["icon"],
		"standard": 1,
	}
	if frappe.db.exists("Workspace Sidebar", config["workspace"]):
		frappe.db.set_value("Workspace Sidebar", config["workspace"], values, update_modified=False)
		return

	frappe.get_doc({
			"doctype": "Workspace Sidebar",
			"name": config["workspace"],
			**values,
			"items": [
				{
					"label": "Home",
					"link_to": config["workspace"],
					"link_type": "Workspace",
					"type": "Link",
				}
			],
		}
	).insert(ignore_permissions=True)


def ensure_icon(config):
	values = {
		"label": config["label"],
		"app": APP_NAME,
		"icon_type": "App",
		"link_type": "External",
		"link": config["link"],
		"link_to": None,
		"icon": config["icon"],
		"logo_url": config["logo_url"],
		"hidden": 0,
		"standard": 1,
		"idx": config["idx"],
		"parent_icon": "",
		"restrict_removal": 0,
	}

	icon_name = frappe.db.exists("Desktop Icon", config["label"])
	if icon_name:
		frappe.db.set_value("Desktop Icon", icon_name, values, update_modified=False)
		return

	frappe.get_doc({"doctype": "Desktop Icon", **values}).insert(ignore_permissions=True)
