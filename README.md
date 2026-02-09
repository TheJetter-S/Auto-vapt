# AutoVAPT - Automated VAPT Report Generator

AutoVAPT is a powerful tool designed to automate the generation of professional Vulnerability Assessment and Penetration Testing (VAPT) reports. It processes raw scan outputs from industry-standard tools and produces client-ready reports in PDF and Word formats within minutes.

## Features

- **Multi-Scanner Support:** Parses results from Nmap, Burp Suite, and OWASP ZAP.
- **Automated Classification:** Normalizes vulnerabilities and maps them to OWASP Top 10 and CWE.
- **Smart Enrichment:** Auto-populates descriptions, business impacts, and remediation steps from a built-in Knowledge Base.
- **Severity Scoring:** Automatically assigns severity (Critical, High, Medium, Low) based on CVSS scores.
- **Professional Reports:** Generates polished reports with Executive Summaries, Findings Tables, and Detailed Vulnerability pages.
- **Formats:** Supports both PDF and Word (DOCX) outputs.

## Requirements

The tool requires Python 3 and the following libraries:

- `python-nmap`
- `defusedxml`
- `jinja2`
- `reportlab`
- `xhtml2pdf`
- `python-docx`
- `colorama`

## Installation

### Kali Linux / Linux / macOS

1.  Clone the repository or navigate to the project directory:

    ```bash
    cd AutoVAPT
    ```

2.  Run the setup script to install dependencies:

    ```bash
    chmod +x setup.sh
    ./setup.sh
    ```

    _Alternatively, install manually:_

    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Prepare Input Files:**
    Place your scan results in the respective directories under `input/`:
    - Nmap XML files -> `input/nmap/`
    - Burp Suite XML files -> `input/burp/`
    - OWASP ZAP JSON files -> `input/zap/`

2.  **Run the Tool:**

    To generate a PDF report (default):

    ```bash
    python3 main.py
    ```

    To generate a Word report:

    ```bash
    python3 main.py --format docx
    ```

    Specify a custom output filename:

    ```bash
    python3 main.py --output My_Client_Report
    ```

3.  **View Report:**
    The generated report will be saved in the root directory (e.g., `VAPT_Report.pdf` or `VAPT_Report.docx`).

## Folder Structure

```
AutoVAPT/
│
├── input/                  # Drop scan files here
│   ├── nmap/
│   ├── burp/
│   └── zap/
│   └── knowledge_base.json # Custom KB definitions
│
├── parser/                 # Parsers for different tools
├── engine/                 # Core logic (Classification, Enrichment)
├── templates/              # Report templates (HTML)
├── generator/              # PDF/Word generation logic
└── main.py                 # Entry point
```

## Customization

- **Knowledge Base:** Edit `input/knowledge_base.json` to add or modify vulnerability descriptions and remediations.
- **Templates:** Modify `templates/report_template.html` to change the look and feel of the PDF report.

## License

MIT
