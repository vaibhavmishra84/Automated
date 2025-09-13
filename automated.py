import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle, SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(input_file, output_pdf):
    # Read data (CSV as example)
    df = pd.read_csv(input_file)

    # Create PDF
    pdf = SimpleDocTemplate(output_pdf, pagesize=letter)
    elements = []

    # Title
    styles = getSampleStyleSheet()
    title = Paragraph("Automated Report", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))

    # Summary
    summary_text = f"""
    <b>Report Summary:</b><br/>
    Total Rows: {len(df)}<br/>
    Total Columns: {len(df.columns)}<br/>
    Columns: {', '.join(df.columns)}<br/>
    """
    summary = Paragraph(summary_text, styles['Normal'])
    elements.append(summary)
    elements.append(Spacer(1, 12))

    # Convert dataframe to list for table
    data = [df.columns.tolist()] + df.values.tolist()

    # Create Table
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))

    elements.append(table)

    # Build PDF
    pdf.build(elements)
    print(f"✅ Report generated: {output_pdf}")


# Example Usage
if __name__ == "__main__":
    generate_report("sample_data.csv", "automated_report.pdf")
