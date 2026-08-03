from pydantic import BaseModel, Field
from enum import Enum

class EventType(str, Enum):
    GEOPOLITICS = "Geopolitics"
    POLITICS = "Politics"
    BUSINESS = "Business"
    ECONOMY = "Economy"
    TECHNOLOGY = "Technology"
    AI = "Artificial Intelligence"
    HEALTHCARE = "Healthcare"
    SCIENCE = "Science"
    CLIMATE = "Climate"
    ENERGY = "Energy"
    CYBERSECURITY = "Cybersecurity"
    FINANCE = "Finance"
    NATURAL_DISASTER = "Natural Disaster"
    TRANSPORTATION = "Transportation"
    LAW = "Law"
    SPORTS = "Sports"
    ENTERTAINMENT = "Entertainment"
    OTHERS = "Others"

class ArticleContext(BaseModel):
    primary_event: str = Field(
        description="Describe the core event in a single, neutral sentence of no more than 50 words. Focus only on the primary event and ignore supporting details. This description should be stable event if different news sources report the same event."
        )
    event_type: list[EventType] = Field(
        description="Classify the events covered in the article using one or more of the following categories in the list. If the event does not fall into any of the categories, classify it under others."
        
        )
    countries: list[str] = Field(
        description="List every country explicitly involved in the event. Use official country names only. Do not infer countries that are not mentioned."
        )
    key_actors: list[str] = Field(
        description="List all significant named key actors mentioned in the article. Include companies, government agencies, organizations, public figures, products and technologies. Do not include generic nouns or countries."
        )
    industries: list[str] = Field(
        description="List all industries that are directly affected by the event. Use standard industry names such as:\n"
        "Semiconductors\n"
        "Transportation\n"
        "Health\n"
        "Technology\n"
        "Manufacturing\n"
        "Financial Services\n"
        "Agriculture\n"
        "Energy\n"
        )
    topics: list[str] = Field(
        description="List 3 - 8 high level topics covered in the article. Examples include:\n"
        "Artificial Intelligence\n"
        "Inflation\n"
        "Interest Rates\n"
        "Supply Chains\n"
        "Climate Change\n"
        "National Security\n"
        "Trade\n"
        "Cybersecurity\n"
        "Electric Vehicles\n"
        "Space Exploration"
        )
    
class ArticleExtraction(BaseModel):
    id: str = Field(
        description="Unique identifier from ingestion pipeline."
    )
    title: str = Field(
        description="Original article headline without modification."
        )
    summary: str = Field(
        description="Write a factual executive summary of the article. Capture the main events, key entities involved, what happened, the reason the event occurred if explicitly stated and the immediate outcome or consequences. Exclude opinions, speculation marketing language or minute details unless essential to understanding the event."
        )
    url: str = Field(description="Link to article")
    context: list[ArticleContext]
    
    
class ExtractedFacts(BaseModel):
    articles: list[ArticleExtraction]