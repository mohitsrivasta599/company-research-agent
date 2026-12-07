
# Architecture Decisions

## Search
Tavily is used to retrieve relevant company information.

## Web Extraction
Firecrawl extracts webpage content in Markdown format.

## Source Filtering
A domain preference list classifies retrieved sources as PREFERRED or REVIEW_REQUIRED.

## Report Generation
Groq LLM generates a structured company report using retrieved research data.

## Fact Checking
The FactChecker verifies individual report claims against their cited source content.

## Storage
JSON and Markdown files are stored in the outputs directory.

## Interface
Streamlit provides the user interface and downloadable outputs.
