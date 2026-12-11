from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, Response
from fastapi.templating import Jinja2Templates
import uvicorn

from scraper.engine import WebScraper
from scraper.exporter import DataExporter

app = FastAPI(title="Web Scraper Studio", version="1.0.0")
templates = Jinja2Templates(directory="templates")
scraper = WebScraper()

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "result": None, "error": None})

@app.post("/scrape", response_class=HTMLResponse)
async def scrape_site(request: Request, url: str = Form(...)):
    try:
        result = await scraper.scrape(url)
        return templates.TemplateResponse("index.html", {"request": request, "result": result, "error": None, "url": url})
    except Exception as e:
        return templates.TemplateResponse("index.html", {"request": request, "result": None, "error": str(e), "url": url})

@app.post("/api/scrape")
async def api_scrape(url: str):
    try:
        return await scraper.scrape(url)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/export/csv")
async def export_csv(data_type: str = Form(...), url: str = Form(...)):
    try:
        result = await scraper.scrape(url)
        if data_type == "links":
            csv_data = DataExporter.links_to_csv(result.get("links", []))
            filename = "scraped_links.csv"
        elif data_type == "images":
            csv_data = DataExporter.images_to_csv(result.get("images", []))
            filename = "scraped_images.csv"
        else:
            raise HTTPException(status_code=400, detail="Invalid data type requested.")

        return Response(
            content=csv_data,
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
