"""
security_scan.py

This script runs a unified security scan workflow across Semgrep, Trivy, and OSV-Scanner
for the current working directory. It generates individual tool findings and a
combined report in `security_findings.json` for AI-assisted review by Bob the Security Specialist.

Recommended usage:
    python3 tools/bob_security_scan.py

Tooling Requirements:
    - semgrep (https://semgrep.dev)
    - osv-scanner (https://github.com/google/osv-scanner)
    - Python 3.8+

Expected Output:
    - semgrep-findings.json
    - osv-findings.json (if supported lockfile is present)
    - security_findings.json (merged summary)

You can open the final report in Cursor and ask:
    “Bob, as Security Specialist, review these scan results and generate a prioritized threat model.”

---
Created: 2025-08-06 by Johnny Winn
Last Revised: 2025-08-06
"""

import subprocess
import json
import os

def run_semgrep():
    output = "semgrep-findings.json"
    print("🔍 Running Semgrep...")
    subprocess.run(["semgrep", "--config", "p/owasp-top-ten", "--json", "-o", output])
    return output

def detect_lockfile():
    candidates = [
        "package-lock.json", "yarn.lock", "pnpm-lock.yaml",
        "requirements.txt", "Pipfile.lock", "poetry.lock",
        "mix.lock", "Gemfile.lock", "go.mod"
    ]
    for file in candidates:
        if os.path.exists(file):
            return file
    return None

def run_osv_scanner():
    output = "osv-findings.json"
    lockfile = detect_lockfile()
    if not lockfile:
        print("⚠️ No supported lockfile found, skipping osv-scanner.")
        return None

    print(f"📦 Running OSV Scanner on {lockfile} with --format=json...")

    result = subprocess.run(
        ["osv-scanner", "--lockfile", lockfile, "--format", "json"],
        capture_output=True,
        text=True
    )

    if result.stderr:
        print("📥 STDERR:")
        print(result.stderr)

    try:
        json_data = json.loads(result.stdout)
        with open(output, "w") as f:
            json.dump(json_data, f, indent=2)
        print(f"✅ OSV results written to {output}")
        return output
    except json.JSONDecodeError:
        print("❌ osv-scanner output is not valid JSON.")
        print("📤 Raw stdout:")
        print(result.stdout[:1000])
        return None

def combine_reports(files, output_file="security_findings.json"):
    combined = {}
    for f in files:
        if f and os.path.exists(f):
            with open(f) as infile:
                combined[f] = json.load(infile)
        else:
            print(f"⚠️ Warning: {f} not found or empty.")
    with open(output_file, "w") as out:
        json.dump(combined, out, indent=2)
    print(f"✅ Combined report saved to {output_file}")

if __name__ == "__main__":
    semgrep = run_semgrep()
    trivy = run_trivy()
    osv = run_osv_scanner()
    combine_reports([semgrep, trivy, osv])
