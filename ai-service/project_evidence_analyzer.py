import re

from project_intelligence_model import ProjectRecord

from project_evidence_model import (
    ProjectEvidenceAnalysis,
    ProjectEvidenceCategory,
    ProjectEvidenceItem,
)


class ProjectEvidenceAnalyzer:
    """
    Identifies explicit evidence in project descriptions.

    Detects:
    - Technical contributions
    - Implementation activities
    - Measurable outcomes

    All findings remain self-reported and are not treated
    as independently verified claims.
    """

    ENGINE_VERSION = "1.0"

    TECHNICAL_CONTRIBUTION_TERMS = {
        "built",
        "developed",
        "designed",
        "engineered",
        "created",
        "implemented",
        "programmed",
        "architected",
        "constructed",
    }

    IMPLEMENTATION_ACTIVITY_TERMS = {
        "integrated",
        "deployed",
        "configured",
        "tested",
        "debugged",
        "optimized",
        "automated",
        "migrated",
        "maintained",
        "refactored",
        "connected",
        "implemented",
    }

    MEASURABLE_OUTCOME_PATTERNS = [
        r"\b\d+(?:\.\d+)?\s*%",
        r"\b\d+(?:\.\d+)?\s*(?:ms|milliseconds|seconds|minutes|hours)\b",
        r"\b\d+(?:\.\d+)?\s*(?:users|customers|clients|records|files|requests|transactions)\b",
        r"\b(?:increased|decreased|reduced|improved|saved|processed|handled|achieved)\b.{0,100}\b\d+(?:\.\d+)?\b",
    ]

    def analyze_project(
        self,
        project: ProjectRecord,
    ) -> ProjectEvidenceAnalysis:

        descriptions = self._clean_descriptions(
            project.description
        )

        evidence_items = []

        for description in descriptions:
            evidence_items.extend(
                self._analyze_description(description)
            )

        technical_contributions = self._extract_category_text(
            evidence_items,
            ProjectEvidenceCategory.TECHNICAL_CONTRIBUTION,
        )

        implementation_activities = self._extract_category_text(
            evidence_items,
            ProjectEvidenceCategory.IMPLEMENTATION_ACTIVITY,
        )

        measurable_outcomes = self._extract_category_text(
            evidence_items,
            ProjectEvidenceCategory.MEASURABLE_OUTCOME,
        )

        missing_evidence = self._identify_missing_evidence(
            technical_contributions,
            implementation_activities,
            measurable_outcomes,
            project.technologies,
            descriptions,
        )

        evidence_summary = {
            "technical_contributions": len(
                technical_contributions
            ),
            "implementation_activities": len(
                implementation_activities
            ),
            "measurable_outcomes": len(
                measurable_outcomes
            ),
            "total_evidence_items": len(evidence_items),
        }

        return ProjectEvidenceAnalysis(
            project_id=project.project_id,
            project_name=project.project_name,
            evidence_items=evidence_items,
            technical_contributions=technical_contributions,
            implementation_activities=implementation_activities,
            measurable_outcomes=measurable_outcomes,
            missing_evidence=missing_evidence,
            evidence_summary=evidence_summary,
        )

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

    def _analyze_description(
        self,
        description: str,
    ) -> list[ProjectEvidenceItem]:

        evidence = []

        normalized = description.casefold()

        technical_terms = self._find_matching_terms(
            normalized,
            self.TECHNICAL_CONTRIBUTION_TERMS,
        )

        implementation_terms = self._find_matching_terms(
            normalized,
            self.IMPLEMENTATION_ACTIVITY_TERMS,
        )

        measurable_matches = self._find_measurable_outcomes(
            description
        )

        if technical_terms:
            evidence.append(
                ProjectEvidenceItem(
                    category=(
                        ProjectEvidenceCategory.TECHNICAL_CONTRIBUTION
                    ),
                    supporting_text=description,
                    matched_terms=technical_terms,
                )
            )

        if implementation_terms:
            evidence.append(
                ProjectEvidenceItem(
                    category=(
                        ProjectEvidenceCategory.IMPLEMENTATION_ACTIVITY
                    ),
                    supporting_text=description,
                    matched_terms=implementation_terms,
                )
            )

        if measurable_matches:
            evidence.append(
                ProjectEvidenceItem(
                    category=(
                        ProjectEvidenceCategory.MEASURABLE_OUTCOME
                    ),
                    supporting_text=description,
                    matched_terms=measurable_matches,
                )
            )

        return evidence

    @staticmethod
    def _find_matching_terms(
        text: str,
        terms: set[str],
    ) -> list[str]:

        matches = []

        for term in sorted(terms):
            pattern = (
                r"(?<!\w)"
                + re.escape(term)
                + r"(?!\w)"
            )

            if re.search(pattern, text):
                matches.append(term)

        return matches

    def _find_measurable_outcomes(
        self,
        description: str,
    ) -> list[str]:

        matches = []

        for pattern in self.MEASURABLE_OUTCOME_PATTERNS:
            for match in re.finditer(
                pattern,
                description,
                re.IGNORECASE,
            ):
                value = match.group(0).strip()

                if value not in matches:
                    matches.append(value)

        return matches

    @staticmethod
    def _extract_category_text(
        evidence_items: list[ProjectEvidenceItem],
        category: ProjectEvidenceCategory,
    ) -> list[str]:

        results = []
        seen = set()

        for item in evidence_items:
            if item.category != category:
                continue

            text = item.supporting_text

            key = text.casefold()

            if key not in seen:
                seen.add(key)
                results.append(text)

        return results

    @staticmethod
    def _identify_missing_evidence(
        technical_contributions: list[str],
        implementation_activities: list[str],
        measurable_outcomes: list[str],
        technologies: list[str],
        descriptions: list[str],
    ) -> list[str]:

        missing = []

        if not descriptions:
            missing.append(
                "Project descriptions are missing. "
                "The candidate should explain what the project does."
            )

        if not technical_contributions:
            missing.append(
                "No explicit technical contribution was identified. "
                "Describe what was personally built or developed."
            )

        if not implementation_activities:
            missing.append(
                "No implementation activities were identified. "
                "Explain how the project was implemented, tested, "
                "integrated or deployed."
            )

        if not measurable_outcomes:
            missing.append(
                "No measurable outcomes were identified. "
                "Include genuine metrics or observable results "
                "where available."
            )

        if not technologies:
            missing.append(
                "No technologies were explicitly listed."
            )

        return missing