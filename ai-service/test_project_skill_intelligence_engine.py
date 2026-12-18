import pytest

from project_skill_intelligence_engine import (
    ProjectSkillIntelligenceEngine,
)

from project_skill_model import (
    ProjectSkillCategory,
    ProjectSkillEvidenceStrength,
)


@pytest.fixture
def engine():
    return ProjectSkillIntelligenceEngine()


@pytest.fixture
def project():
    return {
        "project_id": "project-001",
        "project_name": "CareerIQ",
        "description": [
            "Developed backend APIs using Python and FastAPI.",
            "Implemented PostgreSQL database integration.",
            "Used machine learning for resume analysis.",
        ],
        "technologies": [
            "Python",
            "FastAPI",
            "PostgreSQL",
            "React",
        ],
    }


def test_analyzes_project_skills(engine, project):

    result = engine.analyze_project(project)

    assert result.total_skills > 0


def test_identifies_programming_languages(engine, project):

    result = engine.analyze_project(project)

    names = [
        skill.skill_name
        for skill in result.skills
    ]

    assert "Python" in names


def test_identifies_backend_skills(engine, project):

    result = engine.analyze_project(project)

    names = [
        skill.skill_name
        for skill in result.skills
    ]

    assert "FastAPI" in names


def test_identifies_database_skills(engine, project):

    result = engine.analyze_project(project)

    names = [
        skill.skill_name
        for skill in result.skills
    ]

    assert "PostgreSQL" in names


def test_identifies_ai_skills(engine, project):

    result = engine.analyze_project(project)

    names = [
        skill.skill_name
        for skill in result.skills
    ]

    assert "Machine Learning" in names


def test_technology_list_and_description_are_distinguished(
    engine,
    project,
):

    result = engine.analyze_project(project)

    skill_map = {
        skill.skill_name: skill
        for skill in result.skills
    }

    assert skill_map["Python"].listed_as_technology is True

    assert (
        skill_map["Python"].demonstrated_in_description
        is True
    )


def test_listed_only_skill_is_identified(engine, project):

    result = engine.analyze_project(project)

    skill_map = {
        skill.skill_name: skill
        for skill in result.skills
    }

    react = skill_map["React"]

    assert react.listed_as_technology is True

    assert react.demonstrated_in_description is False

    assert (
        react.evidence_strength
        == ProjectSkillEvidenceStrength.LISTED_ONLY
    )


def test_description_only_skill_is_identified(engine):

    project = {
        "project_id": "project-002",
        "project_name": "Backend Project",
        "description": [
            "Implemented APIs using FastAPI."
        ],
        "technologies": [],
    }

    result = engine.analyze_project(project)

    skill_map = {
        skill.skill_name: skill
        for skill in result.skills
    }

    assert "FastAPI" in skill_map

    assert (
        skill_map["FastAPI"].demonstrated_in_description
        is True
    )


def test_skill_categories_are_assigned(engine, project):

    result = engine.analyze_project(project)

    skill_map = {
        skill.skill_name: skill
        for skill in result.skills
    }

    assert (
        skill_map["Python"].category
        == ProjectSkillCategory.PROGRAMMING_LANGUAGE
    )

    assert (
        skill_map["FastAPI"].category
        == ProjectSkillCategory.BACKEND
    )


def test_evidence_source_is_preserved(engine, project):

    result = engine.analyze_project(project)

    python_skill = next(
        skill
        for skill in result.skills
        if skill.skill_name == "Python"
    )

    source_texts = [
        item.source_text
        for item in python_skill.evidence
    ]

    assert any(
        "Python" in source
        for source in source_texts
    )


def test_duplicate_technologies_do_not_duplicate_skills(engine):

    project = {
        "project_id": "project-003",
        "project_name": "Test Project",
        "description": [],
        "technologies": [
            "Python",
            "python",
            "Python",
        ],
    }

    result = engine.analyze_project(project)

    python_skills = [
        skill
        for skill in result.skills
        if skill.skill_name == "Python"
    ]

    assert len(python_skills) == 1


def test_supports_empty_project_information(engine):

    project = {
        "project_id": "project-004",
        "project_name": "Empty Project",
        "description": [],
        "technologies": [],
    }

    result = engine.analyze_project(project)

    assert result.total_skills == 0

    assert result.skills == []

    assert result.summary


def test_project_id_mismatch_is_rejected(engine, project):

    understanding = {
        "project_id": "different-project",
        "technical_components": ["FastAPI"],
    }

    with pytest.raises(ValueError):

        engine.analyze_project(
            project,
            understanding=understanding,
        )


def test_proficiency_is_not_assessed(engine, project):

    result = engine.analyze_project(project)

    assert result.proficiency_assessed is False

    assert all(
        skill.proficiency_assessed is False
        for skill in result.skills
    )


def test_skills_are_not_independently_verified(engine, project):

    result = engine.analyze_project(project)

    assert result.independently_verified is False

    assert all(
        skill.independently_verified is False
        for skill in result.skills
    )


def test_engine_version_is_present(engine, project):

    result = engine.analyze_project(project)

    assert result.engine_version == "1.0"


def test_skill_counts_are_consistent(engine, project):

    result = engine.analyze_project(project)

    assert result.total_skills == len(result.skills)

    assert result.listed_skills == sum(
        skill.listed_as_technology
        for skill in result.skills
    )

    assert result.demonstrated_skills == sum(
        skill.demonstrated_in_description
        for skill in result.skills
    )


def test_supports_project_understanding_components(engine):

    project = {
        "project_id": "project-005",
        "project_name": "AI Project",
        "description": [],
        "technologies": [],
    }

    understanding = {
        "project_id": "project-005",
        "technical_components": [
            "PostgreSQL database",
            "FastAPI backend",
        ],
    }

    result = engine.analyze_project(
        project,
        understanding=understanding,
    )

    names = [
        skill.skill_name
        for skill in result.skills
    ]

    assert "PostgreSQL" in names

    assert "FastAPI" in names


def test_summary_reports_skill_information(engine, project):

    result = engine.analyze_project(project)

    assert "technical skills" in result.summary

    assert "description-based evidence" in result.summary


def test_invalid_project_input_is_rejected(engine):

    with pytest.raises(ValueError):

        engine.analyze_project("invalid project")

def test_supports_categorized_technical_components(engine):

    project = {
        "project_id": "project-006",
        "project_name": "AI Project",
        "description": [],
        "technologies": [],
    }

    understanding = {
        "project_id": "project-006",
        "technical_components": {
            "Backend": ["FastAPI backend"],
            "Database": ["PostgreSQL database"],
        },
    }

    result = engine.analyze_project(
        project,
        understanding=understanding,
    )

    names = [
        skill.skill_name
        for skill in result.skills
    ]

    assert "FastAPI" in names
    assert "PostgreSQL" in names
