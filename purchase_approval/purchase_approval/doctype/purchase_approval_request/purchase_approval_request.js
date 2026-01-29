frappe.ui.form.on('Purchase Approval Request', {
    refresh: function(frm) {
        
        if (frm.doc.status === 'Approved') {
            frm.disable_form();
        }

    
        if (frm.doc.status !== 'Approved' && !frm.doc.__islocal) {
            if (frappe.user.has_role('Purchase Manager')) {
                frm.add_custom_button(__('Approve'), function() {
                    frappe.confirm('Are you sure you want to approve this request?', () => {
                        frappe.call({
                            doc: frm.doc,
                            method: 'approve_request',
                            freeze: true,
                            callback: function(r) {
                                if (!r.exc) {
                                    frm.reload_doc();
                                    frappe.msgprint(__('Request Approved Successfully'));
                                }
                            }
                        });
                    });
                }).addClass('btn-primary');
            }
        }
    },

    material_request: function(frm) {
        if (frm.doc.material_request) {
            
            frappe.call({
                doc: frm.doc,
                method: 'get_material_request_details',
                args: {
                    mr_name: frm.doc.material_request
                },
                callback: function(r) {
                    if (r.message) {
                        const total_amount = r.message.total_amount;
                        const item_count = r.message.item_count;

                        frm.set_value('total_amount', total_amount);

                       
                        if (total_amount > 100000 || item_count > 5) {
                            frm.set_value('priority', 'High');
                            frappe.msgprint(__('Priority set to High based on High Value or Item Count.'));
                        } else {
                            frm.set_value('priority', 'Low');
                        }
                    }
                }
            });
        }
    }
});