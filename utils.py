from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os


def generate_certificate_pdf(enrollment):
# enrollment: Enrollment instance
out = f"/tmp/cert_{enrollment.id}.pdf"
c = canvas.Canvas(out, pagesize=A4)
c.setFont('Helvetica-Bold', 24)
c.drawCentredString(300, 700, 'Certificate of Completion')
c.setFont('Helvetica', 14)
text = f"This certifies that {enrollment.user.name} has completed {enrollment.course.title}."
c.drawCentredString(300, 650, text)
c.save()
return out