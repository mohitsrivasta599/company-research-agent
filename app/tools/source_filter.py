
from urllib.parse import urlparse


class SourceFilter:

    TRUSTED_DOMAINS = [
        "ril.com",
        "relianceindustries.com",
        "bseindia.com",
        "nseindia.com",
        "sebi.gov.in",
        "mca.gov.in",
        "reuters.com",
        "bloomberg.com",
        "economictimes.indiatimes.com",
        "livemint.com",
        "business-standard.com",
        "moneycontrol.com"
    ]

    def evaluate_source(self, url):

        domain = urlparse(url).netloc.lower()
        domain = domain.removeprefix("www.")

        is_trusted = any(
            domain == trusted or domain.endswith("." + trusted)
            for trusted in self.TRUSTED_DOMAINS
        )

        if is_trusted:
            return {
                "status": "PREFERRED",
                "reason": "Domain is in the preferred source list."
            }

        return {
            "status": "REVIEW_REQUIRED",
            "reason": "Domain is not in the preferred source list."
        }
