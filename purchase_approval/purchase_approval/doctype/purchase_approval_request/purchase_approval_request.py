import frappe
from frappe.model.document import Document
from frappe.utils import nowdate

class PurchaseApprovalRequest(Document):
    def validate(self):
     
        if self.status == "Approved":
            frappe.throw("Cannot edit a Purchase Approval Request after it has been approved.")

        if not self.justification:
            frappe.throw("Justification is mandatory.")

    @frappe.whitelist()
    def approve_request(self):
       
        if not frappe.user.has_role("Purchase Manager"):
            frappe.throw("Only Purchase Managers can approve requests.", frappe.PermissionError)

        self.status = "Approved"
        self.approved_by = frappe.session.user
        self.approved_date = nowdate()
        self.save(ignore_permissions=True)
        return self.status

    @frappe.whitelist()
    def get_material_request_details(self, mr_name):
        """Calculates total amount and counts items from Material Request"""
        if not mr_name:
            return {}
        
        mr = frappe.get_doc("Material Request", mr_name)
        total_amount = 0
        item_count = len(mr.items)

        for item in mr.items:
            amount = item.amount if hasattr(item, 'amount') else (item.qty * item.valuation_rate)
            total_amount += amount

        return {
            "total_amount": total_amount,
            "item_count": item_count
        }