def create():
    import frappe
    # create company if not exists
    if not frappe.db.exists('Company', 'Test Company'):
        frappe.get_doc({
            'doctype': 'Company',
            'company_name': 'Test Company',
            'abbr': 'TC'
        }).insert(ignore_permissions=True)
        frappe.db.commit()
    print('Company ensured')
