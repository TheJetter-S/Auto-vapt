from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

class WordGenerator:
    def generate(self, vulnerabilities, output_path, counts):
        doc = Document()
        
        # Title
        title = doc.add_heading('VAPT Findings Report', level=0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        doc.add_paragraph('Date: 2026-02-09')
        doc.add_paragraph(f'Target: Example Corp')
        
        doc.add_heading('Executive Summary', level=1)
        doc.add_paragraph(f'This report presents the findings of the VAPT engagement. A total of {len(vulnerabilities)} vulnerabilities were identified.')
        
        doc.add_heading('Findings Summary', level=2)
        table = doc.add_table(rows=1, cols=2)
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = 'Severity'
        hdr_cells[1].text = 'Count'
        
        for sev, count in counts.items():
            row_cells = table.add_row().cells
            row_cells[0].text = sev
            row_cells[1].text = str(count)
            
        doc.add_heading('Detailed Findings', level=1)
        
        for vuln in vulnerabilities:
            doc.add_heading(vuln.name, level=2)
            
            p = doc.add_paragraph()
            p.add_run(f'Severity: {vuln.severity}').bold = True
            p.add_run(f'\nCVSS: {vuln.cvss}')
            p.add_run(f'\nURL: {vuln.affected_url}')
            
            if vuln.description:
                doc.add_heading('Description', level=3)
                doc.add_paragraph(vuln.description)
            
            if vuln.impact:
                doc.add_heading('Impact', level=3)
                doc.add_paragraph(vuln.impact)
                
            if vuln.remediation:
                doc.add_heading('Remediation', level=3)
                doc.add_paragraph(vuln.remediation)
                
            if vuln.evidence:
                doc.add_heading('Proof of Concept / Evidence', level=3)
                doc.add_paragraph(vuln.evidence)

            doc.add_paragraph(f'References: {vuln.owasp} | {vuln.cwe}')
            doc.add_page_break()
            
        doc.save(output_path)
        print(f"[+] Word report generated at: {output_path}")
