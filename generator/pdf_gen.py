from xhtml2pdf import pisa
from jinja2 import Environment, FileSystemLoader
import os

class HTMLToPDFGenerator:
    def __init__(self, template_dir=None):
        if template_dir is None:
            template_dir = os.path.join(os.path.dirname(__file__), '../templates')
        self.env = Environment(loader=FileSystemLoader(template_dir))

    def generate(self, vulnerabilities, output_path, counts):
        template = self.env.get_template('report_template.html')
        
        html_content = template.render(
            vulnerabilities=vulnerabilities,
            counts=counts,
            date="2026-02-09", # Dynamic date would be better
            target="Example Corp"
        )
        
        with open(output_path, "wb") as pdf_file:
            pisa_status = pisa.CreatePDF(html_content, dest=pdf_file)
            
        if pisa_status.err:
            print(f"[!] PDF generation failed: {pisa_status.err}")
        else:
            print(f"[+] PDF report generated at: {output_path}")
