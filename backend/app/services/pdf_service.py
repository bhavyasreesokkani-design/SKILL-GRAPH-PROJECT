import io
import logging
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

logger = logging.getLogger("skillgraph.pdf_service")

def generate_one_page_pdf(data: dict) -> io.BytesIO:
    """
    Generates a professional 1-page PDF resume using ReportLab.
    Strict margin and spacing budgets to ensure single page output.
    """
    buffer = io.BytesIO()
    
    # 0.5 inch (36 pt) side margins, 0.35 inch (25 pt) top/bottom margins
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=25,
        bottomMargin=25
    )
    
    styles = getSampleStyleSheet()
    
    # Define custom typography styles
    style_name = ParagraphStyle(
        'ResumeName',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=20,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#0f172a')
    )
    
    style_contact = ParagraphStyle(
        'ResumeContact',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#475569')
    )
    
    style_heading = ParagraphStyle(
        'ResumeSectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=colors.HexColor('#1e40af'),
        spaceAfter=2,
        spaceBefore=4
    )
    
    style_body = ParagraphStyle(
        'ResumeBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#1e293b')
    )
    
    style_bold = ParagraphStyle(
        'ResumeBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#0f172a')
    )

    story = []
    
    # 1. Header (Name & Contact Details)
    name = data.get("name", "Candidate Name").strip()
    story.append(Paragraph(name, style_name))
    story.append(Spacer(1, 2))
    
    contact_parts = []
    if data.get("email"): contact_parts.append(data["email"])
    if data.get("phone"): contact_parts.append(data["phone"])
    if data.get("location"): contact_parts.append(data["location"])
    if data.get("linkedin"): contact_parts.append(f"LinkedIn: {data['linkedin']}")
    if data.get("github"): contact_parts.append(f"GitHub: {data['github']}")
    
    contact_str = " | ".join(contact_parts)
    story.append(Paragraph(contact_str, style_contact))
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=4))
    
    # 2. Professional Summary
    summary = data.get("summary", "").strip()
    if summary:
        story.append(Paragraph("PROFESSIONAL SUMMARY", style_heading))
        story.append(Paragraph(summary, style_body))
        story.append(Spacer(1, 4))
        
    # 3. Technical & Soft Skills
    tech_skills = data.get("technical_skills", [])
    soft_skills = data.get("soft_skills", [])
    if tech_skills or soft_skills:
        story.append(Paragraph("SKILLS & COMPETENCIES", style_heading))
        skills_text = []
        if tech_skills:
            skills_text.append(f"<b>Technical Skills:</b> {', '.join(tech_skills)}")
        if soft_skills:
            skills_text.append(f"<b>Soft Skills:</b> {', '.join(soft_skills)}")
        story.append(Paragraph("<br/>".join(skills_text), style_body))
        story.append(Spacer(1, 4))
        
    # 4. Work Experience
    experience = data.get("experience", [])
    if experience:
        story.append(Paragraph("WORK EXPERIENCE", style_heading))
        for exp in experience[:3]:
            comp = exp.get("company", "")
            role = exp.get("role", "")
            duration = exp.get("duration", "")
            desc = exp.get("description", "")
            
            header_text = f"<b>{role}</b> — <i>{comp}</i>" if comp else f"<b>{role}</b>"
            
            # Use 2-column table for role + right-aligned duration
            t_data = [[
                Paragraph(header_text, style_body),
                Paragraph(f"<i>{duration}</i>", ParagraphStyle('RightText', parent=style_body, alignment=TA_RIGHT))
            ]]
            t = Table(t_data, colWidths=[400, 140])
            t.setStyle(TableStyle([
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
                ('LEFTPADDING', (0,0), (-1,-1), 0),
                ('RIGHTPADDING', (0,0), (-1,-1), 0),
                ('BOTTOMPADDING', (0,0), (-1,-1), 1),
                ('TOPPADDING', (0,0), (-1,-1), 1),
            ]))
            story.append(t)
            if desc:
                story.append(Paragraph(desc, style_body))
            story.append(Spacer(1, 3))
        story.append(Spacer(1, 2))

    # 5. Projects
    projects = data.get("projects", [])
    if projects:
        story.append(Paragraph("KEY PROJECTS", style_heading))
        for proj in projects[:3]:
            p_name = proj.get("name", "")
            p_tech = proj.get("technologies", "")
            p_desc = proj.get("description", "")
            
            p_header = f"<b>{p_name}</b>" + (f" ({p_tech})" if p_tech else "")
            story.append(Paragraph(p_header, style_body))
            if p_desc:
                story.append(Paragraph(p_desc, style_body))
            story.append(Spacer(1, 3))
        story.append(Spacer(1, 2))

    # 6. Education
    education = data.get("education", [])
    if education:
        story.append(Paragraph("EDUCATION", style_heading))
        for edu in education[:2]:
            deg = edu.get("degree", "")
            col = edu.get("college", "")
            yr = edu.get("year", "")
            cgpa = edu.get("cgpa", "")
            
            edu_header = f"<b>{deg}</b> — {col}" if col else f"<b>{deg}</b>"
            extra = f"Year: {yr}" + (f" | CGPA: {cgpa}" if cgpa else "")
            
            t_data = [[
                Paragraph(edu_header, style_body),
                Paragraph(f"<i>{extra}</i>", ParagraphStyle('RightTextEdu', parent=style_body, alignment=TA_RIGHT))
            ]]
            t = Table(t_data, colWidths=[380, 160])
            t.setStyle(TableStyle([
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
                ('LEFTPADDING', (0,0), (-1,-1), 0),
                ('RIGHTPADDING', (0,0), (-1,-1), 0),
                ('BOTTOMPADDING', (0,0), (-1,-1), 1),
                ('TOPPADDING', (0,0), (-1,-1), 1),
            ]))
            story.append(t)
            story.append(Spacer(1, 2))

    # 7. Certifications & Achievements
    certs = data.get("certifications", [])
    achievements = data.get("achievements", [])
    if certs or achievements:
        story.append(Paragraph("CERTIFICATIONS & ACHIEVEMENTS", style_heading))
        lines = []
        if certs:
            cert_strs = [f"{c.get('name')} ({c.get('issuer')})" if c.get('issuer') else c.get('name') for c in certs if c.get('name')]
            if cert_strs:
                lines.append(f"<b>Certifications:</b> {', '.join(cert_strs)}")
        if achievements:
            lines.append(f"<b>Achievements:</b> {', '.join(achievements)}")
        if lines:
            story.append(Paragraph("<br/>".join(lines), style_body))
            
    doc.build(story)
    buffer.seek(0)
    return buffer
