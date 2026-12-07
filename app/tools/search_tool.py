
import os
from pathlib import Path
from dotenv import load_dotenv
from tavily import TavilyClient

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env", override=True)


class CompanySearchTool:

    def __init__(self):
        self.client = TavilyClient(
            api_key=os.getenv("TAVILY_API_KEY")
        )

    def search_company(self, company_name, query):

        search_query = (
            f'"{company_name}" {query} '
            'official website OR annual report OR investor relations '
            'OR regulatory filing OR reputable news'
        )

        response = self.client.search(
            query=search_query,
            search_depth="advanced",
            max_results=10,
            include_answer=False
        )

        results = []

        for item in response.get("results", []):

            results.append({
                "title": item.get("title"),
                "url": item.get("url"),
                "content": item.get("content"),
                "score": item.get("score"),
                "raw_content": item.get("raw_content")
            })

        # Highest relevance score first
        results.sort(
            key=lambda item: item.get("score") or 0,
            reverse=True
        )

        return results

