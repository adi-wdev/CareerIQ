import pytest

from project_intelligence_model import ProjectRecord

from project_evidence_model import ProjectEvidenceCategory

from project_evidence_analyzer import ProjectEvidenceAnalyzer


@pytest.fixture
def analyzer():
    return ProjectEvidenceAnalyzer()


def test_detects_technical_contributions(analyzer):

    project = ProjectRecord(
        project_name="Resume Analyzer",
        description=[
            "Developed an AI-powered resume analyzer."
        ],
        technologies=["Python"],
    )

    result = analyzer.analyze_project(project)

    assert len(result.technical_contributions) == 1
    assert "Developed" in result.technical_contributions[0]


def test_detects_implementation_activities(analyzer):

    project = ProjectRecord(
        project_name="API Platform",
        description=[
            "Integrated REST APIs and deployed the backend service."
        ],
        technologies=["Python", "FastAPI"],
    )

    result = analyzer.analyze_project(project)

    assert len(result.implementation_activities) == 1

    assert "integrated" in (
        result.evidence_items[0].matched_terms
    ) or any(
        "integrated" in item.matched_terms
        for item in result.evidence_items
    )


def test_detects_percentage_outcomes(analyzer):

    project = ProjectRecord(
        project_name="Performance Optimizer",
        description=[
            "Improved API response time by 40%."
        ],
        technologies=["Python"],
    )

    result = analyzer.analyze_project(project)

    assert len(result.measurable_outcomes) == 1
    assert "40%" in result.measurable_outcomes[0]


def test_detects_multiple_evidence_categories(analyzer):

    project = ProjectRecord(
        project_name="Backend Platform",
        description=[
            "Developed and deployed a backend API, "
            "reducing processing time by 30%."
        ],
        technologies=["Python", "FastAPI"],
    )

    result = analyzer.analyze_project(project)

    categories = {
        item.category
        for item in result.evidence_items
    }

    assert ProjectEvidenceCategory.TECHNICAL_CONTRIBUTION in categories

    assert ProjectEvidenceCategory.IMPLEMENTATION_ACTIVITY in categories

    assert ProjectEvidenceCategory.MEASURABLE_OUTCOME in categories


def test_missing_evidence_is_reported(analyzer):

    project = ProjectRecord(
        project_name="Basic Project",
        description=[
            "A simple application."
        ],
    )

    result = analyzer.analyze_project(project)

    assert len(result.missing_evidence) >= 3

    assert any(
        "technical contribution" in item.lower()
        for item in result.missing_evidence
    )

    assert any(
        "measurable outcomes" in item.lower()
        for item in result.missing_evidence
    )


def test_empty_project_description(analyzer):

    project = ProjectRecord(
        project_name="Empty Project",
        description=[],
        technologies=[],
    )

    result = analyzer.analyze_project(project)

    assert result.evidence_items == []
    assert result.technical_contributions == []
    assert result.implementation_activities == []
    assert result.measurable_outcomes == []

    assert len(result.missing_evidence) == 5


def test_evidence_is_marked_as_unverified(analyzer):

    project = ProjectRecord(
        project_name="Portfolio",
        description=[
            "Built a portfolio website."
        ],
        technologies=["React"],
    )

    result = analyzer.analyze_project(project)

    assert len(result.evidence_items) > 0

    for item in result.evidence_items:
        assert "not independently verified" in (
            item.evidence_status
        )


def test_duplicate_descriptions_are_not_repeated(analyzer):

    project = ProjectRecord(
        project_name="Duplicate Test",
        description=[
            "Developed a web application.",
            "Developed a web application.",
        ],
        technologies=["React"],
    )

    result = analyzer.analyze_project(project)

    assert len(result.technical_contributions) == 1


def test_evidence_summary_is_consistent(analyzer):

    project = ProjectRecord(
        project_name="Analytics Platform",
        description=[
            "Built a dashboard.",
            "Deployed the platform.",
            "Improved processing speed by 25%.",
        ],
        technologies=["Python"],
    )

    result = analyzer.analyze_project(project)

    assert result.evidence_summary[
        "technical_contributions"
    ] == len(result.technical_contributions)

    assert result.evidence_summary[
        "implementation_activities"
    ] == len(result.implementation_activities)

    assert result.evidence_summary[
        "measurable_outcomes"
    ] == len(result.measurable_outcomes)

    assert result.evidence_summary[
        "total_evidence_items"
    ] == len(result.evidence_items)


def test_analyzer_preserves_original_evidence(analyzer):

    description = (
        "Developed a REST API and improved response time by 35%."
    )

    project = ProjectRecord(
        project_name="API Project",
        description=[description],
        technologies=["Python"],
    )

    result = analyzer.analyze_project(project)

    for item in result.evidence_items:
        assert item.supporting_text == description