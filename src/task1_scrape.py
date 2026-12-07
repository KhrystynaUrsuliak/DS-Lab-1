import re
import requests
from bs4 import BeautifulSoup

try:
    from .utils import save_to_json
except ImportError:
    from utils import save_to_json


def fetch_wikipedia_page(url: str) -> str:
    """Fetch HTML and raise an exception on HTTP failure."""
    response = requests.get(url, timeout=30, headers={"User-Agent": "DS-Lab-1 educational Python project (https://github.com/KhrystynaUrsuliak/DS-Lab-1)"})
    response.raise_for_status()
    return response.text


def extract_title(soup: BeautifulSoup) -> str:
    """Extract the main Wikipedia heading."""
    heading = soup.find("h1", id="firstHeading")
    if heading is None:
        raise ValueError("Wikipedia heading not found")
    return heading.get_text(" ", strip=True)


def extract_first_sentence(soup: BeautifulSoup) -> str:
    """Extract the first sentence from the first non-empty paragraph."""
    for paragraph in soup.find_all("p"):
        for citation in paragraph.select("sup.reference"):
            citation.decompose()
        text = paragraph.get_text(" ", strip=True)
        if text:
            text = re.sub(r"\s+([,.!?;:])", r"\1", text)
            return re.split(r"(?<=[.!?])\s+", text, maxsplit=1)[0]
    raise ValueError("No non-empty paragraph found")


if __name__ == "__main__":
    soup = BeautifulSoup(fetch_wikipedia_page("https://en.wikipedia.org/wiki/Web_scraping"), "html.parser")
    result = {"title": extract_title(soup), "first_sentence": extract_first_sentence(soup)}
    save_to_json(result, "extracted_wikipedia_data.json")
    print(result)
