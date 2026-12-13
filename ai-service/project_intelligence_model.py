from datetime import datetime, timezone
from uuid import uuid4

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

from candidate_profile_model import EvidenceRecord


# ==========================================
# PROJECT RECORD
# ==========================================

class ProjectRecord(BaseModel):

    """
    Structured representation of an extracted resume project.

    Preserves the original project information without
    assuming that extracted claims are independently verified.
    """

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        validate_assignment=True,
    )

    project_id: str = Field(
        default_factory=lambda: str(uuid4())
    )

    project_name: str = Field(
        min_length=1,
        description="Extracted project title.",
    )

    title_provided: bool = True

    description: list[str] = Field(
        default_factory=list
    )

    technologies: list[str] = Field(
        default_factory=list
    )

    evidence: list[EvidenceRecord] = Field(
        default_factory=list
    )

    @field_validator("project_name")
    @classmethod
    def validate_project_name(cls, value):

        if not value:
            raise ValueError(
                "Project name cannot be empty."
            )

        return value

    @field_validator("description")
    @classmethod
    def validate_description(cls, descriptions):

        cleaned = []

        for item in descriptions:

            if not isinstance(item, str):
                continue

            item = item.strip()

            if item and item not in cleaned:
                cleaned.append(item)

        return cleaned

    @field_validator("technologies")
    @classmethod
    def validate_technologies(cls, technologies):

        cleaned = []
        seen = set()

        for technology in technologies:

            if not isinstance(technology, str):
                continue

            technology = technology.strip()

            if not technology:
                continue

            key = technology.casefold()

            if key not in seen:
                seen.add(key)
                cleaned.append(technology)

        return cleaned


# ==========================================
# PROJECT INTELLIGENCE PROFILE
# ==========================================

class ProjectIntelligenceProfile(BaseModel):

    """
    Collection of structured projects belonging to a candidate.
    """

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        validate_assignment=True,
    )

    profile_id: str = Field(
        default_factory=lambda: str(uuid4())
    )

    schema_version: str = "1.0"

    projects: list[ProjectRecord] = Field(
        default_factory=list
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    @model_validator(mode="after")
    def validate_unique_projects(self):

        project_ids = [
            project.project_id
            for project in self.projects
        ]

        if len(project_ids) != len(set(project_ids)):
            raise ValueError(
                "Duplicate project IDs are not allowed."
            )

        return self