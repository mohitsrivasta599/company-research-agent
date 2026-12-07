import json
from agents.citation_checker import CitationChecker

with open("outputs/research_data.json", "r", encoding="utf-8") as file:
    research_data = json.load(file)

checker = CitationChecker()

# Test with a URL from retrieved research
valid_url = research_data[0]["url"]

result1 = checker.check_url(valid_url, research_data)

print("\nVALID URL TEST:")
print(result1)

# Test with a URL not in retrieved research
invalid_url = "https://example.com/fake-company-facts"

result2 = checker.check_url(invalid_url, research_data)

print("\nINVALID URL TEST:")
print(result2)