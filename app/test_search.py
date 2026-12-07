import json
from pathlib import Path
from tools.search_tool import CompanySearchTool

search = CompanySearchTool()

results = search.search_company(
    "Reliance Industries",
    "official company overview products headquarters"
)

output_path = Path("outputs/search_results.json")

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

print("Search completed!")
print("Total results:", len(results))
print("Saved at:", output_path)