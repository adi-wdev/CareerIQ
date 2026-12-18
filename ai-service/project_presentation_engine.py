"""
CareerIQ Project Presentation Engine.

Transforms existing project information into structured,
professional project descriptions.

The engine preserves evidence traceability and does not
invent candidate achievements or technical contributions.
"""

import re

from project_presentation_model import (
    PresentationQuality,
    ProjectPresentation,
    ProjectPresentationBullet,
)


class ProjectPresentationEngine:

    ENGINE_VERSION = "1.0"

    ACTION_VERBS = {
        "built",
        "developed",
        "designed",
        "implemented",
        "created",
        "engineered",
        "integrated",
        "automated",
        "optimized",
        "configured",
        "deployed",
        "analyzed",
        "analysed",
        "managed",
        "programmed",
        "architected",
        "constructed",
        "tested",
        "refactored",
    }

    TECHNICAL_SIGNALS = {
        "api",
        "database",
        "architecture",
        "authentication",
        "integration",
        "algorithm",
        "deployment",
        "optimization",
        "model",
        "pipeline",
        "backend",
        "frontend",
        "testing",
        "encryption",
        "microservice",
    }

    def generate_presentation(
        self,
        project,
        understanding=None,
        evidence=None,
        assessment=None,
    ):
        """
        Generate a professional project presentation.

        Inputs may be Pydantic models or dictionaries.
        """

        project = self._to_dict(project)

        understanding = (
            self._to_dict(understanding)
            if understanding is not None
            else {}
        )

        evidence = (
            self._to_dict(evidence)
            if evidence is not None
            else {}
        )

        assessment = (
            self._to_dict(assessment)
            if assessment is not None
            else {}
        )

        self._validate_project(project)

        project_id = project["project_id"]
        project_name = project["project_name"]

        self._validate_project_ids(
            project_id,
            understanding,
            evidence,
            assessment,
        )

        descriptions = self._clean_descriptions(
            project.get("description", [])
        )

        technologies = self._clean_technologies(
            project.get("technologies", [])
        )

        missing_information = []

        if not descriptions:
            missing_information.append(
                "A clear project description is missing."
            )

        if not technologies:
            missing_information.append(
                "Project technologies are not documented."
            )

        # --------------------------------------------------
        # Professional summary
        # --------------------------------------------------

        professional_summary = (
            self._generate_summary(
                project_name,
                descriptions,
                understanding,
                technologies,
            )
        )

        # --------------------------------------------------
        # Resume bullets
        # --------------------------------------------------

        resume_bullets = self._generate_bullets(
            descriptions,
            evidence,
        )

        if not resume_bullets and descriptions:
            missing_information.append(
                "Descriptions should include clearer "
                "implementation activities or contributions."
            )

        # --------------------------------------------------
        # Technical highlights
        # --------------------------------------------------

        technical_highlights = (
            self._generate_technical_highlights(
                descriptions,
                understanding,
            )
        )

        # --------------------------------------------------
        # Evidence and completeness checks
        # --------------------------------------------------

        evidence_missing = evidence.get(
            "missing_evidence",
            [],
        )

        for item in evidence_missing:

            item = str(item).strip()

            if item and item not in missing_information:
                missing_information.append(item)

        # --------------------------------------------------
        # Presentation quality
        # --------------------------------------------------

        score = self._calculate_presentation_score(
            descriptions,
            technologies,
            resume_bullets,
            technical_highlights,
        )

        quality = self._classify_quality(score)

        return ProjectPresentation(
            project_id=project_id,
            project_name=project_name,
            engine_version=self.ENGINE_VERSION,
            professional_summary=professional_summary,
            resume_bullets=resume_bullets,
            technical_highlights=technical_highlights,
            technologies=technologies,
            missing_information=missing_information,
            presentation_quality=quality,
            presentation_score=score,
            total_bullets=len(resume_bullets),
        )

    # --------------------------------------------------
    # Input handling
    # --------------------------------------------------

    @staticmethod
    def _to_dict(value):

        if hasattr(value, "model_dump"):
            return value.model_dump()

        if isinstance(value, dict):
            return value

        raise ValueError(
            "Input must be a Pydantic model or dictionary."
        )

    @staticmethod
    def _validate_project(project):

        required = [
            "project_id",
            "project_name",
        ]

        for field in required:

            if field not in project:
                raise ValueError(
                    f"Project is missing '{field}'."
                )

        if not isinstance(project["project_name"], str):
            raise ValueError(
                "Project name must be a string."
            )

        if not project["project_name"].strip():
            raise ValueError(
                "Project name cannot be empty."
            )

        if not isinstance(
            project.get("description", []),
            list,
        ):
            raise ValueError(
                "Project descriptions must be a list."
            )

        if not isinstance(
            project.get("technologies", []),
            list,
        ):
            raise ValueError(
                "Project technologies must be a list."
            )

    @staticmethod
    def _validate_project_ids(
        project_id,
        understanding,
        evidence,
        assessment,
    ):

        for source_name, source in [
            ("understanding", understanding),
            ("evidence", evidence),
            ("assessment", assessment),
        ]:

            source_id = source.get("project_id")

            if source_id is not None and source_id != project_id:

                raise ValueError(
                    f"Project ID mismatch in {source_name}."
                )

    # --------------------------------------------------
    # Data cleaning
    # --------------------------------------------------

    @staticmethod
    def _clean_descriptions(descriptions):

        cleaned = []
        seen = set()

        for description in descriptions:

            if not isinstance(description, str):
                continue

            description = description.strip()

            if not description:
                continue

            key = description.casefold()

            if key not in seen:
                seen.add(key)
                cleaned.append(description)

        return cleaned

    @staticmethod
    def _clean_technologies(technologies):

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

    # --------------------------------------------------
    # Summary generation
    # --------------------------------------------------

    @staticmethod
    def _generate_summary(
        project_name,
        descriptions,
        understanding,
        technologies,
    ):

        purpose = understanding.get("purpose")

        if isinstance(purpose, str) and purpose.strip():
            summary = purpose.strip()

        elif descriptions:
            summary = descriptions[0]

        else:
            summary = (
                "Project details require additional information."
            )

        summary = summary.rstrip(" .")

        # Include the actual project name.
        summary = f"{project_name}: {summary}"

        if technologies:

            technology_text = ", ".join(technologies)

            summary += (
                f". Technologies documented: {technology_text}"
            )

        return summary + "."

    # --------------------------------------------------
    # Resume bullet generation
    # --------------------------------------------------

    def _generate_bullets(
        self,
        descriptions,
        evidence,
    ):

        bullets = []

        evidence_descriptions = self._get_evidence_descriptions(
            evidence
        )

        for description in descriptions:

            category = self._classify_description(
                description
            )

            text = self._normalize_sentence(
                description
            )

            bullets.append(
                ProjectPresentationBullet(
                    text=text,
                    category=category,
                    source_descriptions=[
                        description
                    ],
                    evidence_supported=(
                        description in evidence_descriptions
                        or not evidence_descriptions
                    ),
                )
            )

        return bullets

    @staticmethod
    def _get_evidence_descriptions(evidence):

        descriptions = set()

        for item in evidence.get("evidence_items", []):

            if not isinstance(item, dict):
                continue

            supporting_text = item.get(
                "supporting_text"
            )

            if isinstance(supporting_text, str):
                descriptions.add(supporting_text.strip())

        return descriptions

    def _classify_description(self, description):

        text = description.casefold()

        if any(
            signal in text
            for signal in self.TECHNICAL_SIGNALS
        ):
            return "TECHNICAL_IMPLEMENTATION"

        if any(
            verb in text.split()
            for verb in self.ACTION_VERBS
        ):
            return "IMPLEMENTATION"

        return "PROJECT_FUNCTIONALITY"

    @staticmethod
    def _normalize_sentence(description):

        description = description.strip()

        if not description:
            return description

        description = re.sub(
            r"\s+",
            " ",
            description,
        )

        if description[-1] not in ".!?":
            description += "."

        return description

    # --------------------------------------------------
    # Technical highlights
    # --------------------------------------------------

    @staticmethod
    def _generate_technical_highlights(
        descriptions,
        understanding,
    ):

        highlights = []

        components = understanding.get(
            "technical_components",
            [],
        )

        # Support both category-based dictionaries and lists.
        if isinstance(components, dict):

            flattened = []

            for value in components.values():

                if isinstance(value, list):
                    flattened.extend(value)

                else:
                    flattened.append(value)

            components = flattened

        if not isinstance(components, list):
            components = []

        for component in components:

            if isinstance(component, str):
                value = component.strip()

            elif isinstance(component, dict):
                value = str(
                    component.get("name", "")
                ).strip()

            else:
                continue

            if value and value not in highlights:
                highlights.append(value)

        if not highlights:

            for description in descriptions:

                text = description.strip()

                if text and text not in highlights:
                    highlights.append(text)

        return highlights

    # --------------------------------------------------
    # Quality scoring
    # --------------------------------------------------

    @staticmethod
    def _calculate_presentation_score(
        descriptions,
        technologies,
        bullets,
        technical_highlights,
    ):

        score = 0

        if descriptions:
            score += 25

        if len(descriptions) >= 2:
            score += 15

        if technologies:
            score += 20

        if bullets:
            score += 20

        if technical_highlights:
            score += 20

        return min(score, 100)

    @staticmethod
    def _classify_quality(score):

        if score >= 75:
            return PresentationQuality.STRONG

        if score >= 40:
            return PresentationQuality.MODERATE

        return PresentationQuality.LIMITED