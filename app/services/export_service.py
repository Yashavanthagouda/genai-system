from app.services.report_service import generate_sde_report,generate_pm_report
from app.services.diagram_service import generate_architecture_diagram
from markdown import markdown
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from app.services.diagram_service import generate_flow_diagram,generate_sequence_diagram,generate_er_diagram


def generate_markdown(project_id):
    sde = generate_sde_report(project_id)
    pm = generate_pm_report(project_id)
 
    arch = generate_architecture_diagram(project_id)
    flow = generate_flow_diagram(project_id)
    seq = generate_sequence_diagram(project_id)
    er = generate_er_diagram(project_id)
 
    md = f"""
    # 📘 Project Report
    
    ---
    
    ## 🧑‍💻 SDE Report
    {sde}
    
    ---
    
    ## 📊 PM Report
    {pm}
    
    ---
    
    ## 🏗️ Architecture Diagram
    ```mermaid
    {arch}
"""
    return md

 
def generate_pdf(project_id):
    md = generate_markdown(project_id)
 
    file_path = f"report_{project_id}.pdf"
 
    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()
 
    story = []
 
    for line in md.split("\n"):
        story.append(Paragraph(line, styles["Normal"]))
 
    doc.build(story)
 
    return file_path