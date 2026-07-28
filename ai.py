import json
import os
from dotenv import load_dotenv
from openai import OpenAI 
import model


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
        model=config.get("model"),
        input=[
            {"role":"system", "content":system_prompt},
            {"role":"user", "content":user_prompt}
        ],
        text_format=model.ExtractedFacts
    )

    return response.output_parsed

def generate_implications(config: dict, news:list, facts:dict):
    client = OpenAI(api_key=config.get("api_key"))
    
    system_prompt = load_prompt("prompts/causal_system_prompt.txt")
    user_prompt = load_prompt("prompts/causal_user_prompt.txt") + str(news) + str(facts)
        
    response = client.responses.parse(
        model=config.get("model"),
        input=[
            {"role":"system", "content":system_prompt},
            {"role":"user", "content":user_prompt}
        ],
        text_format=model.ArticleGraph
    )

    return response.output_parsed

    

# config = load_config()
# facts = generate_summary(config, news)
# print(facts.model_dump_json(indent=2))
