app_name = "green_flora_qr"
app_title = "Green Flora QR"
app_publisher = "GREEN FLORA"
app_description = "GREEN FLORA Batch QR generator for finished goods box label"
app_email = "info@greenflora.in"
app_license = "mit"

doc_events = {
    "Batch": {
        "before_save": "green_flora_qr.qr.batch_before_save",
    }
}
