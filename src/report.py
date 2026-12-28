import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from analyzer import analyze_file
from datetime import datetime

# ---------- TXT Report ----------
def generate_txt_report(filename, results, out_path):
    lines = []
    lines.append("=" * 70)
    lines.append("  AI-BASED ASSEMBLY CALLING-CONVENTION ANALYZER - REPORT")
    lines.append(f"  File: {filename}")
    lines.append(f"  Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("=" * 70)

    total = len(results)
    risky = sum(1 for r in results if r['violations'])
    safe = total - risky

    lines.append(f"\nSUMMARY:")
    lines.append(f"  Total functions analyzed : {total}")
    lines.append(f"  ABI Compliant (SAFE)     : {safe}")
    lines.append(f"  Violations found (RISKY) : {risky}")
    lines.append("")

    for r in results:
        lines.append("-" * 70)
        lines.append(f"Function: {r['function']}")
        lines.append(f"Instructions: {r['instructions']}")
        lines.append(f"AI Classification: {r['ai_label']} (confidence: {r['confidence']*100:.1f}%)")
        if r['violations']:
            lines.append(f"STATUS: VIOLATIONS FOUND ({len(r['violations'])})")
            for v in r['violations']:
                lines.append(f"   - {v}")
        else:
            lines.append("STATUS: ABI COMPLIANT")
    lines.append("=" * 70)

    with open(out_path, "w") as f:
        f.write("\n".join(lines))

    return out_path


# ---------- HTML Report ----------
def generate_html_report(filename, results, out_path):
    total = len(results)
    risky = sum(1 for r in results if r['violations'])
    safe = total - risky

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>ABI Analyzer Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f6f8; }}
  h1 {{ color: #2c3e50; }}
  .summary {{ background: #ffffff; padding: 15px; border-radius: 8px;
              box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin-bottom: 20px; }}
  .func {{ background: #ffffff; padding: 15px; margin: 15px 0;
           border-left: 6px solid #3498db; border-radius: 6px;
           box-shadow: 0 2px 4px rgba(0,0,0,0.08); }}
  .func.risky {{ border-left-color: #e74c3c; }}
  .badge {{ display: inline-block; padding: 3px 10px; border-radius: 12px;
            color: white; font-weight: bold; font-size: 0.85em; }}
  .safe {{ background: #27ae60; }}
  .risky-badge {{ background: #e74c3c; }}
  .violation {{ color: #c0392b; margin: 4px 0; }}
  .compliant {{ color: #27ae60; font-weight: bold; }}
  small {{ color: #7f8c8d; }}
</style>
</head>
<body>
<h1>AI-Based Assembly Calling-Convention Analyzer</h1>
<div class="summary">
  <b>File:</b> {filename}<br>
  <b>Date:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br>
  <b>Total functions:</b> {total} &nbsp;|&nbsp;
  <span style="color:#27ae60;"><b>Safe:</b> {safe}</span> &nbsp;|&nbsp;
  <span style="color:#e74c3c;"><b>Risky:</b> {risky}</span>
</div>
"""

    for r in results:
        cls = "func risky" if r['violations'] else "func"
        badge = ("<span class='badge risky-badge'>RISKY</span>"
                 if r['violations']
                 else "<span class='badge safe'>SAFE</span>")
        html += f"""
<div class="{cls}">
  <h3>{r['function']} {badge}</h3>
  <small>Instructions: {r['instructions']} &nbsp;|&nbsp;
         AI confidence: {r['confidence']*100:.1f}%</small>
"""
        if r['violations']:
            html += "<p><b>Violations:</b></p><ul>"
            for v in r['violations']:
                html += f"<li class='violation'>{v}</li>"
            html += "</ul>"
        else:
            html += "<p class='compliant'>ABI COMPLIANT - No violations</p>"
        html += "</div>"

    html += "</body></html>"

    with open(out_path, "w") as f:
        f.write(html)

    return out_path


# ---------- Main ----------
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 src/report.py samples/bad_1.s")
        sys.exit(1)

    filename = sys.argv[1]
    results = analyze_file(filename)

    base = os.path.splitext(os.path.basename(filename))[0]
    reports_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reports')
    os.makedirs(reports_dir, exist_ok=True)

    txt_path = os.path.join(reports_dir, f"{base}_report.txt")
    html_path = os.path.join(reports_dir, f"{base}_report.html")

    generate_txt_report(filename, results, txt_path)
    generate_html_report(filename, results, html_path)

    print(f"TXT report saved:  {txt_path}")
    print(f"HTML report saved: {html_path}")
