# habr2md

**habr2md** is a simple CLI tool to download and convert articles from [Habr](https://habr.com/) — a popular Russian tech blog and knowledge-sharing platform — into clean Markdown.

It:
- extracts only article content
- removes images, galleries and author blocks
- ignores comments
- saves result as `.md` file
- file name is generated from article title

---

## Requirements

- Python 3.10+
- pip

---

## Installation

Create virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install requests beautifulsoup4 markdownify
```

---

## Usage

Run:

```bash
python habr2md.py
```

Paste article URL, for example:

```
https://habr.com/en/companies/postgrespro/articles/988066/
```

Result will be saved to:

```
results/<article-title>.md
```

---

## Project structure

```
habr2md/
├── habr2md.py
├── results/
├── README.md
└── .gitignore
```

---

## Notes

- Parser is adapted for the current Habr layout (`article-formatted-body`)
- Images and galleries are removed
- Output format is Markdown

---

## License

MIT
