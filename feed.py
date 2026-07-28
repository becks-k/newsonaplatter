import feedparser
from newspaper import Article
import json
import uuid


# RSS Feed Url
NEWS_FEEDS = {
    "BBC": {
        "Front Page": "http://newsrss.bbc.co.uk/rss/newsonline_uk_edition/front_page/rss.xml",
        "Business": "http://newsrss.bbc.co.uk/rss/newsonline_uk_edition/business/rss.xml",
        "Health": "http://newsrss.bbc.co.uk/rss/newsonline_uk_edition/health/rss.xml",
        "Technology": "http://newsrss.bbc.co.uk/rss/newsonline_uk_edition/technology/rss.xml",
        "World": "http://newsrss.bbc.co.uk/rss/newsonline_uk_edition/world/rss.xml"
    },
    "CNN": {
        "Business": "https://rss.app/feeds/eLZNH5frrO5LN0op.xml",
        "World": "https://rss.app/feeds/xKp89YN7bX4NRDcK.xml",
        "Health": "https://rss.app/feeds/u7CRDgggs8o7sK1O.xml",
        "Technology": "https://rss.app/feeds/gppYJZ4FaYLSSIII.xml"
    }
}


def fetch_news_test(preferences: dict):
    
    extracted_news = list()
    
    for source, topics in preferences.items():
        print(f"Checking source: {source}")
            
        for topic in topics:
            feed_url = NEWS_FEEDS[source][topic]
            feed = feedparser.parse(feed_url)
            
            for entry in feed.entries[:2]:
                print(f"Title: {entry['title']}")
                print(f"Summary: {entry['summary']}")
                print(f"Link: {entry['link']}")
                
    
            try:
                article = Article(entry.link)
                article.download()
                article.parse()
                print(f"Snippet of article: {article.text[:300]}")
        
            except Exception as e:
                print(f"Could not extract text: {e}")
    
            print(f"--------------------------------------------------------------------------------")

    return extracted_news


def fetch_news(preferences: dict, max_articles: int) -> list:
    extracted_news = list()
    id = 0
    
    for source, topics in preferences.items():
        print(f"Checking source: {source}")
          
        for topic in topics:
            feed_url = NEWS_FEEDS[source][topic]
            feed = feedparser.parse(feed_url)
            print(f"Fetching from {source}: {topic}...")
            
            for entry in feed.entries[:max_articles]:
                if "/video/" in entry.get("link"):
                    print(f"Skipping video (URL): {entry.get("link")}")
                    continue
                
                news = dict() 
                news["id"] = str(uuid.uuid4())
                news["source"] = source
                news["category"] = topic
                news["title"] = entry.get("title", "")
                news["summary"] = entry.get("summary", "")
                news["link"] = entry.get("link", "")
                
                try:
                    article = Article(entry.link)
                    article.download()
                    article.parse()
                    news["article"] = article.text
                    
                except Exception as e:
                    print(f"Could not extract text: {e}")
                    news["article"] = ""
    
                extracted_news.append(news)
        
    return extracted_news

# preferences = {"BBC": ["Front Page", "Business"], "CNN": ["Business"]}
# news = fetch_news(preferences)
# formatted_news = json.dumps(news, indent=4, ensure_ascii=False)
# print(formatted_news)

# fetch_news_test(preferences)