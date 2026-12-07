
import sys
import json
from pathlib import Path

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
APP_DIR = BASE_DIR / "app"

sys.path.insert(0, str(APP_DIR))

from agents.researcher import CompanyResearcher
from agents.analyzer import ResearchAnalyzer
from agents.fact_checker import FactChecker


OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

st.set_page_config(
    page_title="Company Research Agent",
    page_icon="🔎",
    layout="wide"
)

st.title("Company Research & Fact-Checking Agent")
st.caption(
    "AI-powered company research with source citations "
    "and claim-level evidence verification."
)

company_name = st.text_input(
    "Enter company name",
    placeholder="e.g. Reliance Industries"
)

run_button = st.button(
    "Start Company Research",
    type="primary",
    disabled=not company_name.strip()
)

if run_button:

    try:
        with st.status(
            "Research process running...",
            expanded=True
        ) as status:

            st.write("Step 1: Searching company information")

            researcher = CompanyResearcher()
            research_data = researcher.research_company(
                company_name.strip()
            )

            if not research_data:
                raise ValueError(
                    "No research sources were successfully retrieved."
                )

            with open(
                OUTPUT_DIR / "research_data.json",
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    research_data,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            st.write(
                f"Retrieved {len(research_data)} source pages."
            )

            st.write("Step 2: Generating company research report")

            analyzer = ResearchAnalyzer()

            report = analyzer.analyze_research(
                company_name.strip(),
                research_data
            )

            with open(
                OUTPUT_DIR / "company_report.md",
                "w",
                encoding="utf-8"
            ) as file:
                file.write(report)

            with open(
                OUTPUT_DIR / "company_report.json",
                "r",
                encoding="utf-8"
            ) as file:
                report_data = json.load(file)

            source_map = report_data.get("source_map", {})

            st.write("Step 3: Verifying individual factual claims")

            checker = FactChecker()

            results = checker.verify_report(
                report,
                source_map,
                research_data
            )

            with open(
                OUTPUT_DIR / "fact_check_results.json",
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    results,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            status.update(
                label="Research and verification completed",
                state="complete",
                expanded=False
            )

        st.success("Company research completed successfully!")

        supported = sum(
            x["final_status"] == "SUPPORTED" for x in results
        )

        unsupported = sum(
            x["final_status"] == "UNSUPPORTED" for x in results
        )

        contradicted = sum(
            x["final_status"] == "CONTRADICTED" for x in results
        )

        invalid = sum(
            x["final_status"] == "INVALID CITATION" for x in results
        )

        st.subheader("Fact-checking Summary")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Supported", supported)
        col2.metric("Unsupported", unsupported)
        col3.metric("Contradicted", contradicted)
        col4.metric("Invalid citations", invalid)

        st.subheader("Company Research Report")

        st.markdown(report)

        st.download_button(
            "Download Markdown Report",
            data=report,
            file_name="company_report.md",
            mime="text/markdown"
        )

        st.download_button(
            "Download Research Data (JSON)",
            data=json.dumps(
                research_data,
                indent=4,
                ensure_ascii=False
            ),
            file_name="research_data.json",
            mime="application/json"
        )

        st.download_button(
            "Download Fact Check Results (JSON)",
            data=json.dumps(
                results,
                indent=4,
                ensure_ascii=False
            ),
            file_name="fact_check_results.json",
            mime="application/json"
        )

        st.subheader("Claim-level Verification")

        for index, item in enumerate(results, 1):

            with st.expander(
                f"Claim {index}: {item['final_status']}"
            ):

                st.write(item["claim"])

                for source in item["source_results"]:

                    st.write("Source ID:", source["source_id"])
                    st.write("Status:", source["status"])
                    st.write("Reason:", source["reason"])

                    if source.get("url"):
                        st.markdown(
                            f"[Open Source]({source['url']})"
                        )

                    if source.get("evidence_quote"):
                        st.info(source["evidence_quote"])

    except Exception as error:

        st.error(
            f"Process failed: {error}"
        )

        st.warning(
            "Check your API limits, internet connection, "
            "and terminal logs before retrying."
        )


st.divider()

st.caption(
    "AI-assisted research tool. Verification results should "
    "be reviewed against original sources."
)
