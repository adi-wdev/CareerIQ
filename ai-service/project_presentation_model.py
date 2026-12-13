"""
CareerIQ Project Presentation Models.

Defines structured outputs for professional project presentation.
"""

from enum import Enum
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, model_validator


class PresentationQuality(str, Enum):
    STRONG = "STRONG"
    MODERATE = "MODERATE"
    LIMITED = "LIMITED"


class ProjectPresentationBullet(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    bullet_id: str = Field(
        default_factory=lambda: str(uuid4())
    )

    text: str = Field(min_length=1)

    category: str = Field(min_length=1)

    source_descriptions: list[str] = Field(
        default_factory=list
    )

    evidence_supported: bool = True

    independently_verified: bool = False


class ProjectPresentation(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    project_id: str

    project_name: str

    engine_version: str = "1.0"

    professional_summary: str

    resume_bullets: list[ProjectPresentationBullet] = Field(
        default_factory=list
    )

    technical_highlights: list[str] = Field(
        default_factory=list
    )

    technologies: list[str] = Field(
        default_factory=list
    )

    missing_information: list[str] = Field(
        default_factory=list
    )

    presentation_quality: PresentationQuality

    presentation_score: int = Field(
        ge=0,
        le=100,
    )

    total_bullets: int = Field(
        ge=0
    )

    human_review_required: bool = True

    independently_verified: bool = False

    @model_validator(mode="after")
    def validate_bullet_count(self):

        if self.total_bullets != len(self.resume_bullets):
            raise ValueError(
                "Total bullet count does not match resume bullets."
            )

        return self