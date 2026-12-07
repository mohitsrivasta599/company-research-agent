
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from firecrawl import FirecrawlApp


BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env", override=True)


class CompanyWebReader:

    def __init__(self):
        self.client = FirecrawlApp(
            api_key=os.getenv("FIRECRAWL_API_KEY")
        )
        self.last_request_time = 0

    def read_website(self, url):

        # Maintain a gap between requests
        elapsed = time.monotonic() - self.last_request_time
        wait_time = max(0, 7 - elapsed)

        if wait_time > 0:
            print(f"Waiting {wait_time:.1f} seconds...")
            time.sleep(wait_time)

        self.last_request_time = time.monotonic()

        try:
            result = self.client.scrape(
                url,
                formats=["markdown"]
            )

        except Exception as e:

            if "rate limit" in str(e).lower():
                print("Rate limit reached. Retrying after 17 seconds...")
                time.sleep(17)

                self.last_request_time = time.monotonic()

                result = self.client.scrape(
                    url,
                    formats=["markdown"]
                )
            else:
                raise

        if isinstance(result, dict):
            return result.get("markdown", "")

        return getattr(result, "markdown", "")
