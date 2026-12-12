frappe.query_reports["Proje Şantiye Bütçe Raporu"] = {
    filters: [
        { fieldname: "project", label: __("Proje"), fieldtype: "Link", options: "Project" },
        { fieldname: "site", label: __("Şantiye"), fieldtype: "Link", options: "Santiye" },
        { fieldname: "from_date", label: __("Başlangıç Tarihi"), fieldtype: "Date" },
        { fieldname: "to_date", label: __("Bitiş Tarihi"), fieldtype: "Date" }
    ]
};
