import feed
import ai
import json
import helper

if __name__ == "__main__":
    
    preferences = {"BBC": ["World"], "CNN": ["Technology"]}
    news = feed.fetch_news(preferences, 1)
    helper.write_to_json("data/news.json", news)
    
    # news = helper.read_from_json("data/news.json")
    
    config = ai.load_config()
    facts = ai.generate_summary(config, news)
    helper.write_to_json("data/extracted_news.json", facts)
    
    # facts = helper.read_from_json("data/extracted_news.json")
    
    graph = ai.generate_implications(config, news, facts)
    helper.write_to_json("data/graph.json", graph)
    
    