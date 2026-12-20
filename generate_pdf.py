from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

OUT = Path(__file__).parent / 'templates' / 'redhat-support-case.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
W, H = letter
RED = colors.HexColor('#EE0000')
INK = colors.HexColor('#202020')
MUTED = colors.HexColor('#555555')
PALE = colors.HexColor('#F4F4F4')

c = canvas.Canvas(str(OUT), pagesize=letter)
c.setTitle('Red Hat Support Case Summary - Fillable Template')
c.setAuthor('Red Hat Documentation Kit')
form = c.acroForm

# Header band
c.setFillColor(RED)
c.rect(0, H-112, W, 112, stroke=0, fill=1)
c.setFillColor(colors.white)
c.setFont('Helvetica-Bold', 10)
c.drawString(42, H-38, 'SUPPORT DOCUMENTATION')
c.setFont('Helvetica-Bold', 23)
c.drawString(42, H-68, 'Red Hat Case Summary')
c.setFont('Helvetica', 9)
c.drawString(42, H-89, 'Fill in confirmed details to support a clear handoff or customer update.')
c.setFillColor(INK)


def section(y, title):
    c.setFillColor(PALE)
    c.roundRect(38, y-18, W-76, 23, 4, stroke=0, fill=1)
    c.setFillColor(INK)
    c.setFont('Helvetica-Bold', 10)
    c.drawString(48, y-10, title)


def field(name, label, x, y, width, height=22, multiline=False):
    c.setFillColor(MUTED)
    c.setFont('Helvetica-Bold', 7.5)
    c.drawString(x, y+height+4, label.upper())
    form.textfield(name=name, x=x, y=y, width=width, height=height,
                   borderStyle='solid', borderWidth=0.6,
                   borderColor=colors.HexColor('#AAAAAA'),
                   fillColor=colors.white, textColor=INK,
                   forceBorder=True, fontName='Helvetica', fontSize=9,
                   fieldFlags='multiline' if multiline else '')

# Case and environment
section(H-136, 'CASE AND ENVIRONMENT')
field('case_reference', 'Case / reference ID', 42, H-190, 168)
field('date_time_timezone', 'Date and time (include time zone)', 224, H-190, 346)
field('customer_contact', 'Customer / contact', 42, H-238, 250)
field('product_version', 'Red Hat product and version', 312, H-238, 258)
field('platform', 'Platform / deployment', 42, H-286, 250)
field('environment', 'Environment / cluster / region', 312, H-286, 258)

# Impact and symptoms
section(H-315, 'IMPACT AND SYMPTOMS')
field('business_impact', 'Business or service impact', 42, H-395, 528, 34, True)
field('observed_expected', 'Observed behavior and expected behavior', 42, H-455, 528, 43, True)

# Investigation and next action
section(H-490, 'INVESTIGATION AND NEXT ACTION')
field('steps_completed', 'Checks performed / reproduction steps', 42, H-554, 528, 43, True)
field('evidence', 'Evidence attached or still needed (sanitized)', 42, H-619, 528, 43, True)
field('next_action_owner', 'Next action, owner, and target update time', 42, H-684, 528, 43, True)

c.setStrokeColor(colors.HexColor('#DDDDDD'))
c.line(42, 43, W-42, 43)
c.setFillColor(MUTED)
c.setFont('Helvetica', 7)
c.drawString(42, 30, 'Working template - not an official Red Hat support form. Remove secrets and sensitive data before sharing.')
c.drawRightString(W-42, 30, '1 / 1')
c.save()
print(OUT)

