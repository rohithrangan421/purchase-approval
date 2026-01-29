import frappe
from frappe.custom.doctype.custom_role.custom_role import get_custom_role

def after_install():
    create_custom_role()
    create_dummy_data()

def create_custom_role():
    if not frappe.db.exists("Role", "Purchase Manager"):
        role = frappe.new_doc("Role")
        role.role_name = "Purchase Manager"
        role.desk_access = 1
        role.save()

def create_dummy_data():
   
    if not frappe.db.exists("Material Request", "MR-DUMMY-001"):
        
        if not frappe.db.exists("Item", "Test Item High Value"):
            item = frappe.new_doc("Item")
            item.item_code = "Test Item High Value"
            item.item_group = "All Item Groups"
            item.stock_uom = "Nos"
            item.valuation_rate = 50000
            item.save()

        mr = frappe.new_doc("Material Request")
        mr.transaction_date = frappe.utils.nowdate()
        mr.company = frappe.db.get_single_value("Global Defaults", "default_company") or frappe.get_all("Company")[0].name
        mr.append("items", {
            "item_code": "Test Item High Value",
            "qty": 3,
            "schedule_date": frappe.utils.nowdate(),
            "uom": "Nos",
            "rate": 50000
        })
        mr.insert()
        
        par = frappe.new_doc("Purchase Approval Request")
        par.requester = frappe.session.user
        par.material_request = mr.name
        par.justification = "Urgent requirement for production."
       
        par.total_amount = 150000
        par.priority = "High"
        par.save()
        frappe.db.commit()