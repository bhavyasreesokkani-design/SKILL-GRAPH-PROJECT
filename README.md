# SkillGraph — AI-Powered Career Recommendation Engine Using Knowledge Graphs

SkillGraph is an explainable AI-powered career recommendation platform that analyzes user resumes, dynamically extracts technical and soft skills using NLP, connects with a Neo4j Knowledge Graph, identifies career skill gaps, generates step-by-step learning roadmaps, tracks progress, and generates single-page professional PDF resumes.

---

## 1. Problem Statement & Objectives

Traditional career portals rely on rigid keyword matching that fails to recognize skill synonyms, abbreviations, or missing prerequisite gaps. SkillGraph solves this by:
1. **Dynamic Resume Parsing**: Extracting skills dynamically using contextual NLP without depending solely on fixed word dictionaries.
2. **Knowledge Graph Modeling**: Mapping skills, careers, learning topics, and domain relationships in Neo4j.
3. **Explainable Recommendations**: Computing transparent, weighted match scores with explicit matching vs missing skill gap breakdowns.
4. **Customized Roadmaps**: Generating step-by-step learning roadmaps that automatically mark topics as completed if the candidate already possesses those skills.
5. **Single-Page Resume Builder**: Providing a live preview and strict 1-page ATS-optimized PDF generator.

---

## 2. High-Level Architecture

```text
SkillGraph/
│
├── backend/
│   ├── app/
│   │   ├── main.py                    # FastAPI app entrypoint & lifespan hooks
│   │   ├── core/                      # Configuration, settings & JWT security
│   │   ├── database/                  # MongoDB & Neo4j database client handlers
│   │   ├── models/                    # MongoDB document schemas
│   │   ├── schemas/                   # Pydantic request/response validation
│   │   ├── routes/                    # API endpoints (Auth, Resume, Skills, Careers, Recommendations, Roadmap, Profile, Admin, Builder)
│   │   ├── services/                  # Business logic & graph processing services
│   │   └── utils/                     # PyMuPDF, docx & Tesseract OCR utilities
│   ├── data/                          # Seed data for skills and careers
│   ├── uploads/                       # Secure resume file storage
│   ├── requirements.txt               # Python dependencies
│   └── .env.example                   # Backend environment template
│
├── frontend/
│   ├── src/
│   │   ├── components/                # Reusable UI components & ProtectedRoute
│   │   ├── pages/
│   │   │   ├── auth/                  # Login (User & Admin tabs), Register
│   │   │   ├── user/                  # Dashboard, Resume Upload, Skills, Recommendations, Roadmap, Resume Builder
│   │   │   └── admin/                 # Admin Dashboard, User Directory, Career Management
│   │   ├── services/                  # Axios API client with Bearer interceptors
│   │   ├── context/                   # AuthContext provider
│   │   └── App.jsx                    # React Router configuration
│   ├── package.json                   # Node dependencies
│   └── .env.example                   # Frontend environment template
│
├── README.md                          # Project documentation
└── .gitignore                         # Repository ignore rules
```

---

## 3. Technology Stack

- **Frontend**: React (v19), Vite, JavaScript (JSX), React Router (v7), Axios, Lucide Icons, Vanilla CSS Design System.
- **Backend**: Python 3.13, FastAPI, Uvicorn, Pydantic (v2), PyJWT, Bcrypt.
- **Database**:
  - **MongoDB**: Application state (Users, Profiles, Resumes, Extracted Skills, Recommendations, Progress, Resume Builder Data, Activity Logs).
  - **Neo4j**: Knowledge Graph (`:User`, `:Skill`, `:Career`, `:LearningTopic` nodes and suitability/prerequisite edges).
- **Document Processing & OCR**: PyMuPDF, python-docx, pdf2image, pytesseract (Tesseract OCR).
- **PDF Generation**: ReportLab Platypus single-page document layout engine.

---

## 4. Setup & Installation Instructions

### Prerequisites
- Python 3.10+
- Node.js v18+ & npm
- MongoDB Server running on `mongodb://localhost:27017`
- Tesseract OCR installed (Default path: `C:\Program Files\Tesseract-OCR\tesseract.exe`)
- (Optional) Neo4j Desktop or Server running on `bolt://localhost:7687` (automatic fallback active if offline)

### Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate      # On Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Backend API Documentation will be live at: `http://localhost:8000/docs`

### Frontend Setup

```bash
cd frontend
npm install --legacy-peer-deps
npm run dev
```

Frontend Application will be live at: `http://localhost:5173`

---

## 5. Default Credentials

### Default Admin Account
- **Email**: `admin@skillgraph.com`
- **Password**: `AdminPass123!`

---

## 6. Key Features & Modules

1. **Authentication & RBAC**: User registration, login, role separation (`user` vs `admin`), JWT authentication, Bcrypt password hashing, and admin endpoint protection.
2. **Unified Document Pipeline**: Processes standard text PDFs (PyMuPDF), scanned image PDFs (pdf2image + pytesseract OCR), and Word documents (python-docx).
3. **Dynamic Skill Extraction**: Hybrid NLP candidate phrase detection, alias normalization (`JS` -> `JavaScript`, `ML` -> `Machine Learning`), confidence scoring, and false positive stop-word filtering.
4. **Neo4j Knowledge Graph**: Connects user skills with career requirements and learning topics.
5. **Explainable Recommendations**: Deterministic weighted matching algorithm (85% required skills + 15% optional skills) with clear textual breakdown explaining why a career was recommended.
6. **Customized Career Roadmap**: Multi-level learning path (Level 1 to 5) that automatically marks topics as completed if the user already possesses those skills.
7. **One-Page Resume Builder**: Real-time live preview container and ReportLab PDF generator optimized strictly for single-page output.
8. **Admin Portal**: System statistics, user directory with deletion controls, career catalog manager, and audit activity event logs.

---

## 7. Viva Explanation Guide

- **Document Processing**: "We extract text using PyMuPDF. If extracted text is empty or under 50 characters (scanned PDF), pdf2image converts pages to images and Tesseract OCR extracts text."
- **Skill Extraction**: "We use a hybrid NLP pipeline that combines contextual section header detection, phrase tokenization, alias normalization, confidence scoring, and false-positive stop-word filtering."
- **Knowledge Graph**: "We model domain concepts as nodes (`:User`, `:Skill`, `:Career`, `:LearningTopic`) and relationships (`:Skill-[:SUITABLE_FOR]->:Career`) in Neo4j."
- **Recommendation Engine**: "User skills are evaluated against career required and optional skills to calculate a deterministic 0-100% match score with explicit skill gap identification."
- **Single-Page PDF**: "ReportLab Platypus constructs the PDF using a strict page budget with custom tight margins and leading styles to ensure the document fits on one page."
