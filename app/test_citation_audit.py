
import json
from pathlib import Path
from agents.citation_checker import CitationChecker

report = Path("outputs/company_report.md").read_text(
    encoding="utf-8"
)

with open("outputs/research_data.json", "r", encoding="utf-8") as file:
    research_data = json.load(file)

checker = CitationChecker()

results = checker.audit_report(report, research_data)

print("\nCITATION AUDIT REPORT\n")

for item in results:
    print("SOURCE ID:", item["source_id"])
    print("URL:", item["url"])
    print("STATUS:", item["status"])
    print("REASON:", item["reason"])
    print("-" * 60)

matched = sum(
    1 for item in results
    if item["status"] == "URL_MATCHED"
)

invalid = sum(
    1 for item in results
    if item["status"] == "INVALID"
)

print("\nSUMMARY")
print("Total Citations:", len(results))
print("Matched Citations:", matched)
print("Invalid Citations:", invalid)
