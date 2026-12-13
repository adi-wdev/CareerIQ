from types import SimpleNamespace

import unified_career_intelligence_engine as unified


class FakeProjectIntelligenceEngine:

    def analyze_profile(self, profile):

        return [
            SimpleNamespace(
                model_dump=lambda **kwargs: {
                    "project_id": project.project_id,
                    "project_name": project.project_name,
                    "engine_version": "1.0",
                    "understanding": {},
                    "evidence_analysis": {},
                    "quality_assessment": {},
                    "improvement_plan": {},
                    "presentation": {},
                    "skill_analysis": {},
                    "component_versions": {},
                    "summary": {},
                    "independently_verified": False,
                    "human_review_required": True,
                }
            )
            for project in profile.projects
        ]


def test_project_intelligence_analyzes_extracted_projects(
    monkeypatch,
):

    monkeypatch.setattr(
        unified,
        "ProjectIntelligenceEngine",
        FakeProjectIntelligenceEngine,
    )

    projects = [
        {
            "project_name": "CareerIQ",
            "title_provided": True,
            "description": [
                "Developed an AI career intelligence platform."
            ],
            "technologies": ["Python", "FastAPI"],
        }
    ]

    result = unified.analyze_project_intelligence(projects)

    assert result["project_count"] == 1
    assert result["projects"][0]["project_name"] == "CareerIQ"


def test_project_intelligence_supports_empty_projects():

    result = unified.analyze_project_intelligence([])

    assert result["project_count"] == 0
    assert result["projects"] == []


def test_project_intelligence_preserves_project_identity(
    monkeypatch,
):

    monkeypatch.setattr(
        unified,
        "ProjectIntelligenceEngine",
        FakeProjectIntelligenceEngine,
    )

    result = unified.analyze_project_intelligence(
        [
            {
                "project_name": "RetailIQ",
                "description": [
                    "Developed a retail analytics application."
                ],
                "technologies": ["SQL"],
            }
        ]
    )

    project = result["projects"][0]

    assert project["project_id"]
    assert project["project_name"] == "RetailIQ"


def test_project_intelligence_is_not_independently_verified():

    result = unified.analyze_project_intelligence([])

    assert result["independently_verified"] is False
    assert result["human_review_required"] is True