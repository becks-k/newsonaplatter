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
    
class ImportanceLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ConceptCategory(str, Enum):
    EVENT="event"
    ORGANISATION="organisation"
    PERSON="person"
    COUNTRY="country"
    ECONOMIC_INDICATOR="economic indicator"
    MARKET="market"
    INDUSTRY="industry"
    TECHNOLOGY="technology"
    RESOURCE="resource"
    POLICY="policy"
    SOCIAL="social"
    ENVIRONMENT="environment"
    OTHERS = "others"
    
class EvidenceType(str, Enum):
    EXPLICIT = "explicit"
    INFERRED = "inferred"
    
class RelationshipType(str, Enum):
    # Direct
    INCREASES = "increases"
    DECREASES = "decreases"
    ENABLES = "enables"
    ACCELERATES = "accelerates"
    IMPROVES = "improves"
    DISRUPTS = "disrupts"
    DELAYS = "delays"
    RESTRICTS = "restricts"
    
    # Indirect
    INFLUENCES = "influences"
    CONTRIBUTES_TO = "contributes_to"
    MITIGATES = "mitigates"
    
    # Dependent
    DEPENDS_ON = "depends_on"
    REQUIRES = "requires"
    SUPPORTS = "supports"
    
    # Temporal
    PRECEDES = "precedes"
    FOLLOWS = "follows"
    
    # Structural
    AFFECTS = "affects"
    ASSOCIATED_WITH = "associated_with"
    PART_OF = "part_of"
    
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
    
class ExtractedFacts(BaseModel):
    articles: list[ArticleExtraction]


class CausalNode(BaseModel):
    id: str = Field(
        description="A unique identifier for the concept using snake_case. The identifier must be stable and deterministic. For example: 'oil_price', 'interest_rates', 'inflation'."
    )
    label: str = Field(
        description="A human friendly name of the concept that is derived from the article. Use noun phrases only (e.g. 'Oil Prices', 'Oil Supply')."
    )
    category: ConceptCategory = Field(
        description="An appropriate category describing the concept. If there is no appropriate category, classify under 'Others'."
    )
    evidence_type: EvidenceType = Field(
        description="Specify whether the concept is explicitly mentioned in the article (EXPLICIT) or inferred through well established economical, political, technological, scientific or social reasoning (INFERRED). Never mark speculative comments as EXPLICIT."
    )
    
class CausalEdge(BaseModel):
    source: str = Field(
        description="The id of the source node where the causal relationship originates. The source node must exist in the list of nodes."
    )
    target: str = Field(
        description="The id of the target node affected by the source node.The target node must exist in the list of nodes."
    )
    relationship: RelationshipType = Field(
        description="The causal relationship connecting the source node to the target node. Choose exactly one value from the RelationshipType enum."
    )
    confidence: float = Field(
        description="The degree of confidence in the validity of causal relationship. Must be between 0 and 1.\n"
        "1.0 = Universally accepted causal relationship.\n"
        "0.8 = Strongly supported by evidence.\n"
        "0.5 = Plausible but uncertain.\n"
        "Below 0.5 = Weak to no supporting evidence.\n"
    )
    reasoning: str = Field(
        description="Explain in one or two concise sentences why the source node causes the target node. Base the explanation from the article or widely supported domain knowledge. Do not speculate. "
    )
    
class CausalGraph(BaseModel):
    article_id: str = Field(
        description="Unique identifier of article from ingestion pipeline"
    )
    nodes: list[CausalNode] = Field(
        description="A collection of unique concepts representing the important entities, events and inferred concepts from the article."
    )
    edges: list[CausalEdge] = Field(
        description="Causal relationships between nodes. Every edge must reference a valid node id in the nodes list and should form a logical causal chain explaining how the event propagates. "
    )
# Merge ArticleGraph to one EventGraph in future    
class ArticleGraph(BaseModel):
    graphs: list[CausalGraph] = Field(
        description="A list of causal graphs, one graph for each article."
    )
        
class AnalysisUser(BaseModel):
    user_implications: list[str] = Field(
        description="Implications of events based on user interests"
        )