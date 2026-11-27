"""User profile and personalization contracts."""

from datetime import time
from uuid import UUID

from pydantic import Field, field_validator

from .common import IdentifiedModel, OwnedModel, validate_non_empty_strings


class UserProfile(IdentifiedModel):
    display_name: str = Field(min_length=1, max_length=200)
    email: str = Field(min_length=3, max_length=320)
    location: str | None = Field(default=None, max_length=200)
    profession: str | None = Field(default=None, max_length=200)
    industry: str | None = Field(default=None, max_length=200)


class UserPreferences(OwnedModel):
    source_ids: list[UUID] = Field(default_factory=list)
    topic_ids: list[UUID] = Field(default_factory=list)
    interests: list[str] = Field(default_factory=list, max_length=50)
    goals: list[str] = Field(default_factory=list, max_length=20)
    location: str | None = Field(default=None, max_length=200)
    profession: str | None = Field(default=None, max_length=200)
    industry: str | None = Field(default=None, max_length=200)

    @field_validator("interests", "goals")
    @classmethod
    def clean_terms(cls, values: list[str]) -> list[str]:
        return validate_non_empty_strings(values)


class DigestPreferences(OwnedModel):
    enabled: bool = False
    frequency: str = Field(default="daily", pattern="^(daily|selected_weekdays)$")
    weekdays: list[int] = Field(default_factory=list, max_length=7)
    send_time: time = time(8, 0)
    timezone: str = Field(default="UTC", min_length=1, max_length=100)

    @field_validator("weekdays")
    @classmethod
    def validate_weekdays(cls, values: list[int]) -> list[int]:
        if any(day < 0 or day > 6 for day in values):
            raise ValueError("weekdays must use ISO weekday indexes from 0 through 6")
        if len(values) != len(set(values)):
            raise ValueError("weekdays must not contain duplicates")
        return values
