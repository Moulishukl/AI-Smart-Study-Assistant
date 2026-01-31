from fpdf import FPDF

def export_pdf(plan):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="AI Study Plan Report", ln=True)

    for subject, hours in plan.items():
        pdf.cell(200, 10, txt=f"{subject}: {hours} hrs/day", ln=True)

    file_path = "study_plan.pdf"
    pdf.output(file_path)

    return file_path
