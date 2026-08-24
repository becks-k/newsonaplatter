import json
from pathlib import Path

class ArticleRepository:
    
    def get_articles(self):
        file = Path("data/extracted_news.json")
        with open(file, "r") as f:
            return json.load(f)
        
    def get_article(self, id: str):
        data = self.get_articles()
        return next((a for a in data["articles"] if a["id"] == id), None)