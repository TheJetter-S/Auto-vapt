import xml.etree.ElementTree as ET
import sys
import os

# Adjust import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from engine.vulnerability_model import Vulnerability

class NmapParser:
    def parse(self, file_path):
        vulnerabilities = []
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            
            for host in root.findall('host'):
                ip_addr = host.find("address").get("addr") if host.find("address") is not None else "Unknown"
                ports = host.find('ports')
                if ports:
                    for port in ports.findall('port'):
                        state = port.find('state')
                        if state is not None and state.get('state') == 'open':
                            port_id = port.get('portid')
                            protocol = port.get('protocol')
                            service = port.find('service')
                            service_name = service.get('name') if service is not None else "unknown"
                            
                            vuln_name = f"Open Port {port_id}/{protocol} ({service_name})"
                            url = f"{protocol}://{ip_addr}:{port_id}"
                            
                            vuln = Vulnerability(
                                vulnerability_id=f"NMAP-{port_id}",
                                name="Open Port Detected", # Generalized name for KB lookup
                                severity="Low", # Default for open ports unless specific vuln found
                                cvss=0.0,
                                affected_url=url,
                                description=f"Port {port_id}/{protocol} is open running {service_name}.",
                                tool_found="Nmap",
                                evidence=f"Port state: open, Service: {service_name}"
                            )
                            vulnerabilities.append(vuln)
        except Exception as e:
            print(f"[!] Error parsing Nmap file: {e}")
        return vulnerabilities
