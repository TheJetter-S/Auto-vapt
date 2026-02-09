import json
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from engine.vulnerability_model import Vulnerability

class ZapParser:
    def parse(self, file_path):
        vulnerabilities = []
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                
                # ZAP JSON often has a 'site' array
                if data.get('site'):
                    for site in data['site']:
                        host = site.get('name', '')
                        alerts = site.get('alerts', [])
                        
                        for alert in alerts:
                            name = alert.get('name', 'Unknown Alert')
                            risk_desc = alert.get('riskdesc', '')
                            # riskdesc: "High (Medium)" -> Risk (Confidence)
                            risk = alert.get('risk', '')
                            
                            # Standardize risk to CVSS approximation if necessary
                            cvss_map = {"Low": 3.0, "Medium": 5.0, "High": 7.5, "Critical": 9.0, "Informational": 0.0}
                            cvss_score = cvss_map.get(risk, 0.0)
                            
                            instances = alert.get('instances', [])
                            url = instances[0].get('uri', host) if instances else host
                            
                            desc = alert.get('desc', '')
                            solution = alert.get('solution', '')
                            
                            vuln = Vulnerability(
                                vulnerability_id=f"ZAP-{alert.get('pluginid', 'Unknown')}",
                                name=name,
                                severity=risk,
                                cvss=cvss_score,
                                affected_url=url,
                                description=alert.get('description', desc)[:200] + "...",
                                remediation=solution[:200] + "...",
                                tool_found="OWASP ZAP",
                                evidence=instances[0].get('evidence', '') if instances else ""
                            )
                            vulnerabilities.append(vuln)
                else:
                    print(f"No identifying 'site' key found in ZAP JSON: {file_path}")

        except Exception as e:
            print(f"[!] Error parsing ZAP file: {e}")
        return vulnerabilities
