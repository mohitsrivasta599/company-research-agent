
import json
from pathlib import Path
from tools.llm_tool import CompanyLLM


class ResearchAnalyzer:

    def __init__(self):
        self.llm = CompanyLLM()

    def analyze_research(self, company_name, research_data):

        sections = {
            "Company Overview and History": "overview",
            "Products and Services": "products",
            "Business Model and Revenue Sources": "business model",
            "Founders and Current Leadership": "leadership",
            "Funding and Financial Performance": "financial",
            "Latest News (Last 12 Months)": "news",
            "Major Competitors": "competitors",
            "Business Risks and Controversies": "risks"
        }

        prefixes = {
            "Company Overview and History": "COM",
            "Products and Services": "PRO",
            "Business Model and Revenue Sources": "BUS",
            "Founders and Current Leadership": "FOU",
            "Funding and Financial Performance": "FUN",
            "Latest News (Last 12 Months)": "LAT",
            "Major Competitors": "MAJ",
            "Business Risks and Controversies": "RSK"
        }

        research_text = ""
        source_map = {}

        for section, keyword in sections.items():

            research_text += f"\n\nSECTION: {section}\n"

            matching_sources = [
                item for item in research_data
                if keyword in item.get("question", "").lower()
            ]

            valid_sources = [
                item for item in matching_sources
                if item.get("url")
            ]

            for index, item in enumerate(valid_sources[:2], 1):

                source_id = f"{prefixes[section]}-{index}"

                source_map[source_id] = {
                    "title": item.get("title"),
                    "url": item["url"].strip(),
                    "source_quality": item.get("source_quality", "UNKNOWN")
                }

                research_text += f"""
SOURCE ID: {source_id}
Title: {item.get('title')}
URL: {item.get('url')}
Source Quality: {item.get('source_quality', 'UNKNOWN')}

Content:
{item.get('content', '')[:1000]}
"""

            if not valid_sources:
                research_text += "No valid sources retrieved.\n"

        prompt = f"""
You are a professional company research analyst.

COMPANY: {company_name}

Use ONLY the supplied research sources.

Prepare a report with these 8 sections:
1. Company Overview and History
2. Products and Services
3. Business Model and Revenue Sources
4. Founders and Current Leadership
5. Funding and Financial Performance
6. Latest News (Last 12 Months)
7. Major Competitors
8. Business Risks and Controversies

RULES:
- Never invent facts, dates, names or figures.
- Every factual claim must cite its supplied SOURCE ID.
- Never invent source IDs or URLs.
- Treat REVIEW_REQUIRED sources cautiously.
- Explain conflicting information with both source IDs.
- Missing information: Not found in retrieved sources.
- Include financial reporting period and currency.
- Do not use pretrained knowledge.
- Return ONLY valid JSON.

Return this structure:

{{
  "company": "{company_name}",
  "markdown_report": "Complete Markdown report with source ID citations",
  "sections": {{
    "overview": "Section summary",
    "products": "Section summary",
    "business_model": "Section summary",
    "leadership": "Section summary",
    "financials": "Section summary",
    "news": "Section summary",
    "competitors": "Section summary",
    "risks": "Section summary"
  }}
}}

RESEARCH SOURCES:
{research_text}
"""

        response = self.llm.generate_response(prompt)

        try:
            data = json.loads(response)

            data["source_map"] = source_map

            output_dir = Path("outputs")
            output_dir.mkdir(exist_ok=True)

            report_path = output_dir / "company_report.json"

            with open(report_path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

            print("\nSource map saved:")
            print(json.dumps(source_map, indent=4))

            return data["markdown_report"]

        except (json.JSONDecodeError, KeyError):
            raise ValueError("LLM did not return valid JSON. Please run again.")


