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

    ENGINE_VERSION = "1.1"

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
            descriptions=descriptions,
            technologies=technologies,
            bullets=resume_bullets,
            technical_highlights=technical_highlights,
            evidence=evidence,
            assessment=assessment,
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
                        bool(evidence_descriptions)
                        and description in evidence_descriptions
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

        # --------------------------------------------------
        # Quality scoring
    # --------------------------------------------------

    @staticmethod
    def _get_assessment_scores(assessment):

        scores = {}

        for dimension in assessment.get("dimensions", []):

            if not isinstance(dimension, dict):
                continue

            name = dimension.get("name")
            score = dimension.get("score")

            if (
                isinstance(name, str)
                and isinstance(score, (int, float))
                and 0 <= score <= 100
            ):
                scores[name] = score

        return scores

    @staticmethod
    def _has_quantified_outcome(text):

        return bool(
            re.search(
                r"\b\d+(?:\.\d+)?\s*(?:"
                r"%|"
                r"percent\b|"
                r"ms\b|"
                r"milliseconds\b|"
                r"seconds\b|"
                r"minutes\b|"
                r"hours\b|"
                r"users\b|"
                r"records\b|"
                r"requests\b"
                r")",
                text,
                re.IGNORECASE,
            )
        )

    def _score_description_quality(
        self,
        descriptions,
        assessment_scores,
    ):

        functionality = assessment_scores.get(
            "functionality_clarity"
        )

        completeness = assessment_scores.get(
            "evidence_completeness"
        )

        if functionality is not None and completeness is not None:

            return round(
                functionality * 0.7
                + completeness * 0.3
            )

        if not descriptions:
            return 0

        scores = []

        for description in descriptions:

            words = description.split()

            length_score = min(
                len(words) * 5,
                100,
            )

            starts_with_action = bool(
                re.match(
                    r"^(built|developed|designed|implemented|"
                    r"created|engineered|integrated|automated|"
                    r"optimized|configured|deployed|analyzed|"
                    r"analysed|managed|programmed|tested|"
                    r"refactored)\b",
                    description,
                    re.IGNORECASE,
                )
            )

            action_score = 25 if starts_with_action else 0

            scores.append(
                min(
                    round(length_score * 0.75 + action_score),
                    100,
                )
            )

        return round(sum(scores) / len(scores))

    @staticmethod
    def _score_technical_depth(
        descriptions,
        technical_highlights,
        assessment_scores,
    ):

        assessed_score = assessment_scores.get(
            "technical_depth"
        )

        if assessed_score is not None:
            return round(assessed_score)

        combined_text = " ".join(
            descriptions + technical_highlights
        ).casefold()

        technical_signals = {
            "api",
            "database",
            "architecture",
            "authentication",
            "authorization",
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
            "caching",
        }

        matches = sum(
            1
            for signal in technical_signals
            if signal in combined_text
        )

        return min(matches * 15, 100)

    @staticmethod
    def _score_implementation_evidence(
        evidence,
        bullets,
        assessment_scores,
    ):

        assessed_score = assessment_scores.get(
            "contribution_evidence"
        )

        if assessed_score is not None:
            return round(assessed_score)

        evidence_items = evidence.get(
            "evidence_items",
            [],
        )

        relevant_categories = {
            "technical_contribution",
            "implementation_activity",
        }

        supported_items = set()

        for item in evidence_items:

            if not isinstance(item, dict):
                continue

            category = item.get("category")

            if category in relevant_categories:

                text = item.get("supporting_text", "")

                if isinstance(text, str) and text.strip():
                    supported_items.add(text.strip().casefold())

        if supported_items:
            return min(len(supported_items) * 30, 100)

        action_bullets = sum(
            1
            for bullet in bullets
            if bullet.category in {
                "IMPLEMENTATION",
                "TECHNICAL_IMPLEMENTATION",
            }
        )

        # Without evidence records, generated bullets provide
        # limited documentation evidence only.
        return min(action_bullets * 15, 45)

    def _score_measurable_impact(
        self,
        descriptions,
        evidence,
        assessment_scores,
    ):

        assessed_score = assessment_scores.get(
            "measurable_impact"
        )

        if assessed_score is not None:
            return round(assessed_score)

        outcomes = set()

        for outcome in evidence.get(
            "measurable_outcomes",
            [],
        ):

            if isinstance(outcome, str) and outcome.strip():
                outcomes.add(outcome.strip())

        for item in evidence.get("evidence_items", []):

            if not isinstance(item, dict):
                continue

            if item.get("category") == "measurable_outcome":

                text = item.get("supporting_text", "")

                if isinstance(text, str) and text.strip():
                    outcomes.add(text.strip())

        # Fallback to explicitly documented outcome statements.
        if not outcomes:

            outcome_signals = {
                "improved",
                "reduced",
                "increased",
                "decreased",
                "accelerated",
                "optimized",
                "optimised",
                "saved",
            }

            for description in descriptions:

                words = set(description.casefold().split())

                if words.intersection(outcome_signals):
                    outcomes.add(description)

        if not outcomes:
            return 0

        quantified = sum(
            self._has_quantified_outcome(outcome)
            for outcome in outcomes
        )

        score = 25 + min(quantified * 75, 75)

        return min(score, 100)

    def _score_resume_presentation(
        self,
        bullets,
    ):

        if not bullets:
            return 0

        bullet_scores = []

        for bullet in bullets:

            text = bullet.text.strip()

            words = text.split()

            score = 0

            if len(words) >= 8:
                score += 35

            if bullet.category in {
                "IMPLEMENTATION",
                "TECHNICAL_IMPLEMENTATION",
            }:
                score += 30

            if self._has_quantified_outcome(text):
                score += 20

            if bullet.evidence_supported:
                score += 15

            bullet_scores.append(min(score, 100))

        return round(
            sum(bullet_scores) / len(bullet_scores)
        )

    def _calculate_presentation_score(
        self,
        descriptions,
        technologies,
        bullets,
        technical_highlights,
        evidence=None,
        assessment=None,
    ):

        evidence = evidence or {}
        assessment = assessment or {}

        assessment_scores = self._get_assessment_scores(
            assessment
        )

        # Technologies are deliberately not awarded points
        # merely because they appear in a technology list.

        dimension_scores = {
            "description_quality": (
                self._score_description_quality(
                    descriptions,
                    assessment_scores,
                )
            ),
            "technical_depth": (
                self._score_technical_depth(
                    descriptions,
                    technical_highlights,
                    assessment_scores,
                )
            ),
            "implementation_evidence": (
                self._score_implementation_evidence(
                    evidence,
                    bullets,
                    assessment_scores,
                )
            ),
            "measurable_impact": (
                self._score_measurable_impact(
                    descriptions,
                    evidence,
                    assessment_scores,
                )
            ),
            "resume_presentation": (
                self._score_resume_presentation(
                    bullets,
                )
            ),
        }

        weights = {
            "description_quality": 20,
            "technical_depth": 25,
            "implementation_evidence": 20,
            "measurable_impact": 20,
            "resume_presentation": 15,
        }

        score = sum(
            dimension_scores[name] * weights[name]
            for name in weights
        ) / 100

        return round(min(score, 100))

    @staticmethod
    def _classify_quality(score):

        if score >= 75:
            return PresentationQuality.STRONG

        if score >= 40:
            return PresentationQuality.MODERATE

        return PresentationQuality.LIMITED
