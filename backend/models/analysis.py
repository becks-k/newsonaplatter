"""Validated contracts for extraction, graph analysis, and delivery."""

from enum import StrEnum
from uuid import UUID

from pydantic import Field, model_validator

from .common import IdentifiedModel, OwnedModel, ScoreMixin, Traceability, json_snapshot


class AnalysisState(StrEnum):
    QUEUED = "queued"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class Fact(IdentifiedModel, Traceability):
    article_id: UUID
    statement: str = Field(min_length=1, max_length=5_000)
    explicit: bool = True
    confidence: float = Field(ge=0.0, le=1.0)


class CausalNode(IdentifiedModel, Traceability):
    article_id: UUID
    label: str = Field(min_length=1, max_length=500)
    node_type: str = Field(min_length=1, max_length=100)
    explicit: bool = True
    confidence: float = Field(ge=0.0, le=1.0)


class CausalEdge(IdentifiedModel, Traceability):
    article_id: UUID
    from_node_id: UUID
    to_node_id: UUID
    relationship: str = Field(min_length=1, max_length=200)
    explicit: bool = False
    confidence: float = Field(ge=0.0, le=1.0)


class CausalGraph(IdentifiedModel, Traceability):
    """Article-local graph with validated node and edge references."""

    article_id: UUID
    nodes: list[CausalNode] = Field(min_length=1)
    edges: list[CausalEdge] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_edge_references(self) -> "CausalGraph":
        node_ids = {node.id for node in self.nodes}
        for edge in self.edges:
            if edge.from_node_id not in node_ids or edge.to_node_id not in node_ids:
                raise ValueError("causal edges must reference nodes in the graph")
        return self


class ReasoningPath(IdentifiedModel, Traceability):
    article_id: UUID
    node_ids: list[UUID] = Field(min_length=2)
    edge_ids: list[UUID] = Field(min_length=1)
    explanation: str = Field(min_length=1, max_length=5_000)
    confidence: float = Field(ge=0.0, le=1.0)


class Implication(IdentifiedModel, Traceability):
    article_id: UUID
    event_id: UUID | None = None
    statement: str = Field(min_length=1, max_length=5_000)
    confidence: float = Field(ge=0.0, le=1.0)
    reasoning_path_id: UUID | None = None


class UserInsight(IdentifiedModel, OwnedModel, Traceability, ScoreMixin):
    implication_id: UUID
    statement: str = Field(min_length=1, max_length=5_000)
    explanation: str = Field(min_length=1, max_length=5_000)
    confidence: float = Field(ge=0.0, le=1.0)
    relevance_score: float = Field(ge=0.0, le=1.0)
    actionability_score: float = Field(ge=0.0, le=1.0)
    suggested_action: str | None = Field(default=None, max_length=2_000)


class AnalysisRun(IdentifiedModel, OwnedModel):
    article_id: UUID
    state: AnalysisState = AnalysisState.QUEUED
    current_stage: str | None = Field(default=None, max_length=100)
    error_code: str | None = Field(default=None, max_length=100)
    error_detail: str | None = Field(default=None, max_length=2_000)
    retry_count: int = Field(default=0, ge=0)
    idempotency_key: str = Field(min_length=1, max_length=200)
    raw_snapshot: dict | None = None

    @model_validator(mode="after")
    def validate_state_details(self) -> "AnalysisRun":
        if self.state == AnalysisState.FAILED and not self.error_code:
            raise ValueError("failed analysis runs require an error_code")
        if self.state != AnalysisState.FAILED and self.error_code:
            raise ValueError("error_code is only valid for failed analysis runs")
        if self.raw_snapshot is not None:
            json_snapshot(self.raw_snapshot)
        return self


class Briefing(IdentifiedModel, OwnedModel):
    insight_ids: list[UUID] = Field(min_length=1)
    generated_for: str = Field(min_length=1, max_length=100)
    status: str = Field(default="ready", pattern="^(queued|ready|failed)$")


class DeliveryLog(IdentifiedModel, OwnedModel):
    briefing_id: UUID
    status: str = Field(pattern="^(queued|sent|failed)$")
    recipient: str = Field(min_length=3, max_length=320)
    error_detail: str | None = Field(default=None, max_length=2_000)
