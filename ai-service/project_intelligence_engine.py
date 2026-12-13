from project_intelligence_model import (
    ProjectRecord,
    ProjectIntelligenceProfile,
)

from project_understanding_engine import (
    ProjectUnderstandingEngine,
)

from project_evidence_analyzer import (
    ProjectEvidenceAnalyzer,
)

from project_quality_assessor import (
    ProjectQualityAssessor,
)

from project_improvement_engine import (
    ProjectImprovementEngine,
)

from project_presentation_engine import (
    ProjectPresentationEngine,
)

from project_skill_intelligence_engine import (
    ProjectSkillIntelligenceEngine,
)

from project_intelligence_result_model import (
    ProjectIntelligenceResult,
)


class ProjectIntelligenceEngine:
    """
    Coordinates all Project Intelligence components.

    The engine transforms an extracted ProjectRecord into
    a complete project intelligence result.

    It combines:
    - Project understanding
    - Evidence analysis
    - Quality assessment
    - Improvement recommendations
    - Resume presentation
    - Technical skill intelligence

    All assessments remain based on candidate-provided
    information and are not independently verified.
    """

    ENGINE_VERSION = "1.0"

    def __init__(self):

        self.understanding_engine = (
            ProjectUnderstandingEngine()
        )

        self.evidence_analyzer = (
            ProjectEvidenceAnalyzer()
        )

        self.quality_assessor = (
            ProjectQualityAssessor()
        )

        self.improvement_engine = (
            ProjectImprovementEngine()
        )

        self.presentation_engine = (
            ProjectPresentationEngine()
        )

        self.skill_engine = (
            ProjectSkillIntelligenceEngine()
        )

    @staticmethod
    def _validate_project(project):

        if isinstance(project, ProjectRecord):
            return project

        try:
            return ProjectRecord.model_validate(project)

        except Exception as exc:
            raise ValueError(
                f"Invalid project record: {exc}"
            ) from exc

    def analyze_project(
        self,
        project,
    ) -> ProjectIntelligenceResult:

        project = self._validate_project(project)

        # -------------------------------------------------
        # 1. Understand the project
        # -------------------------------------------------

        understanding = (
            self.understanding_engine.understand_project(
                project
            )
        )

        # -------------------------------------------------
        # 2. Analyze supporting evidence
        # -------------------------------------------------

        evidence_analysis = (
            self.evidence_analyzer.analyze_project(
                project
            )
        )

        # -------------------------------------------------
        # 3. Assess project documentation quality
        # -------------------------------------------------

        quality_assessment = (
            self.quality_assessor.assess_project(
                project,
                evidence_analysis=evidence_analysis,
            )
        )

        # -------------------------------------------------
        # 4. Generate improvement recommendations
        # -------------------------------------------------

        improvement_plan = (
            self.improvement_engine.generate_improvement_plan(
                quality_assessment,
                evidence_analysis,
            )
        )

        # -------------------------------------------------
        # 5. Generate professional project presentation
        # -------------------------------------------------

        presentation = (
            self.presentation_engine.generate_presentation(
                project,
                understanding=understanding,
                evidence=evidence_analysis,
                assessment=quality_assessment,
            )
        )

        # -------------------------------------------------
        # 6. Identify project-supported technical skills
        # -------------------------------------------------

        skill_analysis = (
            self.skill_engine.analyze_project(
                project,
                understanding=understanding,
            )
        )

        # -------------------------------------------------
        # 7. Build component version information
        # -------------------------------------------------

        component_versions = {
            "understanding": (
                self.understanding_engine.ENGINE_VERSION
            ),
            "evidence": (
                self.evidence_analyzer.ENGINE_VERSION
            ),
            "quality": (
                self.quality_assessor.ENGINE_VERSION
            ),
            "improvement": (
                self.improvement_engine.ENGINE_VERSION
            ),
            "presentation": (
                self.presentation_engine.ENGINE_VERSION
            ),
            "skill_intelligence": (
                self.skill_engine.ENGINE_VERSION
            ),
        }

        # -------------------------------------------------
        # 8. Generate overall summary
        # -------------------------------------------------

        summary = (
            f"Project '{project.project_name}' was analyzed "
            f"successfully. "
            f"Documentation quality score: "
            f"{quality_assessment.total_score}/100. "
            f"Identified technical skills: "
            f"{skill_analysis.total_skills}. "
            f"Improvement recommendations: "
            f"{len(improvement_plan.recommendations)}."
        )

        # -------------------------------------------------
        # 9. Return unified project intelligence result
        # -------------------------------------------------

        return ProjectIntelligenceResult(
            project_id=str(project.project_id),
            project_name=project.project_name,
            engine_version=self.ENGINE_VERSION,
            understanding=understanding,
            evidence_analysis=evidence_analysis,
            quality_assessment=quality_assessment,
            improvement_plan=improvement_plan,
            presentation=presentation,
            skill_analysis=skill_analysis,
            component_versions=component_versions,
            summary=summary,
            independently_verified=False,
            human_review_required=True,
        )

    def analyze_profile(
        self,
        profile,
    ) -> list[ProjectIntelligenceResult]:

        if not isinstance(profile, ProjectIntelligenceProfile):

            try:
                profile = (
                    ProjectIntelligenceProfile.model_validate(
                        profile
                    )
                )

            except Exception as exc:
                raise ValueError(
                    f"Invalid project intelligence profile: {exc}"
                ) from exc

        return [
            self.analyze_project(project)
            for project in profile.projects
        ]