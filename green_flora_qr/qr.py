import base64
import io

import frappe
import qrcode


def make_qr_data(payload):
    img = qrcode.make(payload)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


@frappe.whitelist()
def generate_qr(payload):
    return make_qr_data(payload)


def batch_before_save(doc, method=None):
    if not hasattr(doc, "custom_gf_qr_data"):
        return
    if not getattr(doc, "custom_gf_qr_code", None):
        doc.custom_gf_qr_code = frappe.utils.get_url("/desk/stock/batch/" + doc.name)
    doc.custom_gf_qr_data = make_qr_data(doc.custom_gf_qr_code)
    if getattr(doc, "custom_gf_sample_drawn", None) and getattr(doc, "custom_gf_sample_status", None) in (None, "", "Not Drawn"):
        doc.custom_gf_sample_status = "Drawn"
    if getattr(doc, "custom_gf_sample_drawn", None) and not getattr(doc, "custom_gf_sample_id", None):
        doc.custom_gf_sample_id = "SMP-" + doc.name
