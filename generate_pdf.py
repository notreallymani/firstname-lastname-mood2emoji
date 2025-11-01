"""
Script to convert lesson_plan.md to lesson_plan.pdf
Uses reportlab to generate PDF directly.
"""

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
    from reportlab.lib.enums import TA_LEFT, TA_CENTER
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    import re
    
    # Read the markdown file
    with open('lesson_plan.md', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create PDF
    pdf = SimpleDocTemplate("lesson_plan.pdf", pagesize=A4,
                          rightMargin=72, leftMargin=72,
                          topMargin=72, bottomMargin=18)
    
    # Container for the PDF elements
    story = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='#2c3e50',
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    h1_style = ParagraphStyle(
        'CustomH1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor='#2c3e50',
        spaceAfter=12,
        spaceBefore=12
    )
    
    h2_style = ParagraphStyle(
        'CustomH2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor='#34495e',
        spaceAfter=10,
        spaceBefore=10
    )
    
    h3_style = ParagraphStyle(
        'CustomH3',
        parent=styles['Heading3'],
        fontSize=12,
        textColor='#555',
        spaceAfter=8,
        spaceBefore=8
    )
    
    normal_style = styles['Normal']
    
    # Simple markdown parser
    lines = content.split('\n')
    
    for line in lines:
        line = line.strip()
        
        if not line:
            story.append(Spacer(1, 0.2*inch))
            continue
        
        # Headers
        if line.startswith('# '):
            text = line[2:].strip()
            if 'Lesson Plan:' in text or 'Build a Mood2Emoji' in text:
                story.append(Paragraph(text, title_style))
            else:
                story.append(Paragraph(text, h1_style))
        elif line.startswith('## '):
            text = line[3:].strip()
            story.append(Paragraph(text, h1_style))
        elif line.startswith('### '):
            text = line[4:].strip()
            story.append(Paragraph(text, h2_style))
        elif line.startswith('#### '):
            text = line[5:].strip()
            story.append(Paragraph(text, h3_style))
        elif line.startswith('**') and line.endswith('**'):
            # Bold text
            text = line.replace('**', '')
            p = Paragraph(f"<b>{text}</b>", normal_style)
            story.append(p)
        elif line.startswith('- ') or line.startswith('* '):
            # Bullet points
            text = line[2:].strip()
            # Clean up markdown formatting
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'`(.*?)`', r'<font face="Courier">\1</font>', text)
            p = Paragraph(f"&bull; {text}", normal_style)
            story.append(p)
            story.append(Spacer(1, 0.1*inch))
        elif line.startswith(('1. ', '2. ', '3. ', '4. ', '5. ', '6. ', '7. ', '8. ', '9. ')):
            # Numbered list
            text = re.sub(r'^\d+\.\s*', '', line)
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            p = Paragraph(f"&bull; {text}", normal_style)
            story.append(p)
            story.append(Spacer(1, 0.1*inch))
        elif line.startswith('---'):
            story.append(Spacer(1, 0.3*inch))
        else:
            # Regular paragraph
            # Clean markdown formatting
            text = line
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'`(.*?)`', r'<font face="Courier">\1</font>', text)
            text = re.sub(r'✅', '✓', text)  # Replace checkmarks
            text = re.sub(r'⚠️', '', text)   # Remove warning emoji
            if text:
                p = Paragraph(text, normal_style)
                story.append(p)
                story.append(Spacer(1, 0.15*inch))
    
    # Build PDF
    pdf.build(story)
    print("PDF generated successfully: lesson_plan.pdf")
    
except ImportError:
    print("Required library 'reportlab' not found.")
    print("Please install it using: pip install reportlab")
    print("\nAlternatively, you can:")
    print("1. Open lesson_plan.md in a markdown viewer")
    print("2. Print to PDF (Ctrl+P, Save as PDF)")
    print("3. Or use an online converter like https://www.markdowntopdf.com/")
except Exception as e:
    print(f"Error generating PDF: {e}")
    print("\nAlternative: Open lesson_plan.md and print to PDF manually.")
