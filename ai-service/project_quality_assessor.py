from project_intelligence_model import ProjectRecord

from project_evidence_analyzer import ProjectEvidenceAnalyzer

from project_evidence_model import ProjectEvidenceAnalysis

from project_quality_model import (
    ProjectQualityAssessment,
    ProjectQualityDimension,
    ProjectQualityRating,
)


class ProjectQualityAssessor:
    """
    Evaluates the quality and completeness of project documentation.

    This is not an independent evaluation of the actual software.
    Scores reflect only information explicitly available in the
    candidate-provided project record.
    """

    ENGINE_VERSION = "1.0"

    DIMENSION_WEIGHTS = {
        "technical_depth": 20,
        "functionality_clarity": 20,
        "contribution_evidence": 25,
        "measurable_impact": 15,
        "evidence_completeness": 20,
    }

    TECHNICAL_DEPTH_SIGNALS = {
        "architecture",
        "authentication",
        "authorization",
        "database",
        "api",
        "rest api",
        "integration",
        "deployment",
        "testing",
        "optimization",
        "caching",
        "algorithm",
        "pipeline",
        "model",
        "microservice",
        "encryption",
        "real-time",
        "real time",
    }

    FUNCTIONALITY_SIGNALS = {
        "manages",
        "processes",
        "generates",
        "analyzes",
        "analyses",
        "summarizes",
        "recommends",
        "enables",
        "supports",
        "allows",
        "provides",
        "automates",
        "tracks",
        "converts",
        "retrieves",
        "stores",
        "displays",
        "calculates",
    }

    OUTCOME_SIGNALS = {
        "improved",
        "reduced",
        "increased",
        "decreased",
        "optimized",
        "accelerated",
        "simplified",
        "streamlined",
        "enabled",
        "automated",
    }

    def __init__(self):
        self.evidence_analyzer = ProjectEvidenceAnalyzer()

    def assess_project(
        self,
        project: ProjectRecord,
        evidence_analysis: ProjectEvidenceAnalysis | None = None,
    ) -> ProjectQualityAssessment:

        if evidence_analysis is None:
            evidence_analysis = (
                self.evidence_analyzer.analyze_project(project)
            )

        descriptions = self._clean_descriptions(
            project.description
        )

        combined_text = " ".join(descriptions).casefold()

        scores = {
            "technical_depth": self._score_technical_depth(
                project,
                combined_text,
            ),
            "functionality_clarity": self._score_functionality(
                descriptions,
                combined_text,
            ),
            "contribution_evidence": self._score_contributions(
                evidence_analysis
            ),
            "measurable_impact": self._score_impact(
                evidence_analysis,
                combined_text,
            ),
            "evidence_completeness": self._score_completeness(
                project,
                evidence_analysis,
            ),
        }

        explanations = self._build_explanations(
            scores,
            project,
            evidence_analysis,
        )

        dimensions = [
            ProjectQualityDimension(
                name=name,
                score=score,
                weight=self.DIMENSION_WEIGHTS[name],
                explanation=explanations[name],
            )
            for name, score in scores.items()
        ]

        total_score = round(
            sum(
                dimension.score * dimension.weight
                for dimension in dimensions
            ) / 100
        )

        rating = self._get_rating(total_score)

        strengths = self._identify_strengths(
            scores,
            explanations,
        )

        improvement_areas = self._identify_improvements(
            scores,
            explanations,
        )

        return ProjectQualityAssessment(
            project_id=project.project_id,
            project_name=project.project_name,
            total_score=total_score,
            rating=rating,
            dimensions=dimensions,
            strengths=strengths,
            improvement_areas=improvement_areas,
            evidence_summary=evidence_analysis.evidence_summary,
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

    def _score_technical_depth(
        self,
        project: ProjectRecord,
        text: str,
    ) -> int:

        score = 0

        if project.technologies:
            score += 5

        if len(project.technologies) >= 3:
            score += 3

        matched_signals = self._find_signals(
            text,
            self.TECHNICAL_DEPTH_SIGNALS,
        )

        score += min(len(matched_signals) * 3, 12)

        return round(min(score, 20) / 20 * 100)

    def _score_functionality(
        self,
        descriptions: list[str],
        text: str,
    ) -> int:

        if not descriptions:
            return 0

        score = 5

        if len(descriptions) >= 2:
            score += 5

        if len(descriptions) >= 3:
            score += 3

        matched_signals = self._find_signals(
            text,
            self.FUNCTIONALITY_SIGNALS,
        )

        score += min(len(matched_signals) * 2, 7)

        return round(min(score, 20) / 20 * 100)

    @staticmethod
    def _score_contributions(
        evidence: ProjectEvidenceAnalysis,
    ) -> int:

        technical_count = len(
            evidence.technical_contributions
        )

        implementation_count = len(
            evidence.implementation_activities
        )

        score = 0

        if technical_count >= 1:
            score += 10

        if technical_count >= 2:
            score += 5

        if implementation_count >= 1:
            score += 5

        if implementation_count >= 2:
            score += 5

        return round(min(score, 25) / 25 * 100)

    def _score_impact(
        self,
        evidence: ProjectEvidenceAnalysis,
        text: str,
    ) -> int:

        if evidence.measurable_outcomes:
            return 100

        matched_signals = self._find_signals(
            text,
            self.OUTCOME_SIGNALS,
        )

        if matched_signals:
            return 33

        return 0

    @staticmethod
    def _score_completeness(
        project: ProjectRecord,
        evidence: ProjectEvidenceAnalysis,
    ) -> int:

        score = 0

        if project.description:
            score += 5

        if len(project.description) >= 2:
            score += 3

        if project.technologies:
            score += 4

        if evidence.technical_contributions:
            score += 3

        if evidence.implementation_activities:
            score += 3

        if evidence.measurable_outcomes:
            score += 2

        return round(min(score, 20) / 20 * 100)

    @staticmethod
    def _find_signals(
        text: str,
        signals: set[str],
    ) -> list[str]:

        import re

        matches = []

        for signal in sorted(signals):
            pattern = (
                r"(?<!\w)"
                + re.escape(signal)
                + r"(?!\w)"
            )

            if re.search(pattern, text):
                matches.append(signal)

        return matches

    def _build_explanations(
        self,
        scores: dict[str, int],
        project: ProjectRecord,
        evidence: ProjectEvidenceAnalysis,
    ) -> dict[str, str]:

        explanations = {}

        if scores["technical_depth"] >= 70:
            explanations["technical_depth"] = (
                "The description identifies multiple technical "
                "components or implementation concepts."
            )
        elif scores["technical_depth"] > 0:
            explanations["technical_depth"] = (
                "Some technical information is available, "
                "but deeper implementation details are limited."
            )
        else:
            explanations["technical_depth"] = (
                "No explicit technical implementation details "
                "were identified."
            )

        if scores["functionality_clarity"] >= 70:
            explanations["functionality_clarity"] = (
                "The project description provides several details "
                "about its functionality."
            )
        elif scores["functionality_clarity"] > 0:
            explanations["functionality_clarity"] = (
                "Some project functionality is described, "
                "but additional details would improve clarity."
            )
        else:
            explanations["functionality_clarity"] = (
                "Project functionality is not sufficiently described."
            )

        if evidence.technical_contributions:
            explanations["contribution_evidence"] = (
                f"Identified {len(evidence.technical_contributions)} "
                "description(s) containing technical contribution "
                "language."
            )
        else:
            explanations["contribution_evidence"] = (
                "No explicit technical contribution was identified."
            )

        if evidence.measurable_outcomes:
            explanations["measurable_impact"] = (
                "The project description includes measurable "
                "outcome claims."
            )
        else:
            explanations["measurable_impact"] = (
                "No quantified outcome was identified. "
                "Genuine measurable results could strengthen "
                "the project description."
            )

        if scores["evidence_completeness"] >= 70:
            explanations["evidence_completeness"] = (
                "The project includes several useful information "
                "and evidence elements."
            )
        elif scores["evidence_completeness"] > 0:
            explanations["evidence_completeness"] = (
                "Some useful information is available, "
                "but important evidence is missing."
            )
        else:
            explanations["evidence_completeness"] = (
                "The available project information is insufficient "
                "for a detailed assessment."
            )

        return explanations

    @staticmethod
    def _get_rating(
        score: int,
    ) -> ProjectQualityRating:

        if score >= 75:
            return ProjectQualityRating.STRONG_DOCUMENTATION

        if score >= 45:
            return ProjectQualityRating.MODERATE_DOCUMENTATION

        return ProjectQualityRating.LIMITED_DOCUMENTATION

    @staticmethod
    def _identify_strengths(
        scores: dict[str, int],
        explanations: dict[str, str],
    ) -> list[str]:

        return [
            explanations[name]
            for name, score in scores.items()
            if score >= 70
        ]

    @staticmethod
    def _identify_improvements(
        scores: dict[str, int],
        explanations: dict[str, str],
    ) -> list[str]:

        return [
            explanations[name]
            for name, score in scores.items()
            if score < 70
        ]