import httpx
from bs4 import BeautifulSoup
from typing import Dict, Any, List
from urllib.parse import urljoin, urlparse

class WebScraper:
    """Asynchronous Web Scraper for extracting web metadata, links, images, and tables."""

    def __init__(self, timeout: float = 10.0, user_agent: str = None):
        self.headers = {
            "User-Agent": user_agent or "Mozilla/5.0 (Windows NT 10.0; Win64; x64) WebScraperStudio/1.0"
        }
        self.timeout = timeout

    async def scrape(self, url: str) -> Dict[str, Any]:
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        async with httpx.AsyncClient(headers=self.headers, timeout=self.timeout, follow_redirects=True) as client:
            response = await client.get(url)
            response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        domain = urlparse(url).netloc

        # Extract Page Title
        title = soup.title.string.strip() if soup.title and soup.title.string else "N/A"

        # Extract Meta Description
        meta_desc = "N/A"
        desc_tag = soup.find("meta", attrs={"name": "description"}) or soup.find("meta", attrs={"property": "og:description"})
        if desc_tag and desc_tag.get("content"):
            meta_desc = desc_tag["content"].strip()

        # Extract Headings
        headings = {}
        for level in ["h1", "h2", "h3"]:
            headings[level] = [h.get_text(strip=True) for h in soup.find_all(level) if h.get_text(strip=True)]

        # Extract Links
        links: List[Dict[str, Any]] = []
        for a in soup.find_all("a", href=True):
            href = a["href"]
            full_url = urljoin(url, href)
            text = a.get_text(strip=True) or "[No Text]"
            links.append({
                "text": text,
                "url": full_url,
                "is_internal": urlparse(full_url).netloc == domain
            })

        # Extract Images
        images: List[Dict[str, str]] = []
        for img in soup.find_all("img", src=True):
            src = urljoin(url, img["src"])
            alt = img.get("alt", "").strip() or "[No Alt Text]"
            images.append({"src": src, "alt": alt})

        # Extract Tables
        tables: List[Dict[str, Any]] = []
        for i, table in enumerate(soup.find_all("table")):
            rows = []
            for tr in table.find_all("tr"):
                cells = [td.get_text(strip=True) for td in tr.find_all(["th", "td"])]
                if cells:
                    rows.append(cells)
            if rows:
                tables.append({"index": i + 1, "rows": rows})

        return {
            "url": url,
            "status_code": response.status_code,
            "title": title,
            "meta_description": meta_desc,
            "headings": headings,
            "links_count": len(links),
            "links": links[:100],  # Cap sample view to top 100
            "images_count": len(images),
            "images": images[:100],
            "tables_count": len(tables),
            "tables": tables
        }
