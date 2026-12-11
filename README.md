# Web Scraper Studio

A modern, responsive Web Scraper application built with Python, FastAPI, BeautifulSoup4, and Tailwind CSS.

## Features
- **Metadata Extraction**: Scraping of Title, Meta Description, Headings (H1-H3).
- **Media & Links**: Extracts internal and external links, plus page images with alt text.
- **Table Data Extraction**: Automatically detects HTML tables and converts content to tabular format.
- **Export Capabilities**: Export extracted links or images directly to CSV, or inspect structured JSON.
- **Clean UI**: Responsive, modern web frontend powered by Tailwind CSS.
- **REST API Endpoint**: Programmatic access to the scraper engine via `/api/scrape`.

## Project Structure
```
. 
├── main.py              # Application entry point & FastAPI routes
├── scraper/             # Core scraping engine & exporter modules
│   ├── __init__.py
│   ├── engine.py
│   └── exporter.py
├── templates/           # HTML templates (Jinja2 + Tailwind CSS)
│   └── index.html
├── tests/               # Unit tests
│   ├── __init__.py
│   └── test_main.py
├── requirements.txt     # Dependencies
└── .gitignore
```

## Quickstart

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the server:**
   ```bash
   python main.py
   ```

3. **Open application:**
   Navigate to `http://localhost:8000` in your web browser.

## Running Tests
```bash
pytest
```
