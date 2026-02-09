import xml.etree.ElementTree as ET
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from engine.vulnerability_model import Vulnerability

class BurpParser:
    def parse(self, file_path):
        vulnerabilities = []
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            
            for issue in root.findall('issue'):
                name = issue.find('name').text
                severity = issue.find('severity').text
                host = issue.find('host').text
                # path = issue.find('path').text if issue.find('path') is not None else "/" 
                # Burp sometimes puts path in request/response
                
                confidence = issue.find('confidence').text
                desc = issue.find('issueDetail').text if issue.find('issueDetail') is not None else issue.find('name').text
                
                # Check for existing CVSS (uncommon in basic Burp, but possible in addons)
                # Map Burp Severity to CVSS roughly
                cvss_map = {"Low": 3.0, "Medium": 5.0, "High": 7.5, "Critical": 9.0, "Information": 0.0}
                cvss_score = cvss_map.get(severity, 0.0)

                url = f"http://{host}" # Simplify for now
                
                vuln = Vulnerability(
                    vulnerability_id=f"BURP-{name}-{host}",
                    name=name,
                    severity=severity,
                    cvss=cvss_score,
                    affected_url=url,
                    description=desc[:200] + "..." if len(desc) > 200 else desc, # Truncate description for demo
                    tool_found="Burp Suite",
                    evidence="Refer to Burp request/response artifacts."
                )
                vulnerabilities.append(vuln)
        except Exception as e:
            print(f"[!] Error parsing Burp file: {e}")
        return vulnerabilities
