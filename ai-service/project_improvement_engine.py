"""
CareerIQ Project Improvement Engine.

Transforms Project Quality Assessments and Project Evidence
Analyses into actionable, prioritized improvement plans.

The engine does not invent project features, contributions,
measurements, or achievements.

All recommendations are based on available documentation.
"""

from project_improvement_model import (
    ImprovementCategory,
    ImprovementPriority,
    ProjectImprovementPlan,
    ProjectImprovementRecommendation,
)


class ProjectImprovementEngine:

    ENGINE_VERSION = "1.0"

    DIMENSION_RECOMMENDATIONS = {

        "technical_depth": {
            "category": ImprovementCategory.TECHNICAL_DEPTH,

            "title": "Improve technical depth documentation",

            "rationale": (
                "The available project documentation provides "
                "limited evidence of technical implementation "
                "or engineering decisions."
            ),

            "actions": [
                "Explain the technical architecture used in the project.",
                "Describe important implementation decisions.",
                "Document relevant algorithms, APIs, database "
                "design, integrations, or system components "
                "that were actually implemented.",
                "Explain technical challenges encountered "
                "and how they were addressed."
            ],

            "benefit": (
                "Provides a clearer understanding of the "
                "technical complexity and engineering work "
                "demonstrated by the project."
            ),
        },

        "functionality_clarity": {
            "category": ImprovementCategory.FUNCTIONALITY_CLARITY,

            "title": "Clarify project functionality",

            "rationale": (
                "The project description contains some functionality "
                "details, but additional clarity would help explain "
                "the system's main purpose and behavior."
            ),

            "actions": [
                "Describe the primary problem addressed by the project.",
                "Explain the main functionality implemented.",
                "Describe how users or other systems interact with it.",
                "Separate implemented functionality from planned features."
            ],

            "benefit": (
                "Makes the project's purpose and practical "
                "functionality easier to understand."
            ),
        },

        "contribution_evidence": {
            "category": ImprovementCategory.CONTRIBUTION_EVIDENCE,

            "title": "Strengthen implementation and contribution evidence",

            "rationale": (
                "The available descriptions do not clearly "
                "demonstrate the candidate's individual "
                "technical contributions."
            ),

            "actions": [
                "Identify the components personally developed.",
                "Explain which implementation activities "
                "were personally performed.",
                "Distinguish individual contributions from "
                "team-level work.",
                "Include relevant technical examples "
                "where available."
            ],

            "benefit": (
                "Helps reviewers understand the candidate's "
                "actual role and contribution to the project."
            ),
        },

        "measurable_impact": {
            "category": ImprovementCategory.MEASURABLE_IMPACT,

            "title": "Document genuine project outcomes",

            "rationale": (
                "The current documentation contains limited "
                "evidence of measurable project outcomes."
            ),

            "actions": [
                "Identify outcomes that can genuinely be measured.",
                "Record before-and-after measurements "
                "where reliable data exists.",
                "Document actual usage, performance, "
                "or processing improvements if measured.",
                "If numerical measurements are unavailable, "
                "describe concrete qualitative outcomes instead."
            ],

            "benefit": (
                "Makes the project's practical value and "
                "outcomes clearer without introducing "
                "unsupported numerical claims."
            ),
        },

        "evidence_completeness": {
            "category": ImprovementCategory.EVIDENCE_COMPLETENESS,

            "title": "Improve project evidence completeness",

            "rationale": (
                "Important project details or supporting "
                "evidence are missing from the current description."
            ),

            "actions": [
                "Review the missing evidence identified "
                "by the Project Evidence Analyzer.",
                "Add relevant implementation details "
                "that can be supported.",
                "Document technologies actually used.",
                "Clarify project responsibilities and outcomes."
            ],

            "benefit": (
                "Creates a more complete and understandable "
                "representation of the project."
            ),
        },
    }

    PRIORITY_THRESHOLDS = {
        "CRITICAL": 20,
        "HIGH": 40,
        "MEDIUM": 70,
    }

    def generate_improvement_plan(
        self,
        assessment,
        evidence,
    ) -> ProjectImprovementPlan:
        """
        Generate an improvement plan from an assessment
        and evidence analysis.

        Accepts Pydantic models or dictionaries.
        """

        assessment = self._to_dict(assessment)
        evidence = self._to_dict(evidence)

        self._validate_inputs(
            assessment,
            evidence,
        )

        project_id = assessment["project_id"]

        if evidence["project_id"] != project_id:
            raise ValueError(
                "Assessment and evidence project IDs do not match."
            )

        project_name = assessment["project_name"]

        quality_score = assessment["total_score"]

        recommendations = []

        # --------------------------------------------------
        # 1. Quality dimension recommendations
        # --------------------------------------------------

        for dimension in assessment.get(
            "dimensions",
            [],
        ):

            dimension_name = (
                dimension.get("name", "")
                .strip()
                .lower()
                .replace(" ", "_")
            )

            score = dimension.get("score", 0)

            if dimension_name not in self.DIMENSION_RECOMMENDATIONS:
                continue

            if score >= 70:
                continue

            recommendation_data = (
                self.DIMENSION_RECOMMENDATIONS[
                    dimension_name
                ]
            )

            recommendation = (
                self._create_recommendation(
                    category=recommendation_data["category"],
                    title=recommendation_data["title"],
                    rationale=recommendation_data["rationale"],
                    actions=recommendation_data["actions"],
                    benefit=recommendation_data["benefit"],
                    score=score,
                    evidence_basis=[
                        dimension.get(
                            "explanation",
                            "Quality assessment identified an improvement opportunity.",
                        )
                    ],
                )
            )

            recommendations.append(recommendation)

        # --------------------------------------------------
        # 2. Missing evidence recommendations
        # --------------------------------------------------

        missing_evidence = evidence.get(
            "missing_evidence",
            [],
        )

        if missing_evidence:

            missing_text = "; ".join(
                str(item)
                for item in missing_evidence
            )

            already_present = any(
                item.category
                == ImprovementCategory.EVIDENCE_COMPLETENESS
                for item in recommendations
            )

            if not already_present:

                recommendations.append(
                    self._create_recommendation(
                        category=(
                            ImprovementCategory.EVIDENCE_COMPLETENESS
                        ),
                        title="Address missing project evidence",
                        rationale=(
                            "The evidence analysis identified "
                            "the following documentation gaps: "
                            + missing_text
                        ),
                        actions=[
                            "Review each identified evidence gap.",
                            "Provide accurate project details "
                            "where supporting information exists.",
                            "Leave unavailable information "
                            "unclaimed rather than guessing."
                        ],
                        benefit=(
                            "Improves the completeness and "
                            "reliability of project documentation."
                        ),
                        score=0,
                        evidence_basis=[
                            str(item)
                            for item in missing_evidence
                        ],
                    )
                )

        # --------------------------------------------------
        # 3. Sort recommendations by priority
        # --------------------------------------------------

        priority_order = {
            ImprovementPriority.CRITICAL: 0,
            ImprovementPriority.HIGH: 1,
            ImprovementPriority.MEDIUM: 2,
            ImprovementPriority.LOW: 3,
        }

        recommendations.sort(
            key=lambda item: (
                priority_order[item.priority],
                item.category.value,
            )
        )

        # --------------------------------------------------
        # 4. Build recommendation statistics
        # --------------------------------------------------

        counts = {
            priority: sum(
                1
                for item in recommendations
                if item.priority == priority
            )
            for priority in ImprovementPriority
        }

        summary = self._build_summary(
            project_name,
            quality_score,
            recommendations,
        )

        return ProjectImprovementPlan(
            project_id=project_id,
            project_name=project_name,
            engine_version=self.ENGINE_VERSION,
            overall_quality_score=quality_score,
            recommendations=recommendations,
            total_recommendations=len(recommendations),
            critical_count=counts[
                ImprovementPriority.CRITICAL
            ],
            high_count=counts[
                ImprovementPriority.HIGH
            ],
            medium_count=counts[
                ImprovementPriority.MEDIUM
            ],
            low_count=counts[
                ImprovementPriority.LOW
            ],
            summary=summary,
        )

    # --------------------------------------------------
    # Input validation
    # --------------------------------------------------

    @staticmethod
    def _to_dict(value):

        if hasattr(value, "model_dump"):
            return value.model_dump()

        if isinstance(value, dict):
            return value

        raise ValueError(
            "Inputs must be Pydantic models or dictionaries."
        )

    @staticmethod
    def _validate_inputs(assessment, evidence):

        required_assessment_fields = [
            "project_id",
            "project_name",
            "total_score",
            "dimensions",
        ]

        required_evidence_fields = [
            "project_id",
            "project_name",
            "missing_evidence",
        ]

        for field in required_assessment_fields:

            if field not in assessment:
                raise ValueError(
                    f"Assessment is missing '{field}'."
                )

        for field in required_evidence_fields:

            if field not in evidence:
                raise ValueError(
                    f"Evidence analysis is missing '{field}'."
                )

        score = assessment["total_score"]

        if (
            isinstance(score, bool)
            or not isinstance(score, (int, float))
            or not 0 <= score <= 100
        ):
            raise ValueError(
                "Assessment score must be between 0 and 100."
            )

        if not isinstance(assessment["dimensions"], list):
            raise ValueError(
                "Assessment dimensions must be a list."
            )

        if not isinstance(evidence["missing_evidence"], list):
            raise ValueError(
                "Missing evidence must be a list."
            )

    # --------------------------------------------------
    # Recommendation creation
    # --------------------------------------------------

    def _create_recommendation(
        self,
        category,
        title,
        rationale,
        actions,
        benefit,
        score,
        evidence_basis,
    ):

        priority = self._determine_priority(score)

        return ProjectImprovementRecommendation(
            category=category,
            priority=priority,
            title=title,
            rationale=rationale,
            suggested_actions=actions,
            expected_benefit=benefit,
            evidence_basis=evidence_basis,
        )

    def _determine_priority(self, score):

        if score < self.PRIORITY_THRESHOLDS["CRITICAL"]:
            return ImprovementPriority.CRITICAL

        if score < self.PRIORITY_THRESHOLDS["HIGH"]:
            return ImprovementPriority.HIGH

        if score < self.PRIORITY_THRESHOLDS["MEDIUM"]:
            return ImprovementPriority.MEDIUM

        return ImprovementPriority.LOW

    # --------------------------------------------------
    # Summary generation
    # --------------------------------------------------

    @staticmethod
    def _build_summary(
        project_name,
        quality_score,
        recommendations,
    ):

        if not recommendations:

            return (
                f"{project_name} currently has a quality "
                f"documentation score of {quality_score}/100. "
                "No additional improvement recommendations "
                "were generated from the available assessment "
                "and evidence."
            )

        critical = sum(
            1
            for item in recommendations
            if item.priority == ImprovementPriority.CRITICAL
        )

        high = sum(
            1
            for item in recommendations
            if item.priority == ImprovementPriority.HIGH
        )

        return (
            f"{project_name} has a project documentation "
            f"quality score of {quality_score}/100. "
            f"The analysis generated {len(recommendations)} "
            f"improvement recommendations, including "
            f"{critical} critical and {high} high-priority "
            "areas. Recommendations are based on available "
            "project evidence and require candidate review."
        )