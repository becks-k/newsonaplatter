import feed
import ai
import json

if __name__ == "__main__":
    
    preferences = {"BBC": ["Front Page", "Health"], "CNN": ["Business"]}
    news = feed.fetch_news(preferences)
    # print(json.dumps(news))
    
    config = ai.load_config()
    facts = ai.generate_summary(config, news)
    print(facts.model_dump_json(indent=2))
    
    