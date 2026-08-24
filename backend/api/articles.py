from fastapi import APIRouter
from services.article_service import ArticleService
from models.article_model import ArticleResponse, Article

router = APIRouter(prefix="/v1", tags=["Articles"])
service = ArticleService()

# GET all articles
@router.get("/articles")
def get_all_articles():
    return service.get_articles()

# GET article by id
@router.get("/article/{id}")
def get_article(id: str):
    return service.get_article(id)

# app = FastAPI()

# @app.get("/")
# async def root():
#     return {"message": "Hello World"}


# @app.get("/hello/{name}")
# def hello(name:str):
#     return {"message":f"Hello {name}!"}