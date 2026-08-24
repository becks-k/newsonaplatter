from repositories.article_repository import ArticleRepository
from models.article_model import ArticleResponse, Article
from fastapi import HTTPException

class ArticleService:
    def __init__(self):
        self.repository = ArticleRepository()
    
    def get_articles(self):
        data = self.repository.get_articles()
        return ArticleResponse.model_validate(data) 
    
    def get_article(self, id: str):
        article = self.repository.get_article(id)
        if article is None:
            raise HTTPException(status_code=404, detail="Article not found")
        return Article.model_validate(article)