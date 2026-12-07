import json
from agents.analyzer import ResearchAnalyzer

with open("outputs/research_data.json", "r", encoding="utf-8") as file:
    research_data = json.load(file)

analyzer = ResearchAnalyzer()

report = analyzer.analyze_research(
    "Reliance Industries",
    research_data
)

print("\nCOMPANY RESEARCH REPORT:\n")
print(report)

with open("outputs/company_report.md", "w", encoding="utf-8") as file:
    file.write(report)

print("\nReport saved at outputs/company_report.md")