frappe.query_reports["Approved High-Value Purchases"] = {
    "filters": [
        {
            "fieldname": "min_amount",
            "label": __("Minimum Amount"),
            "fieldtype": "Currency",
            "default": 0,
            "reqd": 1
        }
    ]
};