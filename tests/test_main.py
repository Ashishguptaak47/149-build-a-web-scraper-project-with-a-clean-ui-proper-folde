import pytest
from fastapi.testclient import TestClient
from main import app
from scraper.engine import WebScraper
from scraper.exporter import DataExporter

client = TestClient(app)

def test_homepage():
    response = client.get("/")
    assert response.status_code == 200
    assert "Web Scraper Studio" in response.text

def test_data_exporter_json():
    sample_data = {"title": "Test Title", "url": "https://example.com"}
    res = DataExporter.to_json(sample_data)
    assert "Test Title" in res

def test_data_exporter_csv():
    links = [{"text": "Example", "url": "https://example.com", "is_internal": True}]
    csv_output = DataExporter.links_to_csv(links)
    assert "Example" in csv_output
    assert "https://example.com" in csv_output

def test_scraper_initialization():
    scraper = WebScraper(timeout=5.0)
    assert scraper.timeout == 5.0
    assert "User-Agent" in scraper.headers
