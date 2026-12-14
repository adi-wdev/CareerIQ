import pytest

from project_intelligence_model import (
    ProjectRecord,
    ProjectIntelligenceProfile,
)

from project_understanding_engine import (
    ProjectUnderstandingEngine,
)


@pytest.fixture
def engine():
    return ProjectUnderstandingEngine()


def test_understand_web_application(engine):

    project = ProjectRecord(
        project_name="Student Management System",
        description=[
            "Built a full-stack web application for managing students.",
            "Implemented student registration and record management.",
        ],
        technologies=[
            "React",
            "Node.js",
            "MySQL",
        ],
    )

    result = engine.understand_project(project)

    assert result.project_name == "Student Management System"
    assert result.project_type == "Web Application"
    assert result.purpose == project.description[0]
    assert len(result.functionality) == 1
    assert result.confidence == "High"


def test_understand_ai_ml_project(engine):

    project = ProjectRecord(
        project_name="AI Study Assistant",
        description=[
            "Developed an AI-powered study assistant.",
            "Used artificial intelligence to summarize study notes.",
        ],
        technologies=[
            "Python",
            "Gemini API",
        ],
    )

    result = engine.understand_project(project)

    assert result.project_type == "AI/ML Application"
    assert "AI/ML" in result.technical_components


def test_unclassified_project(engine):

    project = ProjectRecord(
        project_name="My Project",
        description=[
            "Created a useful application.",
        ],
        technologies=[],
    )

    result = engine.understand_project(project)

    assert result.project_type == "Unclassified"
    assert result.confidence == "Medium"
    assert any(
        "Project type could not be determined" in item
        for item in result.limitations
    )


def test_project_without_description(engine):

    project = ProjectRecord(
        project_name="Unknown Project",
        description=[],
        technologies=["Python"],
    )

    result = engine.understand_project(project)

    assert result.purpose is None
    assert result.functionality == []
    assert result.project_type == "Unclassified"
    assert result.confidence == "Low"


def test_technology_classification(engine):

    project = ProjectRecord(
        project_name="Full Stack Application",
        description=["Built a full-stack web application."],
        technologies=[
            "Python",
            "React",
            "Node.js",
            "PostgreSQL",
            "Docker",
            "Custom Tool",
        ],
    )

    result = engine.understand_project(project)

    assert "Python" in result.technical_components[
        "Programming Language"
    ]

    assert "React" in result.technical_components["Frontend"]

    assert "Node.js" in result.technical_components["Backend"]

    assert "PostgreSQL" in result.technical_components["Database"]

    assert "Docker" in result.technical_components[
        "Cloud/Infrastructure"
    ]

    assert "Custom Tool" in result.technical_components["Other"]


def test_duplicate_descriptions_are_removed(engine):

    project = ProjectRecord(
        project_name="Duplicate Test",
        description=[
            "Built a web application.",
            "Built a web application.",
            "Implemented user authentication.",
        ],
    )

    result = engine.understand_project(project)

    assert result.purpose == "Built a web application."
    assert result.functionality == [
        "Implemented user authentication."
    ]


def test_profile_understanding(engine):

    profile = ProjectIntelligenceProfile(
        projects=[
            ProjectRecord(
                project_name="Project One",
                description=["Built a web application."],
                technologies=["React"],
            ),
            ProjectRecord(
                project_name="Project Two",
                description=["Developed a machine learning model."],
                technologies=["Python"],
            ),
        ]
    )

    results = engine.understand_profile(profile)

    assert len(results) == 2
    assert results[0].project_name == "Project One"
    assert results[1].project_name == "Project Two"


def test_evidence_basis_is_explainable(engine):

    project = ProjectRecord(
        project_name="Evidence Test",
        description=["Built a web application."],
        technologies=["React"],
    )

    result = engine.understand_project(project)

    assert any(
        "Project descriptions were available" in item
        for item in result.evidence_basis
    )

    assert any(
        "technology list was available" in item
        for item in result.evidence_basis
    )


def test_project_ownership_is_not_claimed(engine):

    project = ProjectRecord(
        project_name="Portfolio Website",
        description=["Built a portfolio website using React."],
        technologies=["React"],
    )

    result = engine.understand_project(project)

    assert any(
        "ownership" in item.lower()
        for item in result.limitations
    )


def test_hybrid_project_classification(engine):

    project = ProjectRecord(
        project_name="AI Web Platform",
        description=[
            "Built an AI-powered full-stack web application."
        ],
        technologies=["Python", "React"],
    )

    result = engine.understand_project(project)

    assert result.project_type == "Hybrid / Multiple Types"


def test_ai_application_classification(engine):
    project = ProjectRecord(
        project_name="AI Career Assistant",
        description=[
            "Built a Python-based AI application using FastAPI.",
            "Implemented text processing and skill extraction.",
        ],
        technologies=["Python", "FastAPI"],
    )

    result = engine.understand_project(project)

    assert result.project_type == "AI/ML Application"
