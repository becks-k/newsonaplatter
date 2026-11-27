"""Canonical event and article-clustering contracts."""

from datetime import datetime
from uuid import UUID

from pydantic import Field

from .common import IdentifiedModel


class Event(IdentifiedModel):
    name: str = Field(min_length=1, max_length=500)
    event_type: str = Field(min_length=1, max_length=100)
    first_published_at: datetime
    last_published_at: datetime
    key_entity_ids: list[UUID] = Field(default_factory=list)


class EventArticle(IdentifiedModel):
    event_id: UUID
    article_id: UUID
    similarity_score: float = Field(ge=0.0, le=1.0)
