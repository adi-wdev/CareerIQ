from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, model_validator


class ProjectSkillCategory(str, Enum):
    PROGRAMMING_LANGUAGE = "PROGRAMMING_LANGUAGE"
    BACKEND = "BACKEND"
    FRONTEND = "FRONTEND"
    DATABASE = "DATABASE"
    AI_ML = "AI_ML"
    DEVOPS_CLOUD = "DEVOPS_CLOUD"
    TESTING = "TESTING"
    DATA_ANALYSIS = "DATA_ANALYSIS"
    TOOLS = "TOOLS"
    OTHER = "OTHER"


class ProjectSkillEvidenceType(str, Enum):
    TECHNOLOGY_LIST = "TECHNOLOGY_LIST"
    PROJECT_DESCRIPTION = "PROJECT_DESCRIPTION"
    TECHNICAL_COMPONENT = "TECHNICAL_COMPONENT"


class ProjectSkillEvidenceStrength(str, Enum):
    LISTED_ONLY = "LISTED_ONLY"
    DESCRIPTION_SUPPORTED = "DESCRIPTION_SUPPORTED"
    MULTIPLE_SOURCES = "MULTIPLE_SOURCES"


class ProjectSkillEvidence(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    evidence_type: ProjectSkillEvidenceType

    source_text: str = Field(min_length=1)

    evidence_strength: ProjectSkillEvidenceStrength

    independently_verified: bool = False


class ProjectSkill(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    skill_name: str = Field(min_length=1)

    category: ProjectSkillCategory

    evidence: list[ProjectSkillEvidence] = Field(
        default_factory=list
    )

    evidence_strength: ProjectSkillEvidenceStrength

    listed_as_technology: bool = False

    demonstrated_in_description: bool = False

    proficiency_assessed: bool = False

    independently_verified: bool = False

    @model_validator(mode="after")
    def validate_evidence_state(self):

        if not self.evidence:
            raise ValueError(
                "Every project skill must contain supporting evidence."
            )

        if (
            self.listed_as_technology
            and not any(
                item.evidence_type
                == ProjectSkillEvidenceType.TECHNOLOGY_LIST
                for item in self.evidence
            )
        ):
            raise ValueError(
                "Listed technologies must have technology-list evidence."
            )

        if (
            self.demonstrated_in_description
            and not any(
                item.evidence_type
                == ProjectSkillEvidenceType.PROJECT_DESCRIPTION
                for item in self.evidence
            )
        ):
            raise ValueError(
                "Demonstrated skills must have description evidence."
            )

        return self


class ProjectSkillAnalysis(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    project_id: str

    project_name: str

    engine_version: str = "1.0"

    skills: list[ProjectSkill] = Field(
        default_factory=list
    )

    total_skills: int = Field(ge=0)

    listed_skills: int = Field(ge=0)

    demonstrated_skills: int = Field(ge=0)

    listed_only_skills: int = Field(ge=0)

    categories_identified: list[ProjectSkillCategory] = Field(
        default_factory=list
    )

    summary: str

    limitations: list[str] = Field(
        default_factory=list
    )

    independently_verified: bool = False

    proficiency_assessed: bool = False

    human_review_required: bool = True

    @model_validator(mode="after")
    def validate_skill_counts(self):

        if self.total_skills != len(self.skills):
            raise ValueError(
                "Total skills count does not match skill records."
            )

        expected_listed = sum(
            skill.listed_as_technology
            for skill in self.skills
        )

        expected_demonstrated = sum(
            skill.demonstrated_in_description
            for skill in self.skills
        )

        expected_listed_only = sum(
            skill.evidence_strength
            == ProjectSkillEvidenceStrength.LISTED_ONLY
            for skill in self.skills
        )

        if self.listed_skills != expected_listed:
            raise ValueError(
                "Listed skills count is incorrect."
            )

        if self.demonstrated_skills != expected_demonstrated:
            raise ValueError(
                "Demonstrated skills count is incorrect."
            )

        if self.listed_only_skills != expected_listed_only:
            raise ValueError(
                "Listed-only skills count is incorrect."
            )

        return self