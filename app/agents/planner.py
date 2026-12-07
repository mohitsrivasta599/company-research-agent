class ResearchPlanner:

    def create_research_questions(self, company_name):

        questions = [
            "official company overview and history",
            "main products and services",
            "business model and revenue sources",
            "founders and current leadership",
            "funding and financial performance",
            "latest news from the last 12 months",
            "major competitors",
            "business risks and controversies"
        ]

        return [
            f"{company_name} {question}"
            for question in questions
        ]