app_name = "insaat_yonetim"
app_title = "İnşaat Yönetim"
app_publisher = "Company Development Team"
app_description = "ERPNext üzerinde inşaat ve şantiye yönetimi"
app_email = "admin@example.com"
app_license = "MIT"

# Add custom fields without modifying ERPNext core files.
after_migrate = ["insaat_yonetim.setup.custom_fields.create_site_purchase_fields"]
