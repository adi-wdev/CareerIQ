import pytest

from project_intelligence_model import ProjectRecord

from project_evidence_analyzer import ProjectEvidenceAnalyzer

from project_quality_model import (
    ProjectQualityRating,
)

from project_quality_assessor import ProjectQualityAssessor


@pytest.fixture
def assessor():
    return ProjectQualityAssessor()


def test_assesses_complete_project_documentation(assessor):

    project = ProjectRecord(
        project_name="Performance Analytics Platform",
        description=[
            "Developed a full-stack analytics application.",
            "Designed REST APIs and integrated a PostgreSQL database.",
            "Optimized data processing and reduced response time by 40%.",
        ],
        technologies=[
            "Python",
            "React",
            "PostgreSQL",
            "FastAPI",
        ],
    )

    result = assessor.assess_project(project)

    assert result.total_score > 0
    assert result.total_score <= 100

    assert result.rating == (
        ProjectQualityRating.STRONG_DOCUMENTATION
    )


def test_assesses_project_with_limited_information(assessor):

    project = ProjectRecord(
        project_name="Simple Application",
        description=[
            "A simple application."
        ],
    )

    result = assessor.assess_project(project)

    assert result.total_score < 45

    assert result.rating == (
        ProjectQualityRating.LIMITED_DOCUMENTATION
    )

    assert len(result.improvement_areas) > 0


def test_empty_project_receives_zero_score(assessor):

    project = ProjectRecord(
        project_name="Empty Project",
        description=[],
        technologies=[],
    )

    result = assessor.assess_project(project)

    assert result.total_score == 0

    assert result.rating == (
        ProjectQualityRating.LIMITED_DOCUMENTATION
    )


def test_all_quality_dimensions_are_present(assessor):

    project = ProjectRecord(
        project_name="Web Application",
        description=[
            "Developed a web application.",
        ],
        technologies=["React"],
    )

    result = assessor.assess_project(project)

    expected_dimensions = {
        "technical_depth",
        "functionality_clarity",
        "contribution_evidence",
        "measurable_impact",
        "evidence_completeness",
    }

    actual_dimensions = {
        dimension.name
        for dimension in result.dimensions
    }

    assert actual_dimensions == expected_dimensions


def test_dimension_weights_total_100(assessor):

    project = ProjectRecord(
        project_name="Weight Test",
        description=["Built a web application."],
        technologies=["Python"],
    )

    result = assessor.assess_project(project)

    assert sum(
        dimension.weight
        for dimension in result.dimensions
    ) == 100


def test_weighted_score_is_calculated_correctly(assessor):

    project = ProjectRecord(
        project_name="Score Test",
        description=[
            "Developed an API platform.",
            "Integrated a database.",
        ],
        technologies=["Python", "FastAPI"],
    )

    result = assessor.assess_project(project)

    expected_score = round(
        sum(
            dimension.score * dimension.weight
            for dimension in result.dimensions
        ) / 100
    )

    assert result.total_score == expected_score


def test_assessment_contains_explanations(assessor):

    project = ProjectRecord(
        project_name="Explanation Test",
        description=[
            "Developed a web application."
        ],
        technologies=["React"],
    )

    result = assessor.assess_project(project)

    for dimension in result.dimensions:
        assert dimension.explanation.strip()


def test_strengths_and_improvements_are_generated(assessor):

    project = ProjectRecord(
        project_name="Recommendation Test",
        description=[
            "Built a web application.",
            "Developed user authentication.",
            "Integrated a database.",
        ],
        technologies=["Python", "React", "PostgreSQL"],
    )

    result = assessor.assess_project(project)

    assert isinstance(result.strengths, list)
    assert isinstance(result.improvement_areas, list)


def test_assessor_uses_supplied_evidence_analysis(assessor):

    project = ProjectRecord(
        project_name="Evidence Integration",
        description=[
            "Developed a REST API and deployed the backend."
        ],
        technologies=["Python"],
    )

    evidence = ProjectEvidenceAnalyzer().analyze_project(
        project
    )

    result = assessor.assess_project(
        project,
        evidence_analysis=evidence,
    )

    assert result.evidence_summary == evidence.evidence_summary


def test_assessment_does_not_claim_independent_verification(
    assessor,
):

    project = ProjectRecord(
        project_name="Verification Test",
        description=[
            "Developed a Python application."
        ],
        technologies=["Python"],
    )

    result = assessor.assess_project(project)

    assert "not" in result.assessment_basis.lower()
    assert "independently verified" in (
        result.assessment_basis.lower()
    )


def test_scores_stay_within_valid_range(assessor):

    project = ProjectRecord(
        project_name="Score Boundary Test",
        description=[
            "Developed and optimized a full-stack web application.",
            "Designed REST APIs and integrated authentication.",
            "Deployed and tested the application.",
            "Reduced processing time by 50%.",
        ],
        technologies=[
            "Python",
            "React",
            "Node.js",
            "PostgreSQL",
            "Docker",
        ],
    )

    result = assessor.assess_project(project)

    assert 0 <= result.total_score <= 100

    for dimension in result.dimensions:
        assert 0 <= dimension.score <= 100


def test_duplicate_descriptions_do_not_inflate_scores(assessor):

    project_one = ProjectRecord(
        project_name="Duplicate Test",
        description=[
            "Developed a REST API.",
            "Integrated a database.",
        ],
        technologies=["Python"],
    )

    project_two = ProjectRecord(
        project_name="Duplicate Test",
        description=[
            "Developed a REST API.",
            "Developed a REST API.",
            "Integrated a database.",
        ],
        technologies=["Python"],
    )

    result_one = assessor.assess_project(project_one)
    result_two = assessor.assess_project(project_two)

    assert result_one.total_score == result_two.total_score

def test_functionality_score_65_is_an_improvement(assessor):
    project = ProjectRecord(
        project_name="Functionality Threshold Test",
        description=[
            "Built an application.",
            "Used Python.",
            "Created application modules.",
        ],
        technologies=["Python"],
    )

    result = assessor.assess_project(project)

    functionality = next(
        dimension
        for dimension in result.dimensions
        if dimension.name == "functionality_clarity"
    )

    assert functionality.score == 65

    assert "Some project functionality" in (
        functionality.explanation
    )

    assert functionality.explanation in result.improvement_areas
    assert functionality.explanation not in result.strengths