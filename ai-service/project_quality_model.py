from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, model_validator


class ProjectQualityRating(str, Enum):
    STRONG_DOCUMENTATION = "Strong Documentation"
    MODERATE_DOCUMENTATION = "Moderate Documentation"
    LIMITED_DOCUMENTATION = "Limited Documentation"


class ProjectQualityDimension(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    score: int = Field(ge=0, le=100)
    weight: int = Field(ge=0, le=100)
    explanation: str


class ProjectQualityAssessment(BaseModel):
    model_config = ConfigDict(extra="forbid")

    project_id: str
    project_name: str

    total_score: int = Field(ge=0, le=100)

    rating: ProjectQualityRating

    dimensions: list[ProjectQualityDimension] = Field(
        default_factory=list
    )

    strengths: list[str] = Field(default_factory=list)

    improvement_areas: list[str] = Field(default_factory=list)

    evidence_summary: dict[str, int] = Field(
        default_factory=dict
    )

    assessment_basis: str = (
        "This assessment evaluates the completeness and clarity "
        "of candidate-provided project information. It does not "
        "measure independently verified project quality."
    )

    @model_validator(mode="after")
    def validate_total_score(self):
        expected_score = round(
            sum(
                dimension.score * dimension.weight
                for dimension in self.dimensions
            ) / 100
        )

        if self.dimensions and self.total_score != expected_score:
            raise ValueError(
                "Total score must match the weighted dimension scores."
            )

        if sum(
            dimension.weight for dimension in self.dimensions
        ) != 100:
            raise ValueError(
                "Project quality dimension weights must total 100."
            )

        return self