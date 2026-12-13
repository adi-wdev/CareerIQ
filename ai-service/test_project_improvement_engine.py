import pytest

from project_improvement_engine import (
    ProjectImprovementEngine,
)

from project_improvement_model import (
    ImprovementCategory,
    ImprovementPriority,
    ProjectImprovementPlan,
)


@pytest.fixture
def engine():
    return ProjectImprovementEngine()


@pytest.fixture
def complete_assessment():

    return {
        "project_id": "project-001",
        "project_name": "CareerIQ",
        "total_score": 85,
        "rating": "Strong Documentation",
        "dimensions": [
            {
                "name": "technical_depth",
                "score": 80,
                "weight": 20,
                "explanation": "Good technical details."
            },
            {
                "name": "functionality_clarity",
                "score": 60,
                "weight": 20,
                "explanation": "Some functionality details are missing."
            },
            {
                "name": "contribution_evidence",
                "score": 30,
                "weight": 25,
                "explanation": "Individual contributions need clarification."
            },
            {
                "name": "measurable_impact",
                "score": 10,
                "weight": 15,
                "explanation": "No measurable outcomes documented."
            },
            {
                "name": "evidence_completeness",
                "score": 75,
                "weight": 20,
                "explanation": "Most evidence is available."
            },
        ],
        "strengths": [],
        "improvement_areas": [],
        "evidence_summary": "Project documentation assessment.",
        "assessment_basis": "Self-reported documentation.",
    }


@pytest.fixture
def complete_evidence():

    return {
        "project_id": "project-001",
        "project_name": "CareerIQ",
        "evidence_items": [],
        "technical_contributions": [
            "Developed the backend."
        ],
        "implementation_activities": [
            "Implemented API endpoints."
        ],
        "measurable_outcomes": [],
        "missing_evidence": [
            "Measurable project outcomes."
        ],
        "summary": "Evidence analysis completed.",
        "verification_note": (
            "Self-reported; not independently verified."
        ),
    }


def test_generates_improvement_plan(
    engine,
    complete_assessment,
    complete_evidence,
):

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    assert isinstance(
        result,
        ProjectImprovementPlan,
    )

    assert result.project_name == "CareerIQ"

    assert result.overall_quality_score == 85


def test_generates_recommendations_for_weak_dimensions(
    engine,
    complete_assessment,
    complete_evidence,
):

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    categories = {
        item.category
        for item in result.recommendations
    }

    assert (
        ImprovementCategory.FUNCTIONALITY_CLARITY
        in categories
    )

    assert (
        ImprovementCategory.CONTRIBUTION_EVIDENCE
        in categories
    )

    assert (
        ImprovementCategory.MEASURABLE_IMPACT
        in categories
    )


def test_generates_missing_evidence_recommendation(
    engine,
    complete_assessment,
    complete_evidence,
):

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    assert any(
        item.category
        == ImprovementCategory.EVIDENCE_COMPLETENESS
        for item in result.recommendations
    )


def test_recommendations_have_suggested_actions(
    engine,
    complete_assessment,
    complete_evidence,
):

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    for recommendation in result.recommendations:

        assert recommendation.title

        assert recommendation.rationale

        assert len(recommendation.suggested_actions) > 0

        assert recommendation.expected_benefit


def test_recommendations_are_prioritized(
    engine,
    complete_assessment,
    complete_evidence,
):

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    priority_order = {
        ImprovementPriority.CRITICAL: 0,
        ImprovementPriority.HIGH: 1,
        ImprovementPriority.MEDIUM: 2,
        ImprovementPriority.LOW: 3,
    }

    priorities = [
        priority_order[item.priority]
        for item in result.recommendations
    ]

    assert priorities == sorted(priorities)


def test_recommendation_counts_are_correct(
    engine,
    complete_assessment,
    complete_evidence,
):

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    assert result.total_recommendations == len(
        result.recommendations
    )

    assert result.critical_count == sum(
        item.priority == ImprovementPriority.CRITICAL
        for item in result.recommendations
    )

    assert result.high_count == sum(
        item.priority == ImprovementPriority.HIGH
        for item in result.recommendations
    )


def test_strong_dimensions_do_not_receive_recommendations(
    engine,
    complete_assessment,
    complete_evidence,
):

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    technical_recommendations = [
        item
        for item in result.recommendations
        if item.category == ImprovementCategory.TECHNICAL_DEPTH
    ]

    assert technical_recommendations == []


def test_mismatched_project_ids_are_rejected(
    engine,
    complete_assessment,
    complete_evidence,
):

    complete_evidence["project_id"] = "different-project"

    with pytest.raises(ValueError):

        engine.generate_improvement_plan(
            complete_assessment,
            complete_evidence,
        )


def test_invalid_assessment_score_is_rejected(
    engine,
    complete_assessment,
    complete_evidence,
):

    complete_assessment["total_score"] = 120

    with pytest.raises(ValueError):

        engine.generate_improvement_plan(
            complete_assessment,
            complete_evidence,
        )


def test_invalid_assessment_input_is_rejected(engine):

    with pytest.raises(ValueError):

        engine.generate_improvement_plan(
            [],
            {},
        )


def test_missing_evidence_list_is_valid(
    engine,
    complete_assessment,
    complete_evidence,
):

    complete_evidence["missing_evidence"] = []

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    assert isinstance(
        result,
        ProjectImprovementPlan,
    )


def test_empty_improvement_plan_is_supported(engine):

    assessment = {
        "project_id": "project-002",
        "project_name": "Strong Project",
        "total_score": 95,
        "dimensions": [
            {
                "name": "technical_depth",
                "score": 95,
                "weight": 20,
                "explanation": "Strong."
            },
            {
                "name": "functionality_clarity",
                "score": 95,
                "weight": 20,
                "explanation": "Strong."
            },
            {
                "name": "contribution_evidence",
                "score": 95,
                "weight": 25,
                "explanation": "Strong."
            },
            {
                "name": "measurable_impact",
                "score": 95,
                "weight": 15,
                "explanation": "Strong."
            },
            {
                "name": "evidence_completeness",
                "score": 95,
                "weight": 20,
                "explanation": "Strong."
            },
        ],
    }

    evidence = {
        "project_id": "project-002",
        "project_name": "Strong Project",
        "missing_evidence": [],
    }

    result = engine.generate_improvement_plan(
        assessment,
        evidence,
    )

    assert result.total_recommendations == 0

    assert result.recommendations == []


def test_recommendations_are_not_marked_verified(
    engine,
    complete_assessment,
    complete_evidence,
):

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    assert result.independently_verified is False

    assert result.human_review_required is True


def test_engine_version_is_present(
    engine,
    complete_assessment,
    complete_evidence,
):

    result = engine.generate_improvement_plan(
        complete_assessment,
        complete_evidence,
    )

    assert result.engine_version == "1.0"