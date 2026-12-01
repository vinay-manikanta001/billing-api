import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from app.models.invoice import  Invoice

OUTPUT_DIR = "generated_invoices"
os.makedirs(OUTPUT_DIR,exist_ok=True)

def generate_invoice_pdf(invoice :Invoice):

    file_path = os.path.join(
        OUTPUT_DIR,
        f"{invoice.invoice_number}.pdf"
    )

    pdf = canvas.Canvas(file_path,pagesize=A4)
    pdf.setFont("Helvetica-Bold",20)
    pdf.drawString(220,800,"INVOICE")

    pdf.setFont("Helvetica",11)
    pdf.drawString(50,760,f"Invoice number : {invoice.invoice_number}")
    pdf.drawString(50,740,f"Invoice Date : {invoice.invoice_date.strftime('%d-%m-%Y')}")
    pdf.drawString(50, 720, f"Due Date : {invoice.due_date.strftime('%d-%m-%Y')}")
    pdf.drawString(50, 680, f"Amount : Rs. {invoice.amount:.2f}")
    pdf.drawString(50, 660, f"GST (18%) : Rs. {invoice.tax_amount:.2f}")

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, 630, f"Total Amount: Rs. {invoice.total_amount:.2f}")

    pdf.setFont("Helvetica", 11)
    pdf.drawString(50, 610, f"Payment Status : {invoice.status}")

    pdf.save()

    return file_path


