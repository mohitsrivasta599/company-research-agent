
import sys
import json
import time
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent / "app"
ROOT_DIR = Path(__file__).resolve().parent

sys.path.insert(0, str(APP_DIR))

from agents.researcher import CompanyResearcher
from agents.analyzer import ResearchAnalyzer
from agents.fact_checker import FactChecker


OUTPUT_DIR = ROOT_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

st.set_page_config(
    page_title="Company Research Agent",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 Company Research & Fact-Checking Agent")
st.caption("AI-powered company research with source citations and claim-level verification.")

company_name = st.text_input(
    "Enter Company Name",
    placeholder="e.g. Reliance Industries Limited"
)

run_button = st.button(
    "Start Research",
    type="primary",
    use_container_width=True
)


@st.cache_data(ttl=3600, show_spinner=False)
def cached_research(name):
    researcher = CompanyResearcher()
    return researcher.research_company(name)


if run_button:

    if not company_name.strip():
        st.warning("Please enter a company name.")

    else:

        start_time = time.time()

        progress = st.progress(0)
        status = st.empty()

        try:

            # STEP 1: RESEARCH
            status.info("Step 1/3: Researching company sources...")

            research_data = cached_research(company_name.strip())

            if not research_data:
                st.error("No research sources found.")
                st.stop()

            with open(OUTPUT_DIR / "research_data.json", "w", encoding="utf-8") as f:
                json.dump(research_data, f, indent=4, ensure_ascii=False)

            progress.progress(40)

            # STEP 2: REPORT GENERATION
            status.info("Step 2/3: Generating company research report...")

            analyzer = ResearchAnalyzer()
            report = analyzer.analyze_research(
                company_name,
                research_data
            )

            progress.progress(70)

            # STEP 3: FACT CHECKING
            status.info("Step 3/3: Verifying individual claims...")

            fact_checker = FactChecker()

            source_map = {
                f"COM-{i}": item
                for i, item in enumerate(research_data, 1)
            }

            verification_results = fact_checker.verify_report(
                report,
                source_map,
                research_data
            )

            with open(OUTPUT_DIR / "company_report.md", "w", encoding="utf-8") as f:
                f.write(report)

            with open(OUTPUT_DIR / "fact_check_results.json", "w", encoding="utf-8") as f:
                json.dump(
                    verification_results,
                    f,
                    indent=4,
                    ensure_ascii=False
                )

            progress.progress(100)
            status.success("Research and fact-checking completed!")

            elapsed = round(time.time() - start_time, 2)

            st.success(f"Completed in {elapsed} seconds.")

            # METRICS
            st.subheader("Research Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric("Sources Retrieved", len(research_data))

            results = verification_results if isinstance(verification_results, list) else verification_results.get("results", [])

            if isinstance(results, list):

                supported = sum(
                    1 for item in results
                    if item.get("final_status") == "SUPPORTED"
                )

                unsupported = sum(
                    1 for item in results
                    if item.get("final_status") == "UNSUPPORTED"
                )

                contradicted = sum(
                    1 for item in results
                    if item.get("final_status") == "CONTRADICTED"
                )

            else:
                supported = unsupported = contradicted = 0

            col2.metric("Supported Claims", supported)
            col3.metric("Execution Time", f"{elapsed}s")

            # REPORT
            st.divider()
            st.subheader("Company Research Report")
            st.markdown(report)

            st.download_button(
                "Download Research Report",
                data=report,
                file_name="company_report.md",
                mime="text/markdown"
            )

            st.download_button(
                "Download Research JSON",
                data=json.dumps(research_data, indent=4, ensure_ascii=False),
                file_name="research_data.json",
                mime="application/json"
            )

            # FACT CHECK RESULTS
            st.divider()
            st.subheader("Claim-Level Fact Checking")

            st.metric("Unsupported Claims", unsupported)
            st.metric("Contradicted Claims", contradicted)

            st.download_button(
                "Download Fact Check Results",
                data=json.dumps(
                    verification_results,
                    indent=4,
                    ensure_ascii=False
                ),
                file_name="fact_check_results.json",
                mime="application/json"
            )

            with st.expander("View Detailed Verification Results"):

                if isinstance(results, list):

                    for i, item in enumerate(results, 1):

                        st.markdown(f"**Claim {i}**")

                        st.write(
                            item.get("claim", "Claim unavailable")
                        )

                        st.write(
                            "Status:",
                            item.get("final_status", "Unknown")
                        )

                        st.write(
                            "Reason:",
                            item.get("reason", "Not available")
                        )

                        st.divider()

                else:
                    st.json(verification_results)

        except Exception as e:

            progress.empty()
            status.error("An error occurred during processing.")
            st.exception(e)

st.divider()

st.caption(
    "AI-generated research should be reviewed against original sources "
    "before making business decisions."
)
