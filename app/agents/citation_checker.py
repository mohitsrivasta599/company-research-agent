
import re
from urllib.parse import urlparse


class CitationChecker:

    def check_url(self, cited_url, research_data):

        if not isinstance(cited_url, str) or not cited_url.strip():
            return {
                "status": "INVALID",
                "reason": "Citation URL is empty."
            }

        cited_url = cited_url.strip().rstrip(".,;:)")

        parsed = urlparse(cited_url)

        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            return {
                "status": "INVALID",
                "reason": "Malformed URL."
            }

        retrieved_urls = {
            item.get("url", "").strip().rstrip("/")
            for item in research_data
            if item.get("url")
        }

        if cited_url.rstrip("/") not in retrieved_urls:
            return {
                "status": "INVALID",
                "reason": "URL not found in research data."
            }

        return {
            "status": "URL_MATCHED",
            "reason": "URL exists in research data."
        }

    def audit_report(self, report, research_data):

        source_map = {}

        for item in research_data:
            question = item.get("question", "").lower()

            if "overview" in question:
                prefix = "COM"
            elif "products" in question:
                prefix = "PRO"
            elif "business model" in question:
                prefix = "BUS"
            elif "leadership" in question:
                prefix = "FOU"
            elif "financial" in question:
                prefix = "FUN"
            elif "news" in question:
                prefix = "LAT"
            elif "competitors" in question:
                prefix = "MAJ"
            elif "risks" in question:
                prefix = "RSK"
            else:
                continue

            matching = [
                x for x in research_data
                if prefix == self._get_prefix(x)
            ]

            index = matching.index(item) + 1
            source_map[f"{prefix}-{index}"] = item.get("url")

        source_ids = sorted(set(re.findall(
            r"\b(?:COM|PRO|BUS|FOU|FUN|LAT|MAJ|RSK)-\d+\b",
            report
        )))

        results = []

        for source_id in source_ids:

            url = source_map.get(source_id)

            if not url:
                result = {
                    "status": "INVALID",
                    "reason": "Source ID not found."
                }
            else:
                result = self.check_url(url, research_data)

            results.append({
                "source_id": source_id,
                "url": url,
                **result
            })

        return results

    def _get_prefix(self, item):

        question = item.get("question", "").lower()

        keywords = {
            "overview": "COM",
            "products": "PRO",
            "business model": "BUS",
            "leadership": "FOU",
            "financial": "FUN",
            "news": "LAT",
            "competitors": "MAJ",
            "risks": "RSK"
        }

        for keyword, prefix in keywords.items():
            if keyword in question:
                return prefix

        return None
