import re

from project_skill_model import (
    ProjectSkill,
    ProjectSkillAnalysis,
    ProjectSkillCategory,
    ProjectSkillEvidence,
    ProjectSkillEvidenceType,
    ProjectSkillEvidenceStrength,
)


class ProjectSkillIntelligenceEngine:

    ENGINE_VERSION = "1.0"

    SKILL_TAXONOMY = {

        "Python": {
            "category": ProjectSkillCategory.PROGRAMMING_LANGUAGE,
            "aliases": ["python"],
        },

        "Java": {
            "category": ProjectSkillCategory.PROGRAMMING_LANGUAGE,
            "aliases": ["java"],
        },

        "JavaScript": {
            "category": ProjectSkillCategory.PROGRAMMING_LANGUAGE,
            "aliases": ["javascript", "js"],
        },

        "TypeScript": {
            "category": ProjectSkillCategory.PROGRAMMING_LANGUAGE,
            "aliases": ["typescript"],
        },

        "C++": {
            "category": ProjectSkillCategory.PROGRAMMING_LANGUAGE,
            "aliases": ["c++"],
        },

        "C": {
            "category": ProjectSkillCategory.PROGRAMMING_LANGUAGE,
            "aliases": ["c programming", " c "],
        },

        "SQL": {
            "category": ProjectSkillCategory.DATABASE,
            "aliases": ["sql"],
        },

        "HTML": {
            "category": ProjectSkillCategory.FRONTEND,
            "aliases": ["html", "html5"],
        },

        "CSS": {
            "category": ProjectSkillCategory.FRONTEND,
            "aliases": ["css", "css3"],
        },

        "React": {
            "category": ProjectSkillCategory.FRONTEND,
            "aliases": ["react", "react.js", "reactjs"],
        },

        "Angular": {
            "category": ProjectSkillCategory.FRONTEND,
            "aliases": ["angular"],
        },

        "Vue.js": {
            "category": ProjectSkillCategory.FRONTEND,
            "aliases": ["vue.js", "vuejs"],
        },

        "Node.js": {
            "category": ProjectSkillCategory.BACKEND,
            "aliases": ["node.js", "nodejs"],
        },

        "Express.js": {
            "category": ProjectSkillCategory.BACKEND,
            "aliases": ["express.js", "expressjs"],
        },

        "Spring Boot": {
            "category": ProjectSkillCategory.BACKEND,
            "aliases": ["spring boot"],
        },

        "FastAPI": {
            "category": ProjectSkillCategory.BACKEND,
            "aliases": ["fastapi"],
        },

        "Django": {
            "category": ProjectSkillCategory.BACKEND,
            "aliases": ["django"],
        },

        "Flask": {
            "category": ProjectSkillCategory.BACKEND,
            "aliases": ["flask"],
        },

        "PostgreSQL": {
            "category": ProjectSkillCategory.DATABASE,
            "aliases": ["postgresql", "postgres"],
        },

        "MySQL": {
            "category": ProjectSkillCategory.DATABASE,
            "aliases": ["mysql"],
        },

        "SQLite": {
            "category": ProjectSkillCategory.DATABASE,
            "aliases": ["sqlite"],
        },

        "MongoDB": {
            "category": ProjectSkillCategory.DATABASE,
            "aliases": ["mongodb", "mongo db"],
        },

        "Redis": {
            "category": ProjectSkillCategory.DATABASE,
            "aliases": ["redis"],
        },

        "Machine Learning": {
            "category": ProjectSkillCategory.AI_ML,
            "aliases": ["machine learning", "ml models"],
        },

        "Deep Learning": {
            "category": ProjectSkillCategory.AI_ML,
            "aliases": ["deep learning"],
        },

        "Natural Language Processing": {
            "category": ProjectSkillCategory.AI_ML,
            "aliases": ["natural language processing", "nlp"],
        },

        "Generative AI": {
            "category": ProjectSkillCategory.AI_ML,
            "aliases": ["generative ai", "genai"],
        },

        "OpenAI API": {
            "category": ProjectSkillCategory.AI_ML,
            "aliases": ["openai api"],
        },

        "Gemini API": {
            "category": ProjectSkillCategory.AI_ML,
            "aliases": ["gemini api"],
        },

        "Docker": {
            "category": ProjectSkillCategory.DEVOPS_CLOUD,
            "aliases": ["docker"],
        },

        "Kubernetes": {
            "category": ProjectSkillCategory.DEVOPS_CLOUD,
            "aliases": ["kubernetes", "k8s"],
        },

        "AWS": {
            "category": ProjectSkillCategory.DEVOPS_CLOUD,
            "aliases": ["aws", "amazon web services"],
        },

        "Git": {
            "category": ProjectSkillCategory.TOOLS,
            "aliases": ["git"],
        },

        "GitHub": {
            "category": ProjectSkillCategory.TOOLS,
            "aliases": ["github"],
        },

        "Pytest": {
            "category": ProjectSkillCategory.TESTING,
            "aliases": ["pytest"],
        },

        "JUnit": {
            "category": ProjectSkillCategory.TESTING,
            "aliases": ["junit"],
        },

        "Pandas": {
            "category": ProjectSkillCategory.DATA_ANALYSIS,
            "aliases": ["pandas"],
        },

        "NumPy": {
            "category": ProjectSkillCategory.DATA_ANALYSIS,
            "aliases": ["numpy"],
        },
    }

    LIMITATIONS = [
        "Skill identification is based on documented project information.",
        "Listed technologies do not independently prove practical proficiency.",
        "Description-based evidence represents self-reported project activity.",
        "Skill proficiency has not been assessed.",
        "Project information has not been independently verified.",
    ]

    @staticmethod
    def _to_dict(value):

        if hasattr(value, "model_dump"):
            return value.model_dump()

        if isinstance(value, dict):
            return value

        raise ValueError(
            "Input must be a dictionary or Pydantic model."
        )

    @staticmethod
    def _clean_text_list(values):

        if isinstance(values, dict):
            flattened = []

            for value in values.values():
                if isinstance(value, list):
                    flattened.extend(value)
                else:
                    flattened.append(value)

            values = flattened

        if not isinstance(values, list):
            return []

        cleaned = []
        seen = set()

        for value in values:

            if not isinstance(value, str):
                continue

            value = value.strip()

            if not value:
                continue

            normalized = value.casefold()

            if normalized not in seen:
                seen.add(normalized)
                cleaned.append(value)

        return cleaned

    @staticmethod
    def _contains_alias(text, alias):

        pattern = (
            r"(?<![a-zA-Z0-9_])"
            + re.escape(alias)
            + r"(?![a-zA-Z0-9_])"
        )

        return re.search(
            pattern,
            text,
            flags=re.IGNORECASE,
        ) is not None

    def _find_skills(self, text):

        if not text:
            return []

        matched = []

        for skill_name, definition in self.SKILL_TAXONOMY.items():

            aliases = definition["aliases"]

            if any(
                self._contains_alias(text, alias)
                for alias in aliases
            ):
                matched.append(skill_name)

        return matched

    def analyze_project(
        self,
        project,
        understanding=None,
    ):

        project = self._to_dict(project)

        if understanding is not None:
            understanding = self._to_dict(understanding)

        project_id = project.get("project_id")
        project_name = project.get("project_name")

        if not project_id or not project_name:
            raise ValueError(
                "Project ID and project name are required."
            )

        if understanding is not None:

            understanding_id = understanding.get("project_id")

            if (
                understanding_id
                and str(understanding_id) != str(project_id)
            ):
                raise ValueError(
                    "Project and understanding IDs do not match."
                )

        technologies = self._clean_text_list(
            project.get("technologies", [])
        )

        descriptions = self._clean_text_list(
            project.get("description", [])
        )

        # Collect technical components from project understanding.
        technical_components = []

        if understanding:

            technical_components = self._clean_text_list(
                understanding.get("technical_components", [])
            )

        skills_data = {}

        def add_evidence(
            skill_name,
            evidence_type,
            source_text,
        ):

            if skill_name not in skills_data:

                skills_data[skill_name] = {
                    "evidence": [],
                    "listed": False,
                    "demonstrated": False,
                }

            entry = skills_data[skill_name]

            evidence_key = (
                evidence_type,
                source_text.casefold(),
            )

            existing_keys = {
                (
                    item["evidence_type"],
                    item["source_text"].casefold(),
                )
                for item in entry["evidence"]
            }

            if evidence_key not in existing_keys:

                entry["evidence"].append({
                    "evidence_type": evidence_type,
                    "source_text": source_text,
                })

            if (
                evidence_type
                == ProjectSkillEvidenceType.TECHNOLOGY_LIST
            ):
                entry["listed"] = True

            if (
                evidence_type
                == ProjectSkillEvidenceType.PROJECT_DESCRIPTION
            ):
                entry["demonstrated"] = True

        # 1. Skills explicitly listed as technologies.
        for technology in technologies:

            for skill_name in self._find_skills(technology):

                add_evidence(
                    skill_name,
                    ProjectSkillEvidenceType.TECHNOLOGY_LIST,
                    technology,
                )

        # 2. Skills mentioned in project descriptions.
        for description in descriptions:

            for skill_name in self._find_skills(description):

                add_evidence(
                    skill_name,
                    ProjectSkillEvidenceType.PROJECT_DESCRIPTION,
                    description,
                )

        # 3. Skills identified in technical components.
        for component in technical_components:

            for skill_name in self._find_skills(component):

                add_evidence(
                    skill_name,
                    ProjectSkillEvidenceType.TECHNICAL_COMPONENT,
                    component,
                )

        skill_records = []

        for skill_name, data in skills_data.items():

            listed = data["listed"]
            demonstrated = data["demonstrated"]

            if listed and demonstrated:
                strength = (
                    ProjectSkillEvidenceStrength.MULTIPLE_SOURCES
                )

            elif demonstrated:
                strength = (
                    ProjectSkillEvidenceStrength.DESCRIPTION_SUPPORTED
                )

            else:
                strength = (
                    ProjectSkillEvidenceStrength.LISTED_ONLY
                )

            evidence_records = []

            for item in data["evidence"]:

                evidence_records.append(
                    ProjectSkillEvidence(
                        evidence_type=item["evidence_type"],
                        source_text=item["source_text"],
                        evidence_strength=strength,
                        independently_verified=False,
                    )
                )

            definition = self.SKILL_TAXONOMY[skill_name]

            skill_records.append(
                ProjectSkill(
                    skill_name=skill_name,
                    category=definition["category"],
                    evidence=evidence_records,
                    evidence_strength=strength,
                    listed_as_technology=listed,
                    demonstrated_in_description=demonstrated,
                    proficiency_assessed=False,
                    independently_verified=False,
                )
            )

        # Keep results deterministic.
        skill_records.sort(
            key=lambda item: (
                item.category.value,
                item.skill_name.casefold(),
            )
        )

        categories = sorted(
            {
                skill.category
                for skill in skill_records
            },
            key=lambda category: category.value,
        )

        total_skills = len(skill_records)

        listed_count = sum(
            skill.listed_as_technology
            for skill in skill_records
        )

        demonstrated_count = sum(
            skill.demonstrated_in_description
            for skill in skill_records
        )

        listed_only_count = sum(
            skill.evidence_strength
            == ProjectSkillEvidenceStrength.LISTED_ONLY
            for skill in skill_records
        )

        if total_skills == 0:

            summary = (
                "No recognized technical skills were identified "
                "from the available project information."
            )

        else:

            summary = (
                f"Identified {total_skills} technical skills across "
                f"{len(categories)} skill categories. "
                f"{listed_count} skills are listed as technologies, "
                f"while {demonstrated_count} have description-based "
                f"evidence. {listed_only_count} skills are listed "
                f"without description-based demonstration."
            )

        return ProjectSkillAnalysis(
            project_id=str(project_id),
            project_name=project_name,
            engine_version=self.ENGINE_VERSION,
            skills=skill_records,
            total_skills=total_skills,
            listed_skills=listed_count,
            demonstrated_skills=demonstrated_count,
            listed_only_skills=listed_only_count,
            categories_identified=categories,
            summary=summary,
            limitations=self.LIMITATIONS.copy(),
            independently_verified=False,
            proficiency_assessed=False,
            human_review_required=True,
        )