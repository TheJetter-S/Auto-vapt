import json
import os
import sys

# Adjust import based on structure
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from engine.vulnerability_model import Vulnerability

class Classifier:
    def __init__(self, kb_path=None):
        if kb_path is None:
            kb_path = os.path.join(os.path.dirname(__file__), '../input/knowledge_base.json')
        
        self.kb = {}
        if os.path.exists(kb_path):
            with open(kb_path, 'r') as f:
                self.kb = json.load(f)
        else:
            print(f"[!] Warning: Knowledge base not found at {kb_path}")

    def enrich(self, vulnerabilities):
        enriched_vulns = []
        for vuln in vulnerabilities:
            # Simple lookup - can be improved with fuzzy matching
            kb_entry = self.kb.get(vuln.name)
            
            # If not exact match, try partial match keys
            if not kb_entry:
                for key in self.kb:
                    if key.lower() in vuln.name.lower():
                        kb_entry = self.kb[key]
                        break
            
            if kb_entry:
                if not vuln.description or len(vuln.description) < 20:
                    vuln.description = kb_entry.get("description", vuln.description)
                
                if not vuln.impact:
                    vuln.impact = kb_entry.get("impact", "")
                
                if not vuln.remediation:
                    vuln.remediation = kb_entry.get("remediation", "")
                
                if not vuln.owasp:
                    vuln.owasp = kb_entry.get("owasp_category", "")
                
                if not vuln.cwe:
                    vuln.cwe = kb_entry.get("cwe", "")

            # Auto-calculate Severity from CVSS if missing or "Info"
            if vuln.cvss > 0:
                if vuln.cvss >= 9.0:
                    vuln.severity = "Critical"
                elif vuln.cvss >= 7.0:
                    vuln.severity = "High"
                elif vuln.cvss >= 4.0:
                    vuln.severity = "Medium"
                else:
                    vuln.severity = "Low"
            
            enriched_vulns.append(vuln)
        return enriched_vulns
