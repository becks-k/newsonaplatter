from pydantic import BaseModel, Field
from enum import Enum
from models.extraction_model import ArticleContext

class ReasoningStep(BaseModel):
    source: str = Field(
        description= "The id of the source node from the graph where this causal transition originates. The source node must exist in the graph and represent the cause or preceding condition in this reasoning step. Do not create or modify node ids."
    )
    relationship: str = Field(
        description="The causal relationship connecting the source node to the target node. This value must exactly match the corresponding relationship defined in the graph. Do not infer or alter relationship types."
    )
    target: str = Field(
        description="The id of the target node from the graph that is affected by the source node. The target node must exist in the graph and represent the direct outcome of this reasoning step. Do not create or modify node ids."
    )

class ReasoningPath(BaseModel):
    path_id: str = Field(
        description="Generate a unique identifier for the reasoning path. The identifier should be 10 alphanumerical characters long. This field lets downstream processing ank, merge, and explain individual reasoning paths across articles."
    )
    # For future implementation
    # event_id: str = Field(
        #description="The unique identifier of the event represented by this reasoning path. All reasoning paths describing the same real-world event must share the same event_id, regardless of the number of source articles. For the current implementation where each article represents a single event, the event_id may be identical to the article_id. This field provides traceability and supports future event clustering across multiple news sources."
    # )
    title: str = Field(
        description="A concise, descriptive title summarising the primary causal narrative represented by this reasoning path. The title should describe the overall chain of events rather than a single node. Examples include 'Oil Supply Shock', 'AI Adoption Growth', 'Interest Rate Transmission', or 'Supply Chain Disruption'."
    )
    path: list[ReasoningStep] = Field(
        description="An ordered sequence of connected reasoning chains representing the principal causal narrative through the graph. Each ReasoningStep must reference an existing directed edge in the graph, with the target node of one chain matching the source node of the next chain. The sequence must begin with the originating event or condition and terminate at the most significant downstream consequence. Do not include disconnected, duplicate or cyclic reasoning chains."
    )
    terminal_outcome: str = Field(
        description="The id of the final node reached by this reasoning path, representing the most significant downstream consequence of the causal narrative. This node must be the target of the last ReasoningStep in the path."
    )
    confidence: float = Field(
        description="A confidence score between 0.0 and 1.0 representing how accurately this reasoning path  reflects the causal relationships defined in the graph. Consider the confidence of the individual ReasoningStep as well as the completeness and coherence of the overall causal narrative."
    )
    importance: float = Field(
        description="A score between 0.0 and 1.0 indicating the strategic significance of this reasoning path relative to other reasoning paths in the same graph. Assign higher scores to paths that explain the primary event, have broader downstream consequences, affect multiple domains or are likely to have the greatest real world impact. This score is used to rank reasoning paths."
    )
    
class ReasoningPathSet(BaseModel):
    article_id: str = Field(
        description="The unique identifier of the source article from which this set of reasoning paths were derived. This field provides traceability between the reasoning paths and the original article."
    )
    context: ArticleContext = Field(
        description="Context of the source article from which this set of reasoning paths were derived. This field preserves the article context for downstream global and user personalised analysis."
    )
    paths: list[ReasoningPath] 
    

class ReasoningPathAll(BaseModel):
    all_paths: list[ReasoningPathSet]

class ArticleImplication(BaseModel):
    title: str = Field(
        description="A concise, descriptive title summarising the primary strategic implication derived from one or more reasoning paths. The title should state the downstream consequence rather than restating the event itself. Examples include 'Rising Energy Costs', 'Supply Chain Disruption'."
    )
    implication: str = Field(
        description="A concise explanation describing why the verified reasoning paths matter from a global perspective.The implication must be derived only from the supplied reasoning paths within the same article and must not introduce unsupported events, causal relationships, or speculation. Where multiple reasoning paths converge on the same outcome, synthesise them into a single coherent implication."
    )
    supporting_paths: list[str] = Field(
        description="The unique identifiers of the reasoning paths that support this implication. Every path id must exist in the supplied ReasoningPaths for the same article. Include all reasoning paths that materially contribute to this implication to maintain full traceability from the implication back to the underlying causal reasoning."
    )
    affected_domains: list[str] = Field(
        description= "The domains that are significantly affected by this implication. Select only domains that are directly supported by the reasoning paths. Examples include Economy, Financial Markets, Technology, Energy, Healthcare, Environment, Supply Chains, Public Policy, Security, Society, and International Relations."
    )
    confidence: float = Field(
        description="A confidence score between 0.0 and 1.0 indicating how strongly the supplied reasoning paths support this implication. Consider the confidence of the supporting reasoning paths, the strength of their causal evidence, and the consistency of the overall causal narrative. Higher scores indicate greater confidence that the implication accurately reflects the event."
    )
    importance: float = Field(
        description="A score between 0.0 and 1.0 representing the strategic significance of this implication relative to other implications derived from the same article. Assign higher scores to implications with broader downstream consequences, cross-domain impact, or greater potential to influence global events, industries, economies, or societies. This score is used to rank implications within the article."
    )
    
class ArticleAnalysis(BaseModel):
    article_id: str = Field(
        description="The unique identifier of the source article being analysed. This identifier must correspond to the original article and is used to maintain traceability between the article, its reasoning paths, and its derived implications."
    )
    context: ArticleContext = Field(
        description="Context of the source article from which implications were derived. This field will preserves the article context for downstream user analysis and personalisation."
    )
    summary: str = Field(
        description="Summary of the article taken from the news json."
    )
    implications: list[ArticleImplication] = Field(
        description="The ranked list of strategic implications derived from the article's reasoning paths. Each implication should represent a distinct downstream consequence of the event and be fully supported by one or more reasoning paths from the same article."
    )
    
class ArticleAnalysisSet(BaseModel):
    analysis_set: list[ArticleAnalysis]
    
# For future implementation
# class CrossArticleImplication(BaseModel):
#     title: str = Field(
#         description="A concise descriptive title summarising the global implications based on the reasoning paths extracted from the graph."
#     )
#     explanation: str
#     affected_domains: list[str]
#     supporting_nodes: list[str]
    
# class CrossArticleAnalysis(BaseModel):
#   global_insights: list[CrossArticleImplication]

class SuggestedAction(BaseModel):
    action: str = Field(
        description="A concise practical recommendation describing a specific action the user may consider taking in reponse to the personalised implication. Recommendations should be actionable, realistic and directly relevant to the user context."
    )
    rationale: str = Field(
        description="A brief description suggesting why the recommended action is appropriate to the user. The rationale must reference the personalised implication and relevant aspects of the user profile without introducing unsupported assumptions."
    )
    priority: float = Field(
        description="A score between 0.0 and 1.0 indicating how worthwhile it is for the user to consider the recommended action. Consider the relevance of the personalised implication, the potential benefit of acting and the urgency of the situation. Higher scores indicate higher priority."
    )
    
     
class UserImplication(BaseModel):
    title: str = Field(
        description="A concise, descriptive title summarising the personalised implication for the user. The title should describe the consequence to the user rather than state the event itself. Examples include 'Higher Oil Prices', 'Potential Investment Opportunity' or 'Growing Demand for AI Software Engineers'."
    )
    explanation: str = Field(
        description="A concise explanation (1-2 sentences) describing why this implication matters specifically to the user. Do not restate the news article or global implication. Focus on the user's circumstances, explaining the potential impact on their goals, finances, career, interests or planned activities."
    )
    suggested_actions: list[SuggestedAction] = Field(
        description="A ranked list of practical actions the user may consider in response to the personalised implication. Each action must be directly tied to the user's profile and describe a specific decision, preparation, or opportunity. Do not suggest generic monitoring or information-gathering activities unless they support a concrete upcoming decision. Return an empty list if no meaningful action exists."
    )
    supporting_implication: list[str] = Field(
        description="The title of the ArticleImplications that support this personalised implication. Every referenced ArticleImplication must exist within the supplied ArticleAnalysisSet. This field maintains traceability between personalised insights and underlying global implications."
    )
    relevance_score: float = Field(
        description="A score between 0.0 and 1.0 indicating how relevant the implication is to the user. Consider user's profile location, profession, goals, investments, interests and other supplied context. Higher scores indicate greater personal relevance."
    )
    
class UserAnalysis(BaseModel):
    article_id: str = Field(
        description="The unique identifier of the source article. This identifier must match the article_id in the ArticleAnalysisSet and is used to maintain traceability between the article, its global implications and the resulting personalised insights."
    )
    personalised_insights: list[UserImplication]= Field(
        description="The ranked list of UserImplications based on relevance score. Include only implications that have meaningful relevance to the supplied user context. Rank the list in decreasing order of relevance_score."
    )
    
class UserAnalysisSet(BaseModel):
    user_analysis_set: list[UserAnalysis]
    