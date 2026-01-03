from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from datetime import date


def generate_invoice():
    file_name = "invoice.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4

    # HEADER PERUSAHAAN
    c.setFont("Helvetica-Bold", 14)
    c.drawString(2 * cm, height - 2 * cm, "Adji Komara Sandra")

    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, height - 2.7 * cm,
                 "Jl. Tabanas II No.1, Kedaung, Kec. Pamulang, Kota Tangerang Selatan")
    c.drawString(2 * cm, height - 3.2 * cm,
                 "Telp: 0888-8456-133 | Email: adjisandra23@gmail.com")

    # JUDUL INVOICE
    c.setFont("Helvetica-Bold", 16)
    c.drawRightString(width - 2 * cm, height - 2 * cm, "INVOICE")

    # INFORMASI INVOICE
    c.setFont("Helvetica", 10)
    c.drawRightString(width - 2 * cm, height - 3 * cm, "No Invoice : INV-001")
    c.drawRightString(width - 2 * cm, height - 3.6 *
                      cm, f"Tanggal   : {date.today()}")
    c.drawRightString(width - 2 * cm, height - 4.2 *
                      cm, "Jatuh Tempo: 30 Hari")

    # DATA KLIEN
    c.setFont("Helvetica-Bold", 11)
    c.drawString(2 * cm, height - 5 * cm, "Ditagihkan Kepada:")

    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, height - 5.7 * cm, "DEAR HRD")
    c.drawString(2 * cm, height - 6.2 * cm, "- Anywhere")

    # TABEL HEADER
    y_table = height - 7.5 * cm
    c.setFont("Helvetica-Bold", 10)

    c.drawString(2 * cm, y_table, "Deskripsi")
    c.drawString(10 * cm, y_table, "Qty")
    c.drawString(12 * cm, y_table, "Harga")
    c.drawString(15 * cm, y_table, "Subtotal")

    c.line(2 * cm, y_table - 0.2 * cm, width - 2 * cm, y_table - 0.2 * cm)

    # ISI TABEL
    c.setFont("Helvetica", 10)

    items = [
        ("Data Science/Analyst", 1, 5000000),
        ("Sql", 1, 150000),
        ("Excel ", 1, 50000),
        ("Python ", 1, 200000),
        ("No Sql", 1, 100000),
        ("Tableau ", 1, 100000),
        ("Power BI ", 1, 150000),
        ("Looker Studio ", 1, 50000),
    ]

    y = y_table - 1 * cm
    total = 0

    for item in items:
        desc, qty, price = item
        subtotal = qty * price
        total += subtotal

        c.drawString(2 * cm, y, desc)
        c.drawString(10 * cm, y, str(qty))
        c.drawString(12 * cm, y, f"Rp {price:,.0f}")
        c.drawString(15 * cm, y, f"Rp {subtotal:,.0f}")

        y -= 0.8 * cm

    # TOTAL
    tax = total * 0.11
    grand_total = total + tax

    y_total = y - 1 * cm
    c.line(12 * cm, y_total + 0.5 * cm, width - 2 * cm, y_total + 0.5 * cm)

    c.drawString(12 * cm, y_total, "Subtotal")
    c.drawRightString(width - 2 * cm, y_total, f"Rp {total:,.0f}")

    c.drawString(12 * cm, y_total - 0.6 * cm, "PPN 11%")
    c.drawRightString(width - 2 * cm, y_total - 0.6 * cm, f"Rp {tax:,.0f}")

    c.setFont("Helvetica-Bold", 10)
    c.drawString(12 * cm, y_total - 1.4 * cm, "TOTAL")
    c.drawRightString(width - 2 * cm, y_total - 1.4 *
                      cm, f"Rp {grand_total:,.0f}")

    # CATATAN
    c.setFont("Helvetica", 9)
    c.drawString(2 * cm, 3 * cm, "Catatan:")
    c.drawString(2 * cm, 2.5 * cm,
                 "Bersedia untuk kesempatan-kesempatan baru")
    c.drawString(2 * cm, 2 * cm, "Terima kasih atas kepercayaan Anda.")

    c.showPage()
    c.save()
    print("Invoice berhasil dibuat:", file_name)


generate_invoice()
