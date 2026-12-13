from pydantic import BaseModel, ConfigDict, Field

from project_understanding_engine import ProjectUnderstanding
from project_evidence_model import ProjectEvidenceAnalysis
from project_quality_model import ProjectQualityAssessment
from project_improvement_model import ProjectImprovementPlan
from project_presentation_model import ProjectPresentation
from project_skill_model import ProjectSkillAnalysis


class ProjectIntelligenceResult(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    project_id: str

    project_name: str

    engine_version: str = "1.0"

    understanding: ProjectUnderstanding

    evidence_analysis: ProjectEvidenceAnalysis

    quality_assessment: ProjectQualityAssessment

    improvement_plan: ProjectImprovementPlan

    presentation: ProjectPresentation

    skill_analysis: ProjectSkillAnalysis

    component_versions: dict[str, str] = Field(
        default_factory=dict
    )

    summary: str

    independently_verified: bool = False

    human_review_required: bool = True