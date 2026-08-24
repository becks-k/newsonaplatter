import services.feed_service as feed_service
import services.llm_service as llm_service
import json
import utils.helper as helper
from fastapi import FastAPI
from api.articles import router as article_router
from api.user import router as user_router


app = FastAPI()
app.include_router(article_router)
app.include_router(user_router)

# if __name__ == "__main__":
    
    
    # Load user profile
    # user_profile = helper.read_from_json("data/user_profile.json") 
    # preferences = {"BBC": ["Business", "Technology", "World"]}
    
    # Fetch news from RSS feed
    # news = feed.fetch_news(preferences, 1)
    # helper.write_to_json("data/news.json", news)
    # news = helper.read_from_json("data/news.json")
    
    
    # Generate news summary
    # config = llm_service.load_config()
    # facts = ai.generate_summary(config, news)
    # helper.write_to_json("data/extracted_news.json", facts)
    # facts = helper.read_from_json("data/extracted_news.json")
    
    # Generate causal graph
    # graph = ai.generate_causal_graph(config, news, facts)
    # helper.write_to_json("data/graph.json", graph)
    # graph = helper.read_from_json("data/graph.json")
    
    # Generate reasoning path
    # reasoning_paths = ai.generate_reasoning_paths(config, graph)
    # helper.write_to_json("data/reason.json", reasoning_paths)
    # reasoning_paths = helper.read_from_json("data/reason.json")
    
    # Generate global analysis
    # article_analysis = ai.generate_article_analysis(config, facts, reasoning_paths)
    # helper.write_to_json("data/article_analysis.json", article_analysis)
    # article_analysis = helper.read_from_json("data/article_analysis.json")
    
    # Generate personalised analysis
    # user_analysis = llm_service.generate_user_analysis(config, article_analysis, user_profile)
    # helper.write_to_json("data/user_analysis.json", user_analysis)
    
    