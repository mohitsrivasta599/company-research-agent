import json
from agents.verifier import ClaimVerifier

# Load generated report
with open("outputs/company_report.md", "r", encoding="utf-8") as file:
    report = file.read()

# Load original extracted sources
with open("outputs/research_data.json", "r", encoding="utf-8") as file:
    research_data = json.load(file)

verifier = ClaimVerifier()

result = verifier.verify_report(report, research_data)

print("\nCLAIM VERIFICATION RESULT:\n")
print(result)

with open("outputs/verification_report.md", "w", encoding="utf-8") as file:
    file.write(result)

print("\nVerification saved at outputs/verification_report.md")