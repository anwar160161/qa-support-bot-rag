import json
import os
from collections import deque
from urllib.parse import urljoin, urldefrag

import requests
from bs4 import BeautifulSoup


START_URL = "https://docs.aws.amazon.com/lambda/latest/dg/welcome.html"
BASE_DOMAIN = "https://docs.aws.amazon.com/lambda/latest/dg/"
MAX_PAGES = 30

HEADERS = {
    "User-Agent": "AWS-Lambda-RAG-Bot/1.0"
}


def clean_text(text: str) -> str:
    """Normalize whitespace."""
    return " ".join(text.split())


def extract_text(html: str) -> str:
    """Extract readable text from page."""
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup([
        "script",
        "style",
        "noscript",
        "header",
        "footer",
        "nav"
    ]):
        tag.decompose()

    main_content = (
        soup.find("main")
        or soup.find("article")
        or soup.find("div", {"id": "main-content"})
        or soup
    )

    text = main_content.get_text(separator=" ", strip=True)

    return clean_text(text)


def get_internal_links(html: str, current_url: str):
    """Get AWS Lambda documentation links only."""
    soup = BeautifulSoup(html, "html.parser")

    links = set()

    for tag in soup.find_all("a", href=True):
        href = tag["href"]

        full_url = urljoin(current_url, href)

        # Remove fragments (#section)
        full_url = urldefrag(full_url).url

        if full_url.startswith(BASE_DOMAIN):
            links.add(full_url)

    return list(links)


def crawl():
    visited = set()
    queue = deque([START_URL])

    crawled_pages = []

    print(f"Starting crawl from: {START_URL}")
    print("-" * 60)

    while queue and len(visited) < MAX_PAGES:

        url = queue.popleft()

        if url in visited:
            continue

        try:
            print(
                f"[{len(visited)+1}/{MAX_PAGES}] Crawling: {url}"
            )

            response = requests.get(
                url,
                headers=HEADERS,
                timeout=15
            )

            response.raise_for_status()

            visited.add(url)

            text = extract_text(response.text)

            if len(text) > 100:
                crawled_pages.append(
                    {
                        "url": url,
                        "content": text
                    }
                )

            links = get_internal_links(
                response.text,
                url
            )

            for link in links:
                if (
                    link not in visited
                    and link not in queue
                ):
                    queue.append(link)

        except Exception as e:
            print(f"Failed: {url}")
            print(f"Reason: {e}")

    os.makedirs("data", exist_ok=True)

    output_file = "data/crawled_content.json"

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            crawled_pages,
            f,
            indent=2,
            ensure_ascii=False
        )

    print("\n" + "=" * 60)
    print(f"Pages Crawled : {len(crawled_pages)}")
    print(f"Pages Visited : {len(visited)}")
    print(f"Output File   : {output_file}")
    print("=" * 60)


if __name__ == "__main__":
    crawl()