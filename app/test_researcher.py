from agents.researcher import CompanyResearcher
import json

researcher = CompanyResearcher()

data = researcher.research_company("Reliance Industries")

with open("outputs/research_data.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4, ensure_ascii=False)

print("\nRESEARCH COMPLETED!")
print("Total websites extracted:", len(data))
print("Saved in outputs/research_data.json")