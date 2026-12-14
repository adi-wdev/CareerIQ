from collections import Counter
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from project_intelligence_model import (
    ProjectRecord,
    ProjectIntelligenceProfile,
)


PROJECT_TYPE_KEYWORDS = {
    "AI/ML Application": [
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "ai-powered",
        "ai powered",
        "ai application",
        "ai-based application",
        "ai powered application",
        "natural language processing",
        "nlp",
        "neural network",
        "generative ai",
        "llm",
    ],
    "Web Application": [
        "web application",
        "web app",
        "website",
        "full-stack",
        "full stack",
        "frontend",
        "user interface",
        "browser",
    ],
    "Mobile Application": [
        "mobile application",
        "mobile app",
        "android app",
        "ios app",
        "mobile platform",
    ],
    "Desktop Application": [
        "desktop application",
        "desktop app",
        "desktop software",
    ],
    "Data Analytics Project": [
        "data analysis",
        "data analytics",
        "data visualization",
        "dashboard",
        "business intelligence",
        "data processing",
    ],
    "Automation Tool": [
        "automation",
        "automated workflow",
        "automate",
        "automation tool",
        "script",
    ],
    "API/Backend Service": [
        "rest api",
        "restful api",
        "backend service",
        "api service",
        "microservice",
        "server-side",
    ],
    "Academic/Algorithmic Project": [
        "algorithm",
        "data structure",
        "compiler",
        "compression",
        "sorting",
        "searching",
        "optimization algorithm",
    ],
}


TECHNOLOGY_CATEGORIES = {
    "Programming Language": {
        "python", "java", "javascript", "typescript", "c", "c++",
        "c#", "go", "rust", "php", "ruby",
    },
    "Frontend": {
        "react", "angular", "vue", "html", "css", "next.js",
        "bootstrap", "tailwind css",
    },
    "Backend": {
        "node.js", "express.js", "spring boot", "django",
        "flask", "fastapi", "laravel",
    },
    "Database": {
        "mysql", "postgresql", "sqlite", "mongodb",
        "redis", "oracle",
    },
    "AI/ML": {
        "artificial intelligence", "machine learning",
        "tensorflow", "pytorch", "scikit-learn",
        "gemini api", "openai api",
    },
    "Cloud/Infrastructure": {
        "aws", "azure", "google cloud", "docker",
        "kubernetes",
    },
}


class ProjectUnderstanding(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    project_id: str
    project_name: str

    project_type: str = "Unclassified"

    purpose: Optional[str] = None

    functionality: list[str] = Field(default_factory=list)

    technical_components: dict[str, list[str]] = Field(
        default_factory=dict
    )

    technologies: list[str] = Field(default_factory=list)

    evidence_basis: list[str] = Field(default_factory=list)

    confidence: str = "Low"

    limitations: list[str] = Field(default_factory=list)


class ProjectUnderstandingEngine:
    """
    Converts extracted project records into explainable
    project understanding profiles.

    The engine only uses explicitly extracted descriptions
    and technologies. It does not generate unsupported claims.
    """

    ENGINE_VERSION = "1.0"

    def understand_project(
        self,
        project: ProjectRecord,
    ) -> ProjectUnderstanding:

        descriptions = self._clean_descriptions(
            project.description
        )

        technologies = list(project.technologies)

        combined_text = " ".join(descriptions).casefold()

        project_type = self._classify_project_type(
            combined_text
        )

        purpose = self._extract_purpose(descriptions)

        functionality = self._extract_functionality(
            descriptions
        )

        technical_components = self._classify_technologies(
            technologies
        )

        evidence_basis = self._build_evidence_basis(
            descriptions,
            technologies,
        )

        confidence = self._calculate_confidence(
            descriptions,
            technologies,
            project_type,
        )

        limitations = self._identify_limitations(
            descriptions,
            technologies,
            project_type,
        )

        return ProjectUnderstanding(
            project_id=project.project_id,
            project_name=project.project_name,
            project_type=project_type,
            purpose=purpose,
            functionality=functionality,
            technical_components=technical_components,
            technologies=technologies,
            evidence_basis=evidence_basis,
            confidence=confidence,
            limitations=limitations,
        )

    def understand_profile(
        self,
        profile: ProjectIntelligenceProfile,
    ) -> list[ProjectUnderstanding]:

        return [
            self.understand_project(project)
            for project in profile.projects
        ]

    @staticmethod
    def _clean_descriptions(
        descriptions: list[str],
    ) -> list[str]:

        cleaned = []
        seen = set()

        for description in descriptions:
            if not isinstance(description, str):
                continue

            description = " ".join(description.split())

            if not description:
                continue

            key = description.casefold()

            if key not in seen:
                seen.add(key)
                cleaned.append(description)

        return cleaned

    @staticmethod
    def _classify_project_type(text: str) -> str:

        if not text:
            return "Unclassified"

        # Normalize text to make keyword matching case-insensitive.
        text = text.casefold()

        matched_types = []

        for project_type, keywords in PROJECT_TYPE_KEYWORDS.items():
            if any(keyword.casefold() in text for keyword in keywords):
                matched_types.append(project_type)

        if not matched_types:
            return "Unclassified"

        # AI applications may expose APIs without being hybrid projects.
        if "AI/ML Application" in matched_types:
            application_types = {
                "Web Application",
                "Mobile Application",
                "Desktop Application",
            }

            if application_types.intersection(matched_types):
                return "Hybrid / Multiple Types"

            return "AI/ML Application"

        if len(matched_types) > 1:
            return "Hybrid / Multiple Types"

        return matched_types[0]

    @staticmethod
    def _extract_purpose(
        descriptions: list[str],
    ) -> Optional[str]:

        if not descriptions:
            return None

        # The first extracted description is used as the
        # primary purpose statement without rewriting it.
        return descriptions[0]

    @staticmethod
    def _extract_functionality(
        descriptions: list[str],
    ) -> list[str]:

        if len(descriptions) <= 1:
            return []

        return descriptions[1:]

    @staticmethod
    def _classify_technologies(
        technologies: list[str],
    ) -> dict[str, list[str]]:

        categorized = {
            category: []
            for category in TECHNOLOGY_CATEGORIES
        }

        categorized["Other"] = []

        for technology in technologies:
            normalized = technology.casefold().strip()

            matched_category = None

            for category, known_technologies in (
                TECHNOLOGY_CATEGORIES.items()
            ):
                if normalized in known_technologies:
                    matched_category = category
                    break

            if matched_category:
                categorized[matched_category].append(technology)
            else:
                categorized["Other"].append(technology)

        return {
            category: values
            for category, values in categorized.items()
            if values
        }

    @staticmethod
    def _build_evidence_basis(
        descriptions: list[str],
        technologies: list[str],
    ) -> list[str]:

        evidence = []

        if descriptions:
            evidence.append(
                "Project descriptions were available."
            )

        if technologies:
            evidence.append(
                "An explicit technology list was available."
            )

        if not descriptions:
            evidence.append(
                "No project description was available."
            )

        if not technologies:
            evidence.append(
                "No technologies were explicitly identified."
            )

        return evidence

    @staticmethod
    def _calculate_confidence(
        descriptions: list[str],
        technologies: list[str],
        project_type: str,
    ) -> str:

        score = 0

        if descriptions:
            score += 2

        if len(descriptions) >= 2:
            score += 1

        if technologies:
            score += 1

        if project_type != "Unclassified":
            score += 1

        if score >= 4:
            return "High"

        if score >= 2:
            return "Medium"

        return "Low"

    @staticmethod
    def _identify_limitations(
        descriptions: list[str],
        technologies: list[str],
        project_type: str,
    ) -> list[str]:

        limitations = []

        if not descriptions:
            limitations.append(
                "Project purpose and functionality cannot "
                "be assessed because descriptions are missing."
            )

        elif len(descriptions) == 1:
            limitations.append(
                "Only one description is available. "
                "Detailed functionality may be incomplete."
            )

        if not technologies:
            limitations.append(
                "No explicit technologies were provided."
            )

        if project_type == "Unclassified":
            limitations.append(
                "Project type could not be determined "
                "from the available description."
            )

        limitations.append(
            "Project ownership, implementation quality, "
            "and independent verification have not been assessed."
        )

        return limitations