# CareerIQ – AI Career Intelligence Platform

CareerIQ is an AI-powered career intelligence platform designed to help candidates understand their skills, evaluate their career readiness, identify skill gaps, improve their achievements and projects, and make more informed career development decisions.

Unlike traditional resume analyzers that primarily focus on extracting information and calculating ATS scores, CareerIQ aims to develop a deeper understanding of a candidate's professional capabilities through evidence-based intelligence.

## Overview

CareerIQ transforms resume information into structured career insights by combining multiple specialized intelligence systems.

The platform focuses on understanding not just what candidates mention in their resumes, but also what their experience, projects and achievements demonstrate.

## Core Features

### 1. Resume Analysis
- PDF resume text extraction.
- Resume section identification.
- Structured information extraction.
- ATS compatibility assessment.
- Resume improvement suggestions.

### 2. Skill Intelligence
- Technical skill extraction.
- Skill categorization.
- Supporting evidence identification.
- Evidence classification.
- Identification of weak, unclear and conflicting evidence.

### 3. Candidate Profile Intelligence
- Structured candidate profile generation.
- Skill and evidence association.
- Candidate capability assessment.
- Evidence-based candidate insights.
- Identification of missing supporting evidence.

### 4. Career Readiness Intelligence
- Role-specific career readiness assessment.
- Required skill identification.
- Skill gap analysis.
- Career development recommendations.
- Learning roadmap generation.

### 5. Achievement Intelligence
- Achievement quality assessment.
- Individual achievement scoring.
- Impact and specificity analysis.
- Achievement completeness assessment.
- Evidence-aware improvement recommendations.
- Achievement analytics and progress tracking.

### 6. Project Intelligence
- Project understanding and classification.
- Project evidence analysis.
- Project quality assessment.
- Project skill intelligence.
- Project improvement recommendations.
- Project presentation intelligence.
- Evidence-aware project evaluation.
- Structured project-level intelligence reports.

### 7. Career Recommendations
- Career path recommendations.
- Target-role alignment.
- Skill development priorities.
- Learning recommendations.
- Explainable recommendation prioritization.

### 8. Unified Career Intelligence

CareerIQ combines multiple intelligence systems into a unified career assessment.

The unified engine integrates:
- Candidate Profile Intelligence.
- Candidate Evidence Intelligence.
- Project Intelligence.
- Career Readiness Assessment.
- Skill Gap Analysis.
- Learning Roadmap Generation.
- Achievement Intelligence.

Its objective is to provide a connected understanding of a candidate rather than isolated resume-analysis results.

## Technology Stack

**AI Service**
- Python
- FastAPI
- Pydantic
- Scikit-learn

**Database**
- PostgreSQL
- SQLAlchemy
- Psycopg

**Document Processing**
- PyMuPDF
- PDF text extraction

**Testing**
- Pytest
- Automated unit and API tests

## Architecture

CareerIQ follows a modular architecture in which specialized intelligence engines handle different career-analysis responsibilities.

```text
CareerIQ
│
├── Resume Processing
│   ├── PDF Parser
│   ├── Resume Section Parser
│   ├── Skill Extractor
│   └── Evidence Extractor
│
├── Candidate Intelligence
│   ├── Candidate Profile
│   ├── Candidate Evidence
│   └── Candidate Intelligence Engine
│
├── Achievement Intelligence
│   ├── Achievement Scoring
│   ├── Achievement Analysis
│   ├── Achievement Improvement
│   └── Achievement Progress Tracking
│
├── Career Intelligence
│   ├── Career Readiness
│   ├── Skill Gap Analysis
│   ├── Career Recommendations
│   └── Learning Roadmaps
│
├── Project Intelligence
│   ├── Project Understanding
│   ├── Project Evidence Analysis
│   ├── Project Quality Assessment
│   ├── Project Skill Intelligence
│   ├── Project Improvement
│   └── Project Presentation
│
└── Unified Career Intelligence
    └── Unified Career Intelligence Engine
```

## API Capabilities

The AI service exposes endpoints for:

| Endpoint | Purpose |
|---|---|
| `/upload-resume` | Resume upload |
| `/analyze` | Resume analysis |
| `/extract-skills` | Skill extraction |
| `/extract-evidence` | Skill evidence extraction |
| `/check-ats` | ATS compatibility |
| `/candidate-profile` | Candidate profile generation |
| `/candidate-intelligence` | Candidate intelligence |
| `/career-readiness` | Career readiness assessment |
| `/career-skill-gaps` | Career skill gap analysis |
| `/achievement-intelligence` | Achievement intelligence |
| `/learning-roadmap` | Learning roadmap generation |
| `/unified-career-intelligence` | Unified career assessment |
| `/health` | Service health check |

Interactive API documentation is available through FastAPI Swagger UI.

## Project Intelligence

CareerIQ includes a modular Project Intelligence system designed to understand what candidate projects demonstrate beyond their names and technology lists.

Its capabilities include:

- Project Understanding Engine.
- Project Evidence Analyzer.
- Project Quality Assessment.
- Project Skill Intelligence.
- Project Improvement Recommendations.
- Project Presentation Intelligence.

Project Intelligence evaluates project information through multiple specialized components and produces structured project-level insights.

It is integrated into Unified Career Intelligence, providing project-level analysis alongside candidate profiling, career readiness, skill gap analysis and achievement intelligence.

Project information is candidate-provided and is not independently verified.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/adi-wdev/ai-resume-analyzer.git
cd ai-resume-analyzer
```

### 2. Navigate to the AI service

```bash
cd ai-service
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the database

Configure the PostgreSQL connection using the required environment variables.

The database password must be supplied through the `DB_PASSWORD` environment variable.

Do not commit database credentials or `.env` files.

### 7. Start the AI service

```bash
python -m uvicorn main:app --reload --port 8001
```

### 8. Access API documentation

```text
http://127.0.0.1:8001/docs
```

## Running Tests

Run the complete test suite:

```bash
python -m pytest -q
```

Run a specific test module:

```bash
python -m pytest test_project_intelligence_engine.py -v
```

## Development Philosophy

CareerIQ follows several important principles:

- Evidence-based assessments rather than unsupported assumptions.
- Explainable intelligence and recommendations.
- Separation of detected skills from demonstrated capabilities.
- No fabricated candidate achievements or project contributions.
- Modular and reusable intelligence engines.
- Automated testing and backward compatibility.
- Clear distinction between candidate-provided information and independently verified evidence.

CareerIQ does not independently verify resume or project claims. Its assessments are based on supplied information and should be reviewed in context.

## Project Status

CareerIQ is actively under development.

Implemented capabilities include:

- Resume Analysis.
- Skill Intelligence.
- Candidate Profile Intelligence.
- Candidate Evidence Intelligence.
- Achievement Intelligence.
- Career Readiness Intelligence.
- Skill Gap Analysis.
- Career Recommendations.
- Learning Roadmaps.
- Project Intelligence.
- Unified Career Intelligence integration.

The platform is built around modular intelligence engines, with automated tests supporting reliability, maintainability and backward compatibility.

---

**CareerIQ – Beyond Resume Analysis. Towards Career Intelligence.**