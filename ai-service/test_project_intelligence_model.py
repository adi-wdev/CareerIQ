import pytest
from pydantic import ValidationError

from project_intelligence_model import (
    ProjectRecord,
    ProjectIntelligenceProfile,
)


def test_create_valid_project_record():

    project = ProjectRecord(
        project_name="CareerIQ",
        description=[
            "Developed a career intelligence platform.",
            "Implemented candidate assessment.",
        ],
        technologies=[
            "Python",
            "FastAPI",
            "PostgreSQL",
        ],
    )

    assert project.project_name == "CareerIQ"
    assert len(project.description) == 2
    assert len(project.technologies) == 3
    assert project.title_provided is True


def test_project_name_cannot_be_empty():

    with pytest.raises(ValidationError):

        ProjectRecord(
            project_name="   "
        )


def test_duplicate_technologies_are_removed():

    project = ProjectRecord(
        project_name="Test Project",
        technologies=[
            "Python",
            "React",
            "python",
            "React",
        ],
    )

    assert project.technologies == [
        "Python",
        "React",
    ]


def test_empty_descriptions_are_removed():

    project = ProjectRecord(
        project_name="Test Project",
        description=[
            "Built an application.",
            "",
            "   ",
            "Implemented an API.",
        ],
    )

    assert project.description == [
        "Built an application.",
        "Implemented an API.",
    ]


def test_create_project_intelligence_profile():

    project = ProjectRecord(
        project_name="CareerIQ",
        description=[
            "Developed a career intelligence platform."
        ],
        technologies=["Python"],
    )

    profile = ProjectIntelligenceProfile(
        projects=[project]
    )

    assert len(profile.projects) == 1
    assert profile.projects[0].project_name == "CareerIQ"


def test_empty_project_profile_is_valid():

    profile = ProjectIntelligenceProfile()

    assert profile.projects == []


def test_duplicate_project_ids_are_rejected():

    project = ProjectRecord(
        project_id="project-123",
        project_name="CareerIQ",
    )

    duplicate = ProjectRecord(
        project_id="project-123",
        project_name="RetailIQ",
    )

    with pytest.raises(ValidationError):

        ProjectIntelligenceProfile(
            projects=[project, duplicate]
        )


def test_project_record_accepts_existing_extractor_output():

    extracted_project = {
        "project_name": "CareerIQ",
        "title_provided": True,
        "description": [
            "Developed a career intelligence platform."
        ],
        "technologies": [
            "Python",
            "FastAPI",
        ],
    }

    project = ProjectRecord.model_validate(
        extracted_project
    )

    assert project.project_name == "CareerIQ"
    assert project.technologies == [
        "Python",
        "FastAPI",
    ]