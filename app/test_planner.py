from agents.planner import ResearchPlanner

planner = ResearchPlanner()

questions = planner.create_research_questions(
    "Reliance Industries"
)

print("\nRESEARCH PLAN:\n")

for i, question in enumerate(questions, 1):
    print(f"{i}. {question}")

print("\nTotal research questions:", len(questions))