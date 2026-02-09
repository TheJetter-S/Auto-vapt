import argparse
import sys
import os
import glob
from colorama import Fore, Style, init

sys.path.append(os.path.join(os.path.dirname(__file__), '.'))

from parser.nmap_parser import NmapParser
from parser.burp_parser import BurpParser
from parser.zap_parser import ZapParser
from engine.classifier import Classifier
from generator.pdf_gen import HTMLToPDFGenerator
from generator.word_gen import WordGenerator

init()

def main():
    print(Fore.CYAN + """
    _______________________________________________________________
    
      AutoVAPT - Professional VAPT Report Automator 
    _______________________________________________________________
    """ + Style.RESET_ALL)

    parser = argparse.ArgumentParser(description="AutoVAPT - Automated VAPT Report Generator")
    parser.add_argument("--format", choices=["pdf", "docx"], default="pdf", help="Report format (default: pdf)")
    parser.add_argument("--output", default="VAPT_Report", help="Output filename (without extension)")
    args = parser.parse_args()

    vulnerabilities = []

    # 1. Parse Input Files
    print(Fore.YELLOW + "[*] Scanning 'input' directory for scan results..." + Style.RESET_ALL)
    
    input_dir = os.path.join(os.path.dirname(__file__), 'input')
    
    # Nmap
    nmap_files = glob.glob(os.path.join(input_dir, 'nmap', '*.xml'))
    for f in nmap_files:
        print(f"Parsing Nmap: {f}")
        vulnerabilities.extend(NmapParser().parse(f))

    # Burp
    burp_files = glob.glob(os.path.join(input_dir, 'burp', '*.xml'))
    for f in burp_files:
        print(f"Parsing Burp: {f}")
        vulnerabilities.extend(BurpParser().parse(f))

    # ZAP
    zap_files = glob.glob(os.path.join(input_dir, 'zap', '*.json'))
    for f in zap_files:
        print(f"Parsing ZAP: {f}")
        vulnerabilities.extend(ZapParser().parse(f))
        
    print(Fore.GREEN + f"[+] Found {len(vulnerabilities)} raw findings." + Style.RESET_ALL)

    # 2. Enrich & Classify
    print(Fore.YELLOW + "[*] Enriching findings with Knowledge Base..." + Style.RESET_ALL)
    classifier = Classifier()
    enriched_vulns = classifier.enrich(vulnerabilities)

    # Group by severity for summary
    severity_counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    for v in enriched_vulns:
        if v.severity in severity_counts:
            severity_counts[v.severity] += 1
        else: # Handle unknown or info
            # normalize info to low or ignore
            severity_counts["Low"] += 1

    # 3. Generate Report
    output_filename = f"{args.output}.{args.format}"
    print(Fore.YELLOW + f"[*] Generating {args.format.upper()} report..." + Style.RESET_ALL)
    
    if args.format == "pdf":
        try:
            generator = HTMLToPDFGenerator()
            generator.generate(enriched_vulns, output_filename, severity_counts)
        except ImportError:
            print(Fore.RED + "[!] HTMLToPDFGenerator dependencies missing." + Style.RESET_ALL)
    elif args.format == "docx":
        try:
            generator = WordGenerator()
            generator.generate(enriched_vulns, output_filename, severity_counts)
        except ImportError:
            print(Fore.RED + "[!] WordGenerator dependencies missing." + Style.RESET_ALL)

    print(Fore.CYAN + "Done!" + Style.RESET_ALL)

if __name__ == "__main__":
    main()
