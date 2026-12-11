import json
import pandas as pd
from typing import Dict, Any, List

class DataExporter:
    """Utilities for converting scraped data to exportable formats."""

    @staticmethod
    def to_json(data: Dict[str, Any]) -> str:
        return json.dumps(data, indent=2)

    @staticmethod
    def links_to_csv(links: List[Dict[str, Any]]) -> str:
        if not links:
            return "text,url,is_internal\n"
        df = pd.DataFrame(links)
        return df.to_csv(index=False)

    @staticmethod
    def images_to_csv(images: List[Dict[str, str]]) -> str:
        if not images:
            return "src,alt\n"
        df = pd.DataFrame(images)
        return df.to_csv(index=False)
