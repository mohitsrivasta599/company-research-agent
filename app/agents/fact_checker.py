
import re
from agents.citation_checker import CitationChecker
from agents.evidence_checker import EvidenceChecker


class FactChecker:

    def __init__(self):
        self.citation_checker = CitationChecker()
        self.evidence_checker = EvidenceChecker()

    def verify_claim(self, cited_url, evidence, research_data):

        citation_result = self.citation_checker.check_url(
            cited_url,
            research_data
        )

        if citation_result["status"] != "URL_MATCHED":
            return {
                "final_status": "INVALID CITATION",
                "citation": citation_result,
                "evidence": None
            }

        source_content = ""

        for item in research_data:
            if item.get("url", "").strip().rstrip("/") == cited_url.strip().rstrip("/"):
                source_content = item.get("content", "")
                break

        evidence_result = self.evidence_checker.check_evidence(
            evidence,
            source_content
        )

        return {
            "final_status": evidence_result["status"],
            "citation": citation_result,
            "evidence": evidence_result
        }

    def verify_report(self, report, source_map, research_data):

        citation_pattern = r"\b(?:COM|PRO|BUS|FOU|FUN|LAT|MAJ|RSK)-\d+\b"

        results = []

        lines = report.splitlines()

        for line in lines:

            source_ids = list(set(
                re.findall(citation_pattern, line)
            ))

            if not source_ids:
                continue

            # Remove citation IDs and Markdown formatting
            claim = re.sub(citation_pattern, "", line)
            claim = re.sub(r"[*_`#]", "", claim)
            claim = re.sub(r"^\s*[-•]\s*", "", claim)
            claim = claim.strip(" \t|")

            if not claim or len(claim) < 15:
                continue

            claim_results = []

            for source_id in source_ids:

                source_info = source_map.get(source_id, {})
                cited_url = source_info.get("url", "")

                if not cited_url:
                    claim_results.append({
                        "source_id": source_id,
                        "status": "INVALID CITATION",
                        "reason": "URL missing from source map."
                    })
                    continue

                result = self.verify_claim(
                    cited_url,
                    claim,
                    research_data
                )

                claim_results.append({
                    "source_id": source_id,
                    "url": cited_url,
                    "status": result["final_status"],
                    "reason": (
                        result["evidence"]["reason"]
                        if result["evidence"]
                        else result["citation"]["reason"]
                    ),
                    "evidence_quote": (
                        result["evidence"].get("evidence_quote", "")
                        if result["evidence"]
                        else ""
                    )
                })

            statuses = [
                item["status"] for item in claim_results
            ]

            if "SUPPORTED" in statuses:
                final_status = "SUPPORTED"
            elif "CONTRADICTED" in statuses:
                final_status = "CONTRADICTED"
            elif "INVALID CITATION" in statuses:
                final_status = "INVALID CITATION"
            else:
                final_status = "UNSUPPORTED"

            results.append({
                "claim": claim,
                "source_ids": source_ids,
                "final_status": final_status,
                "source_results": claim_results
            })

        return results

