from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter


def generate_pdf(content, filename="BRD_Report.pdf"):

    doc = SimpleDocTemplate(
        filename,
        pagesize=letter
    )

    styles = getSampleStyleSheet()
    story = []

    sections = content.split("\n")

    for section in sections:

        if section.strip() != "":
            paragraph = Paragraph(section, styles['BodyText'])
            story.append(paragraph)
            story.append(Spacer(1, 12))

    doc.build(story)

    return filename