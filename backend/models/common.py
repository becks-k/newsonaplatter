"""Shared contract primitives for the news analysis domain."""

from datetime import datetime, timezone
from typing import Any
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ContractModel(BaseModel):
    """Base model with strict, serializable API-contract behavior."""

    model_config = ConfigDict(extra="forbid", use_enum_values=True)


class OwnedModel(ContractModel):
    """Base model for records owned by a user."""

    user_id: UUID


class IdentifiedModel(ContractModel):
    """Base model for persisted records with stable identifiers."""

    id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ScoreMixin(ContractModel):
    """Shared bounded score fields."""

    score: float = Field(ge=0.0, le=1.0)


class Traceability(ContractModel):
    """Metadata required to explain an LLM-generated result."""

    source_article_ids: list[UUID] = Field(min_length=1)
    model_version: str = Field(min_length=1, max_length=100)
    prompt_version: str = Field(min_length=1, max_length=100)


def validate_non_empty_strings(values: list[str]) -> list[str]:
    """Reject blank values while preserving the caller's ordering."""

    cleaned = [value.strip() for value in values]
    if any(not value for value in cleaned):
        raise ValueError("values must not contain blank strings")
    return cleaned


def json_snapshot(value: dict[str, Any]) -> dict[str, Any]:
    """Return a validated JSON object placeholder for raw structured output."""

    if not isinstance(value, dict):
        raise TypeError("snapshot must be a JSON object")
    return value
