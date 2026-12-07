print("NEW FACT CHECKER TEST RUNNING")
import json
from pathlib import Path
from agents.fact_checker import FactChecker

# Load research data
with open("outputs/research_data.json", "r", encoding="utf-8") as file:
    research_data = json.load(file)

# Load company report
with open("outputs/company_report.json", "r", encoding="utf-8") as file:
    report_data = json.load(file)

report = report_data.get("markdown_report", "")
source_map = report_data.get("source_map", {})

# Run fact checker
checker = FactChecker()

results = checker.verify_report(
    report,
    source_map,
    research_data
)

print("\nCLAIM LEVEL FACT CHECK REPORT\n")

for index, item in enumerate(results, 1):
    print(f"\nCLAIM {index}:")
    print("CLAIM:", item["claim"])
    print("SOURCE IDS:", item["source_ids"])
    print("FINAL STATUS:", item["final_status"])

    for source in item["source_results"]:
        print("\nSOURCE:", source["source_id"])
        print("URL:", source.get("url", "N/A"))
        print("STATUS:", source["status"])
        print("REASON:", source["reason"])

        if source.get("evidence_quote"):
            print("EVIDENCE:", source["evidence_quote"])

    print("-" * 60)

# Summary
supported = sum(1 for x in results if x["final_status"] == "SUPPORTED")
unsupported = sum(1 for x in results if x["final_status"] == "UNSUPPORTED")
contradicted = sum(1 for x in results if x["final_status"] == "CONTRADICTED")
invalid = sum(1 for x in results if x["final_status"] == "INVALID CITATION")

print("\nFINAL SUMMARY")
print("Total Claims:", len(results))
print("Supported:", supported)
print("Unsupported:", unsupported)
print("Contradicted:", contradicted)
print("Invalid Citations:", invalid)

# Save results
Path("outputs").mkdir(exist_ok=True)

with open("outputs/fact_check_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

print("\nResults saved: outputs/fact_check_results.json")

