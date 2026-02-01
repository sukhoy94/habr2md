import os
import re
import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"\s+", "-", text)
    return text.strip("-")


url = input("Please provide article link from HABR: ").strip()

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# nowy layout Habr
article = soup.select_one("#post-content-body .article-formatted-body")
if not article:
    raise Exception("Content for article was not found")

# tytuł
title_tag = soup.find("h1")
title = title_tag.get_text(strip=True) if title_tag else "article"

filename = slugify(title) + ".md"

# usuwamy obrazki, galerie, persony
for tag in article.find_all(["img", "figure", "svg"]):
    tag.decompose()

for tag in article.select(".persona"):
    tag.decompose()

# HTML -> Markdown
html_content = str(article)
markdown_text = md(html_content)

# folder wynikowy
output_dir = "results"
os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(output_dir, filename)

with open(output_path, "w", encoding="utf-8") as f:
    f.write(f"# {title}\n\n")
    f.write(markdown_text)

print(f"Saved to: {output_path}")
