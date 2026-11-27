"""HTTP request and response contracts for the Phase 1 API surface."""

from uuid import UUID

from pydantic import Field

from backend.models.analysis import AnalysisRun, Briefing, UserInsight
from backend.models.articles import Article
from backend.models.common import ContractModel
from backend.models.user import DigestPreferences, UserPreferences, UserProfile


class UserProfileResponse(UserProfile):
    pass


class UserPreferencesResponse(UserPreferences):
    pass


class UserPreferencesRequest(ContractModel):
    source_ids: list[UUID] = Field(default_factory=list)
    topic_ids: list[UUID] = Field(default_factory=list)
    interests: list[str] = Field(default_factory=list)
    goals: list[str] = Field(default_factory=list)
    location: str | None = None
    profession: str | None = None
    industry: str | None = None


class DigestPreferencesResponse(DigestPreferences):
    pass


class ArticleResponse(Article):
    pass


class AnalysisRunResponse(AnalysisRun):
    pass


class BriefingResponse(Briefing):
    insights: list[UserInsight] = Field(default_factory=list)


class CreateBriefingRequest(ContractModel):
    user_id: UUID
    idempotency_key: str = Field(min_length=1, max_length=200)
