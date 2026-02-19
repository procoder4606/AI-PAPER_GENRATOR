from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_word_file(data, output_path):
    doc = Document()
    
    # 1. School Name Header (Centered, Bold, All Caps)
    school_head = doc.add_heading(data.school_name.upper(), 0)
    school_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 2. Exam Name
    exam_head = doc.add_paragraph(data.exam_name.upper())
    exam_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    exam_head.style = "Heading 2"
    
    # 3. Subject Line
    subj_line = doc.add_paragraph()
    subj_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subj_run = subj_line.add_run(f"Subject – {data.subject}")
    subj_run.bold = True
    subj_run.font.size = Pt(12)

    # 4. Details Line (Time, Class, Marks)
    details = doc.add_paragraph()
    details.alignment = WD_ALIGN_PARAGRAPH.CENTER
    details.add_run(f"Time : {data.time_allowed}            Class – {data.class_name}            M.M. – {data.total_marks}").bold = True
    
    doc.add_paragraph("-" * 90) # Separator line

    # 5. General Instructions (Copied from your file)
    doc.add_paragraph("General Instructions:").bold = True
    instructions = [
        "This question paper consists of 39 questions in 3 sections.",
        "Section A is Biology, Section B is Chemistry and Section C is Physics.",
        "All questions are compulsory. However, an internal choice is provided in some questions.",
        "A student is expected to attempt only one of these questions."
    ]
    for instr in instructions:
        doc.add_paragraph(f"• {instr}", style="List Bullet")
    
    doc.add_paragraph("-" * 90)

    # 6. Questions Loop
    for section in data.sections:
        # Section Header (e.g., Section - A)
        sec_head = doc.add_heading(section.title, level=1)
        sec_head.alignment = WD_ALIGN_PARAGRAPH.LEFT
        
        for q in section.questions:
            # Main Question
            p = doc.add_paragraph()
            p.add_run(f"{q.q_no}. {q.text}").bold = True
            p.add_run(f"   [{q.marks}]").italic = True
            
            # Matching Table Handling
            if q.match_items:
                table = doc.add_table(rows=0, cols=2)
                table.style = 'Table Grid'
                for item in q.match_items:
                    row = table.add_row().cells
                    row[0].text = item.left_item
                    row[1].text = item.right_item
                doc.add_paragraph() # Spacer

            # MCQ Options
            if q.options:
                for opt in q.options:
                    doc.add_paragraph(f"     • {opt}")
            
            # Diagram Space
            if q.requires_diagram:
                dia = doc.add_paragraph("[ Space for Diagram / Labeling ]")
                dia.alignment = WD_ALIGN_PARAGRAPH.CENTER
                dia.runs[0].italic = True

            # Internal Choice (OR Question)
            if q.internal_choice:
                or_para = doc.add_paragraph("OR")
                or_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                or_para.runs[0].bold = True
                
                choice_para = doc.add_paragraph(f"{q.internal_choice}")
                choice_para.paragraph_format.left_indent = Inches(0.5)

    doc.save(output_path)