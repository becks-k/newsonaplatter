import feedparser
from newspaper import Article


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

preferences = {"BBC": ["Front Page", "Business"], "CNN": ["Business"]}

def fetch_news(preferences: dict):
    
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


fetch_news(preferences)


    
# feed_url = "http://newsrss.bbc.co.uk/rss/newsonline_uk_edition/front_page/rss.xml"
# feed = feedparser.parse(feed_url)


# for entry in feed.entries[:2]:
#     print(f"Title: {entry['title']}")
#     print(f"Summary: {entry['summary']}")
#     print(f"Link: {entry['link']}")
    
#     try:
#         article = Article(entry.link)
#         article.download()
#         article.parse()
        
#         print(f"Snippet of article: {article.text[:1000]}")
        
#     except Exception as e:
#         print(f"Could not extract text: {e}")
    
#     print(f"===============================================")

    

# print(len(feed.entries))
# print(feed.feed.title)
# print(feed.feed.link)
# print(feed.entries)