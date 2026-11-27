"""Feed, topic, and normalized article contracts."""

from datetime import datetime
from uuid import UUID

from pydantic import AnyHttpUrl, Field

from .common import IdentifiedModel, OwnedModel


class FeedSource(IdentifiedModel):
    name: str = Field(min_length=1, max_length=200)
    url: AnyHttpUrl
    publisher: str = Field(min_length=1, max_length=200)
    enabled: bool = True


class FeedTopic(IdentifiedModel):
    name: str = Field(min_length=1, max_length=100)
    slug: str = Field(min_length=1, max_length=100, pattern=r"^[a-z0-9-]+$")


class Article(IdentifiedModel):
    canonical_url: AnyHttpUrl
    title: str = Field(min_length=1, max_length=500)
    summary: str | None = Field(default=None, max_length=10_000)
    content: str | None = Field(default=None, max_length=200_000)
    source_id: UUID
    topic_ids: list[UUID] = Field(default_factory=list)
    published_at: datetime
    ingested_at: datetime
    content_hash: str | None = Field(default=None, max_length=128)
