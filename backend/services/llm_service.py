import json
import os
from dotenv import load_dotenv
from openai import OpenAI 
from models.extraction_model import ExtractedFacts
from models.causal_model import ArticleGraph
from models.analysis_model import ReasoningPathAll, ArticleAnalysisSet, UserAnalysisSet


# Functions
def load_prompt(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as file:
        return file.read().strip()

def load_config() -> dict:
    load_dotenv()
    
    model = os.getenv("OPENAI_MODEL")
    api_key = os.getenv("OPENAI_APIKEY")
    
    if not api_key:
        raise ValueError("Check that OpenAI API key is loaded.")
    
    return {
        "model": model,
        "api_key": api_key
    }

def generate_summary(config: dict, news:list):
    client = OpenAI(api_key=config.get("api_key"))

    system_prompt = load_prompt("prompts/summarise_system_prompt.txt")
    user_prompt = load_prompt("prompts/summarise_user_prompt.txt") + str(news)
    
    response = client.responses.parse(
        model=config.get("model", ""),
        input=[
            {"role":"system", "content":system_prompt},
            {"role":"user", "content":user_prompt}
        ],
        text_format=ExtractedFacts
    )

    return response.output_parsed

def generate_causal_graph(config: dict, news:list, facts:dict):
    client = OpenAI(api_key=config.get("api_key"))
    
    system_prompt = load_prompt("prompts/causal_system_prompt.txt")
    user_prompt = load_prompt("prompts/causal_user_prompt.txt") + str(news) + str(facts)
        
    response = client.responses.parse(
        model=config.get("model", ""),
        input=[
            {"role":"system", "content":system_prompt},
            {"role":"user", "content":user_prompt}
        ],
        text_format=ArticleGraph
    )

    return response.output_parsed

def generate_reasoning_paths(config:dict, graph):
    client = OpenAI(api_key=config.get("api_key"))
        
    system_prompt = load_prompt("prompts/reasoning_system_prompt.txt")
    user_prompt = load_prompt("prompts/reasoning_user_prompt.txt") + str(graph)
        
    response = client.responses.parse(
        model=config.get("model", ""),
        input=[
            {"role":"system", "content":system_prompt},
            {"role":"user", "content":user_prompt}
        ],
        text_format=ReasoningPathAll
    )
    
    return response.output_parsed

def generate_article_analysis(config:dict, facts, reasoning_paths):
    client = OpenAI(api_key=config.get("api_key"))
        
    system_prompt = load_prompt("prompts/article_analysis_system_prompt.txt")
    user_prompt = load_prompt("prompts/article_analysis_user_prompt.txt") + str(facts) + str(reasoning_paths)
        
    response = client.responses.parse(
        model=config.get("model", ""),
        input=[
            {"role":"system", "content":system_prompt},
            {"role":"user", "content":user_prompt}
        ],
        text_format=ArticleAnalysisSet
    )
    
    return response.output_parsed

def generate_user_analysis(config:dict, article_analysis, user_profile):
    client = OpenAI(api_key=config.get("api_key"))
        
    system_prompt = load_prompt("prompts/user_analysis_system_prompt.txt")
    user_prompt = load_prompt("prompts/user_analysis_user_prompt.txt") + str(article_analysis) + str(user_profile)
        
    response = client.responses.parse(
        model=config.get("model", ""),
        input=[
            {"role":"system", "content":system_prompt},
            {"role":"user", "content":user_prompt}
        ],
        text_format=UserAnalysisSet
    )
     
    return response.output_parsed

if __name__ == "__main__":
    print('Hello')