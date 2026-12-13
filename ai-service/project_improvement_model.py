"""
CareerIQ Project Improvement Models.

Defines structured, evidence-aware improvement recommendations
generated from Project Quality Assessments and Project Evidence.
"""

from enum import Enum
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, model_validator


class ImprovementPriority(str, Enum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class ImprovementCategory(str, Enum):
    TECHNICAL_DEPTH = "TECHNICAL_DEPTH"
    FUNCTIONALITY_CLARITY = "FUNCTIONALITY_CLARITY"
    CONTRIBUTION_EVIDENCE = "CONTRIBUTION_EVIDENCE"
    MEASURABLE_IMPACT = "MEASURABLE_IMPACT"
    EVIDENCE_COMPLETENESS = "EVIDENCE_COMPLETENESS"
    DOCUMENTATION = "DOCUMENTATION"


class ProjectImprovementRecommendation(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    recommendation_id: str = Field(
        default_factory=lambda: str(uuid4())
    )

    category: ImprovementCategory

    priority: ImprovementPriority

    title: str = Field(min_length=1)

    rationale: str = Field(min_length=1)

    suggested_actions: list[str] = Field(
        min_length=1
    )

    expected_benefit: str = Field(min_length=1)

    evidence_basis: list[str] = Field(
        default_factory=list
    )

    requires_candidate_input: bool = True


class ProjectImprovementPlan(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    project_id: str

    project_name: str

    engine_version: str = "1.0"

    overall_quality_score: int = Field(
        ge=0,
        le=100,
    )

    recommendations: list[
        ProjectImprovementRecommendation
    ] = Field(default_factory=list)

    total_recommendations: int = Field(
        ge=0
    )

    critical_count: int = Field(
        ge=0
    )

    high_count: int = Field(
        ge=0
    )

    medium_count: int = Field(
        ge=0
    )

    low_count: int = Field(
        ge=0
    )

    summary: str

    assessment_basis: str = (
        "Recommendations are based on available "
        "project documentation and self-reported evidence."
    )

    independently_verified: bool = False

    human_review_required: bool = True

    @model_validator(mode="after")
    def validate_recommendation_counts(self):

        if self.total_recommendations != len(
            self.recommendations
        ):
            raise ValueError(
                "Total recommendation count does not match."
            )

        expected_counts = {
            ImprovementPriority.CRITICAL:
                self.critical_count,

            ImprovementPriority.HIGH:
                self.high_count,

            ImprovementPriority.MEDIUM:
                self.medium_count,

            ImprovementPriority.LOW:
                self.low_count,
        }

        for priority, expected in expected_counts.items():

            actual = sum(
                1
                for recommendation in self.recommendations
                if recommendation.priority == priority
            )

            if actual != expected:
                raise ValueError(
                    f"Incorrect count for priority {priority.value}."
                )

        return self