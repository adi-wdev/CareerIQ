import pytest

from project_presentation_engine import (
    ProjectPresentationEngine,
)

from project_presentation_model import (
    PresentationQuality,
    ProjectPresentation,
)


@pytest.fixture
def engine():
    return ProjectPresentationEngine()


@pytest.fixture
def project():

    return {
        "project_id": "project-001",
        "project_name": "CareerIQ",
        "description": [
            "Developed an AI-powered career intelligence platform.",
            "Implemented resume analysis and skill extraction.",
            "Designed backend APIs for career readiness analysis.",
        ],
        "technologies": [
            "Python",
            "FastAPI",
            "PostgreSQL",
        ],
    }


@pytest.fixture
def understanding():

    return {
        "project_id": "project-001",
        "purpose": (
            "Developed an AI-powered career intelligence platform."
        ),
        "technical_components": [
            "Backend API",
            "Resume analysis",
            "Skill extraction",
        ],
    }


@pytest.fixture
def evidence():

    return {
        "project_id": "project-001",
        "evidence_items": [
            {
                "supporting_text": (
                    "Developed an AI-powered career intelligence platform."
                )
            },
            {
                "supporting_text": (
                    "Implemented resume analysis and skill extraction."
                )
            },
        ],
        "missing_evidence": [
            "Measurable project outcomes."
        ],
    }


def test_generates_project_presentation(
    engine,
    project,
):

    result = engine.generate_presentation(project)

    assert isinstance(result, ProjectPresentation)

    assert result.project_name == "CareerIQ"


def test_generates_professional_summary(
    engine,
    project,
    understanding,
):

    result = engine.generate_presentation(
        project,
        understanding=understanding,
    )

    assert result.professional_summary

    assert "Career" in result.professional_summary


def test_generates_resume_bullets(
    engine,
    project,
):

    result = engine.generate_presentation(project)

    assert len(result.resume_bullets) == 3


def test_resume_bullets_preserve_source_descriptions(
    engine,
    project,
):

    result = engine.generate_presentation(project)

    for bullet in result.resume_bullets:

        assert bullet.source_descriptions

        assert (
            bullet.source_descriptions[0]
            in project["description"]
        )


def test_technologies_are_preserved(
    engine,
    project,
):

    result = engine.generate_presentation(project)

    assert result.technologies == [
        "Python",
        "FastAPI",
        "PostgreSQL",
    ]


def test_duplicate_technologies_are_removed(
    engine,
    project,
):

    project["technologies"] = [
        "Python",
        "python",
        "FastAPI",
    ]

    result = engine.generate_presentation(project)

    assert result.technologies == [
        "Python",
        "FastAPI",
    ]


def test_duplicate_descriptions_are_removed(
    engine,
    project,
):

    project["description"].append(
        project["description"][0]
    )

    result = engine.generate_presentation(project)

    assert len(result.resume_bullets) == 3


def test_generates_technical_highlights(
    engine,
    project,
    understanding,
):

    result = engine.generate_presentation(
        project,
        understanding=understanding,
    )

    assert "Backend API" in result.technical_highlights


def test_missing_information_is_reported(
    engine,
    project,
    evidence,
):

    result = engine.generate_presentation(
        project,
        evidence=evidence,
    )

    assert (
        "Measurable project outcomes."
        in result.missing_information
    )


def test_project_without_descriptions_is_supported(
    engine,
):

    project = {
        "project_id": "project-002",
        "project_name": "Empty Project",
        "description": [],
        "technologies": [],
    }

    result = engine.generate_presentation(project)

    assert result.resume_bullets == []

    assert result.presentation_quality == (
        PresentationQuality.LIMITED
    )


def test_project_id_mismatch_is_rejected(
    engine,
    project,
    evidence,
):

    evidence["project_id"] = "different-project"

    with pytest.raises(ValueError):

        engine.generate_presentation(
            project,
            evidence=evidence,
        )


def test_invalid_project_input_is_rejected(engine):

    with pytest.raises(ValueError):

        engine.generate_presentation([])


def test_presentation_score_is_bounded(
    engine,
    project,
):

    result = engine.generate_presentation(project)

    assert 0 <= result.presentation_score <= 100


def test_generated_content_is_not_independently_verified(
    engine,
    project,
):

    result = engine.generate_presentation(project)

    assert result.independently_verified is False

    assert result.human_review_required is True


def test_engine_version_is_present(
    engine,
    project,
):

    result = engine.generate_presentation(project)

    assert result.engine_version == "1.0"


def test_bullet_count_matches(
    engine,
    project,
):

    result = engine.generate_presentation(project)

    assert result.total_bullets == len(
        result.resume_bullets
    )

def test_generates_highlights_from_categorized_components(
    engine,
    project,
    evidence,
):

    understanding = {
        "project_id": project["project_id"],
        "project_type": "Web Application",
        "purpose": "A web application.",
        "technical_components": {
            "Backend": ["FastAPI backend"],
            "Database": ["PostgreSQL database"],
        },
    }

    result = engine.generate_presentation(
        project,
        evidence=evidence,
        understanding=understanding,
    )

    assert "FastAPI backend" in result.technical_highlights
    assert "PostgreSQL database" in result.technical_highlights
