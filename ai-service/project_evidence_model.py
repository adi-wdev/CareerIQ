from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class ProjectEvidenceCategory(str, Enum):
    TECHNICAL_CONTRIBUTION = "technical_contribution"
    IMPLEMENTATION_ACTIVITY = "implementation_activity"
    MEASURABLE_OUTCOME = "measurable_outcome"


class ProjectEvidenceItem(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    category: ProjectEvidenceCategory

    supporting_text: str = Field(min_length=1)

    matched_terms: list[str] = Field(default_factory=list)

    evidence_status: str = (
        "Self-reported; not independently verified"
    )


class ProjectEvidenceAnalysis(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    project_id: str
    project_name: str

    evidence_items: list[ProjectEvidenceItem] = Field(
        default_factory=list
    )

    technical_contributions: list[str] = Field(
        default_factory=list
    )

    implementation_activities: list[str] = Field(
        default_factory=list
    )

    measurable_outcomes: list[str] = Field(
        default_factory=list
    )

    missing_evidence: list[str] = Field(
        default_factory=list
    )

    evidence_summary: dict[str, int] = Field(
        default_factory=dict
    )

    verification_note: str = (
        "All identified evidence is based on candidate-provided "
        "project descriptions and has not been independently verified."
    )