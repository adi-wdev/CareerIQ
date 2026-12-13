import pytest

from uuid import uuid4

from project_intelligence_engine import (
    ProjectIntelligenceEngine,
)

from project_intelligence_model import (
    ProjectIntelligenceProfile,
)


@pytest.fixture
def engine():
    return ProjectIntelligenceEngine()


@pytest.fixture
def project():

    return {
        "project_id": str(uuid4()),
        "project_name": "CareerIQ",
        "description": [
            "Developed an AI-powered career intelligence platform.",
            "Implemented resume analysis and skill extraction using Python.",
            "Designed backend APIs using FastAPI.",
            "Integrated PostgreSQL for candidate data management.",
        ],
        "technologies": [
            "Python",
            "FastAPI",
            "PostgreSQL",
            "React",
        ],
    }


def test_generates_complete_project_intelligence(
    engine,
    project,
):

    result = engine.analyze_project(project)

    assert result.project_name == "CareerIQ"

    assert result.understanding is not None

    assert result.evidence_analysis is not None

    assert result.quality_assessment is not None

    assert result.improvement_plan is not None

    assert result.presentation is not None

    assert result.skill_analysis is not None


def test_preserves_project_id(engine, project):

    result = engine.analyze_project(project)

    assert result.project_id == project["project_id"]


def test_generates_project_summary(engine, project):

    result = engine.analyze_project(project)

    assert result.summary

    assert "CareerIQ" in result.summary

    assert "quality score" in result.summary


def test_quality_assessment_is_available(engine, project):

    result = engine.analyze_project(project)

    assert 0 <= result.quality_assessment.total_score <= 100


def test_skill_analysis_is_available(engine, project):

    result = engine.analyze_project(project)

    skill_names = [
        skill.skill_name
        for skill in result.skill_analysis.skills
    ]

    assert "Python" in skill_names

    assert "FastAPI" in skill_names


def test_presentation_contains_resume_bullets(
    engine,
    project,
):

    result = engine.analyze_project(project)

    assert result.presentation.total_bullets > 0


def test_improvement_plan_is_generated(
    engine,
    project,
):

    result = engine.analyze_project(project)

    assert result.improvement_plan.project_name == "CareerIQ"


def test_component_versions_are_available(
    engine,
    project,
):

    result = engine.analyze_project(project)

    assert "understanding" in result.component_versions

    assert "evidence" in result.component_versions

    assert "quality" in result.component_versions

    assert "improvement" in result.component_versions

    assert "presentation" in result.component_versions

    assert "skill_intelligence" in result.component_versions


def test_project_intelligence_is_not_independently_verified(
    engine,
    project,
):

    result = engine.analyze_project(project)

    assert result.independently_verified is False

    assert result.human_review_required is True


def test_skill_proficiency_is_not_assessed(
    engine,
    project,
):

    result = engine.analyze_project(project)

    assert result.skill_analysis.proficiency_assessed is False


def test_supports_empty_project_information(engine):

    project = {
        "project_id": str(uuid4()),
        "project_name": "Empty Project",
        "description": [],
        "technologies": [],
    }

    result = engine.analyze_project(project)

    assert result.project_name == "Empty Project"

    assert result.skill_analysis.total_skills == 0


def test_rejects_invalid_project_input(engine):

    with pytest.raises(ValueError):

        engine.analyze_project(
            "invalid project"
        )


def test_analyzes_multiple_projects_in_profile(engine):

    projects = [
        {
            "project_id": str(uuid4()),
            "project_name": "Project One",
            "description": [
                "Developed a Python backend API."
            ],
            "technologies": ["Python", "FastAPI"],
        },
        {
            "project_id": str(uuid4()),
            "project_name": "Project Two",
            "description": [
                "Built a React frontend application."
            ],
            "technologies": ["React", "JavaScript"],
        },
    ]

    profile = ProjectIntelligenceProfile.model_validate(
        {
            "projects": projects,
        }
    )

    results = engine.analyze_profile(profile)

    assert len(results) == 2

    assert results[0].project_name == "Project One"

    assert results[1].project_name == "Project Two"


def test_profile_results_preserve_individual_project_ids(
    engine,
):

    projects = [
        {
            "project_id": str(uuid4()),
            "project_name": "Project One",
            "description": ["Developed a Python application."],
            "technologies": ["Python"],
        },
        {
            "project_id": str(uuid4()),
            "project_name": "Project Two",
            "description": ["Built a Java application."],
            "technologies": ["Java"],
        },
    ]

    profile = ProjectIntelligenceProfile.model_validate(
        {
            "projects": projects,
        }
    )

    results = engine.analyze_profile(profile)

    assert results[0].project_id == projects[0]["project_id"]

    assert results[1].project_id == projects[1]["project_id"]