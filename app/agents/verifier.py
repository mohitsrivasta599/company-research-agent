
from tools.llm_tool import CompanyLLM


class ClaimVerifier:

    def __init__(self):
        self.llm = CompanyLLM()

    def verify_report(self, report, research_data):

        sources = ""

        for i, item in enumerate(research_data, 1):
            sources += f"""
SOURCE {i}
Title: {item.get('title')}
URL: {item.get('url')}
Content:
{item.get('content', '')[:4000]}
-------------------------
"""

        prompt = f"""
You are a strict fact-checking system.

Check every factual claim in the report.

Rules:
1. Only accept URLs present in supplied sources.
2. Check whether source content supports each claim.
3. Mark unsupported claims UNSUPPORTED.
4. Mark conflicting claims CONFLICTING.
5. Never invent evidence.

For each claim provide:
- Claim
- URL
- Evidence
- Status: SUPPORTED / UNSUPPORTED / CONFLICTING
- Reason

REPORT:
{report}

SOURCES:
{sources}
"""

        response = self.llm.generate_response(prompt)

        return f"""
# AI-GENERATED VERIFICATION REPORT

{response}

---
Note: This is AI-assisted verification, not independent proof
of factual accuracy.
"""



