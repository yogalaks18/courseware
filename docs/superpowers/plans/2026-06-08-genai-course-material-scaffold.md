# GenAI Course Material Scaffold Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create a complete one-month, two-track Python-to-GenAI notebook scaffold with clear markdown teaching structure.

**Architecture:** Generate a deterministic folder layout with reusable notebook template sections, then instantiate 20 notebooks per track with week/day metadata and level-specific prompts. Add shared resources, setup files, and assessment markdown documents.

**Tech Stack:** Jupyter notebooks (`.ipynb`), Python 3, OpenAI Python SDK, markdown resources.

---

### Task 1: Create base course directories and shared resources

**Files:**
- Create: `genai-course/README.md`
- Create: `genai-course/requirements.txt`
- Create: `genai-course/shared-resources/prompts/prompt_templates.md`
- Create: `genai-course/shared-resources/datasets/sample_students.csv`
- Create: `genai-course/shared-resources/datasets/sample_products.csv`
- Create: `genai-course/shared-resources/utils/openai_helper.py`

- [ ] **Step 1: Create resource files with baseline content**
- [ ] **Step 2: Add setup and API usage instructions in README**
- [ ] **Step 3: Add dependencies to requirements**
- [ ] **Step 4: Verify files exist and are readable**

### Task 2: Create assessments package

**Files:**
- Create: `genai-course/assessments/week1_quiz.md`
- Create: `genai-course/assessments/week2_quiz.md`
- Create: `genai-course/assessments/week3_quiz.md`
- Create: `genai-course/assessments/week4_capstone_rubric.md`

- [ ] **Step 1: Add week-specific quiz prompts**
- [ ] **Step 2: Add capstone rubric with weighted categories**
- [ ] **Step 3: Verify assessment files are present**

### Task 3: Generate +2 track notebooks (20 files)

**Files:**
- Create: `genai-course/track-school-plus2/W1/*.ipynb`
- Create: `genai-course/track-school-plus2/W2/*.ipynb`
- Create: `genai-course/track-school-plus2/W3/*.ipynb`
- Create: `genai-course/track-school-plus2/W4/*.ipynb`

- [ ] **Step 1: Apply standard markdown section template**
- [ ] **Step 2: Add topic-specific objectives and examples**
- [ ] **Step 3: Add school-level practice and challenge prompts**
- [ ] **Step 4: Verify all 20 files created**

### Task 4: Generate engineering track notebooks (20 files)

**Files:**
- Create: `genai-course/track-engineering/W1/*.ipynb`
- Create: `genai-course/track-engineering/W2/*.ipynb`
- Create: `genai-course/track-engineering/W3/*.ipynb`
- Create: `genai-course/track-engineering/W4/*.ipynb`

- [ ] **Step 1: Apply standard markdown section template**
- [ ] **Step 2: Add deeper engineering notes and tasks**
- [ ] **Step 3: Add evaluation/refactor-oriented challenges**
- [ ] **Step 4: Verify all 20 files created**

### Task 5: Validate structure and perform spot checks

**Files:**
- Modify: `genai-course/README.md` (if needed after validation)

- [ ] **Step 1: Validate notebook counts per track and week**
- [ ] **Step 2: Spot-check at least one notebook per week per track**
- [ ] **Step 3: Ensure markdown titles and section order consistency**
- [ ] **Step 4: Ensure logical progression from basics to advanced**
