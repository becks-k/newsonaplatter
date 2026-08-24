from pydantic import BaseModel, Field
from enum import Enum
from models.extraction_model import ArticleContext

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
        description="Unique identifier of article from ingestion pipeline."
    )
    context: list[ArticleContext] = Field(
        description="Context of article from the related article_id in the ingestion pipeline."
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