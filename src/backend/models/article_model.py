from pydantic import BaseModel

class Article(BaseModel):
    id: str
    title: str
    summary: str
    
class ArticleResponse(BaseModel):
    articles: list[Article]