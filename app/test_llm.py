
from tools.llm_tool import CompanyLLM

llm = CompanyLLM()

prompt = """
Explain Reliance Industries in 5 bullet points.
Focus on:
1. Company overview
2. Main products
3. Business model
4. Founder
5. Headquarters

If you are unsure about any fact, say so.
"""

response = llm.generate_response(prompt)

print("\nCOMPANY RESEARCH RESULT:\n")
print(response)
