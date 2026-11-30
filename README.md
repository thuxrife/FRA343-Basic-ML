# FRA343 Basic Machine Learning

Course materials, automated slide/lecture extraction scripts, and exam study references for **FRA343 Basic Machine Learning** (Institute of Field Robotics, KMUTT).

## Scope
- **Slides:** `class-slide/FRA343_BasicML -Student.pdf` (Pages 1–113: Basic Probabilities, Data Representation and Preparation, Descriptive Analysis, Statistical Tests, Data Visualization, and Deceptive Statistics).
- **Lectures:** Lecture 1 (`02:03:17`) and Lecture 2 (`02:12:41`) recordings (excluded from Git via `.gitignore`).

## Repository Structure
- `class-slide/` — Raw lecture slide deck (PDF).
- `class-video/` — Local lecture recordings (ignored by Git).
- `scripts/` — Reproducible extraction utilities (`extract_pdf.py`, `transcribe_videos.py`).
- `extracted/` — Generated slide dumps (`slides_p001_p113.{md,json}`) and timestamped lecture transcripts (`transcript_01.{txt,json}`, `transcript_02.{txt,json}`).
- `study/` — Synthesized study references (`FRA343_Exam_Pipe.md`, `FRA343_Mindmap.html`).

## Study References
- **Interactive Concept Map:** Open `study/FRA343_Mindmap.html` directly in any web browser. Includes the 20-node prerequisite graph, filter controls, univariate/bivariate decision tables, and collapsible calculation drills.
- **Markdown Study Sheet:** Read `study/FRA343_Exam_Pipe.md` for the Mermaid dependency flowchart, decision router, and node-by-node synthesis of slide definitions and lecture insights.

## Extraction Pipeline Usage

### 1. Environment Setup
```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 2. Extract PDF Slides
```powershell
.venv\Scripts\python.exe scripts\extract_pdf.py --start 1 --end 113
```
Outputs `extracted/slides_p001_p113.json` and `extracted/slides_p001_p113.md`.

### 3. Transcribe Lecture Videos
```powershell
.venv\Scripts\python.exe scripts\transcribe_videos.py --model large-v3-turbo --device cuda --compute-type float16 --language th --skip-existing
```
Outputs `extracted/transcript_01.{txt,json}` and `extracted/transcript_02.{txt,json}` using local GPU acceleration (with automatic CPU `int8` fallback).
