from uuid import uuid4

import pytest
from pydantic import ValidationError

from backend.models.analysis import (
    AnalysisRun,
    AnalysisState,
    CausalEdge,
    CausalGraph,
    CausalNode,
    Implication,
    ReasoningPath,
    UserInsight,
)
from backend.models.articles import Article


def test_scores_are_bounded() -> None:
    with pytest.raises(ValidationError):
        UserInsight(
            user_id=uuid4(),
            implication_id=uuid4(),
            source_article_ids=[uuid4()],
            model_version="test-model",
            prompt_version="test-prompt",
            statement="Relevant implication",
            explanation="Because it matches the profile",
            score=1.1,
            confidence=0.5,
            relevance_score=0.5,
            actionability_score=0.5,
        )


def test_article_requires_source_and_valid_url() -> None:
    with pytest.raises(ValidationError):
        Article(
            canonical_url="not-a-url",
            title="Article",
            source_id=uuid4(),
            published_at="2026-01-01T00:00:00Z",
            ingested_at="2026-01-01T00:00:00Z",
        )


def test_graph_edge_requires_traceability() -> None:
    with pytest.raises(ValidationError):
        CausalEdge(
            article_id=uuid4(),
            from_node_id=uuid4(),
            to_node_id=uuid4(),
            relationship="may influence",
            confidence=0.7,
            model_version="test-model",
            prompt_version="test-prompt",
            source_article_ids=[],
        )


def test_graph_rejects_edges_to_unknown_nodes() -> None:
    article_id = uuid4()
    node = CausalNode(
        article_id=article_id,
        label="Reported event",
        node_type="event",
        confidence=0.9,
        model_version="test-model",
        prompt_version="test-prompt",
        source_article_ids=[article_id],
    )
    edge = CausalEdge(
        article_id=article_id,
        from_node_id=node.id,
        to_node_id=uuid4(),
        relationship="may influence",
        confidence=0.7,
        model_version="test-model",
        prompt_version="test-prompt",
        source_article_ids=[article_id],
    )
    with pytest.raises(ValidationError):
        CausalGraph(
            article_id=article_id,
            nodes=[node],
            edges=[edge],
            model_version="test-model",
            prompt_version="test-prompt",
            source_article_ids=[article_id],
        )


def test_reasoning_path_requires_at_least_one_edge() -> None:
    with pytest.raises(ValidationError):
        ReasoningPath(
            article_id=uuid4(),
            node_ids=[uuid4(), uuid4()],
            edge_ids=[],
            explanation="A path",
            confidence=0.5,
            model_version="test-model",
            prompt_version="test-prompt",
            source_article_ids=[uuid4()],
        )


def test_implication_requires_source_article() -> None:
    with pytest.raises(ValidationError):
        Implication(
            statement="Potential downstream implication",
            confidence=0.5,
            model_version="test-model",
            prompt_version="test-prompt",
            source_article_ids=[],
        )


def test_user_insight_requires_user_reference() -> None:
    with pytest.raises(ValidationError):
        UserInsight(
            implication_id=uuid4(),
            source_article_ids=[uuid4()],
            model_version="test-model",
            prompt_version="test-prompt",
            statement="Relevant implication",
            explanation="Because it matches the profile",
            score=0.5,
            confidence=0.5,
            relevance_score=0.5,
            actionability_score=0.5,
        )


def test_failed_analysis_requires_error_code() -> None:
    with pytest.raises(ValidationError):
        AnalysisRun(
            user_id=uuid4(),
            article_id=uuid4(),
            state=AnalysisState.FAILED,
            idempotency_key="article-1",
        )


def test_non_failed_analysis_cannot_have_error_code() -> None:
    with pytest.raises(ValidationError):
        AnalysisRun(
            user_id=uuid4(),
            article_id=uuid4(),
            state=AnalysisState.QUEUED,
            idempotency_key="article-1",
            error_code="temporary_error",
        )
