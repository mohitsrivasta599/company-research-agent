
from tools.search_tool import CompanySearchTool
from tools.web_reader import CompanyWebReader
from tools.source_filter import SourceFilter
from agents.planner import ResearchPlanner


class CompanyResearcher:

    def __init__(self):
        self.planner = ResearchPlanner()
        self.search_tool = CompanySearchTool()
        self.web_reader = CompanyWebReader()
        self.source_filter = SourceFilter()

    def research_company(self, company_name):

        questions = self.planner.create_research_questions(company_name)

        research_data = []
        visited_urls = set()

        max_pages_per_question = 2
        max_total_pages = 16

        for question in questions:

            print(f"\nResearching: {question}")

            try:
                results = self.search_tool.search_company(
                    company_name,
                    question
                )

            except Exception as e:
                print("Search failed:", e)
                continue

            # Evaluate sources before reading
            evaluated_results = []

            for result in results:

                url = result.get("url")

                if not url:
                    continue

                quality = self.source_filter.evaluate_source(url)

                result["source_quality"] = quality["status"]

                evaluated_results.append(result)

            # Preferred sources first
            evaluated_results.sort(
                key=lambda item: (
                    item["source_quality"] != "PREFERRED"
                )
            )

            pages_read = 0

            for result in evaluated_results:

                if pages_read >= max_pages_per_question:
                    break

                if len(research_data) >= max_total_pages:
                    break

                url = result.get("url")

                normalized_url = url.strip().rstrip("/")

                if normalized_url in visited_urls:
                    continue

                visited_urls.add(normalized_url)

                try:
                    content = self.web_reader.read_website(url)

                    if not content or not content.strip():
                        print("Empty content:", url)
                        continue

                    research_data.append({
                        "question": question,
                        "title": result.get("title"),
                        "url": url,
                        "source_quality": result["source_quality"],
                        "content": content
                    })

                    pages_read += 1

                    print(
                        "Website extracted:",
                        url,
                        "| Quality:",
                        result["source_quality"]
                    )

                except Exception as e:
                    print("Website extraction failed:", url, e)

            if len(research_data) >= max_total_pages:
                print("\nMaximum research page limit reached.")
                break

        print("\nResearch completed.")
        print("Questions processed:", len(questions))
        print("Unique websites extracted:", len(research_data))

        preferred = sum(
            1 for item in research_data
            if item["source_quality"] == "PREFERRED"
        )

        print("Preferred sources:", preferred)
        print("Review required:", len(research_data) - preferred)

        return research_data

