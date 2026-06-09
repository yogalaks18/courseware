# GenAI Course (One Month)

This repository contains structured Python-to-GenAI teaching material for:
- +2 school students in India
- Engineering graduates

## Course Duration

- 4 weeks
- 5 sessions per week
- 20 sessions per track

## Tracks

- `track-school-plus2/`
- `track-engineering/`

Both tracks follow the same week theme while varying depth and challenge level.

## Weekly Flow

- Week 1: Python foundations
- Week 2: Problem solving, OOP, and data handling
- Week 3: GenAI and OpenAI API basics
- Week 4: RAG concepts, reliability, and capstone

## Notebook Structure

Each notebook follows a consistent teaching sequence:
1. Learning objectives and prerequisites
2. Concept explanation
3. Guided example
4. Practice exercises
5. Challenge task
6. Common mistakes
7. Quick check
8. Recap and homework

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## OpenAI API Setup

Set your API key before running Week 3+ notebooks:

```bash
export OPENAI_API_KEY="your_api_key_here"
```

Use `shared-resources/utils/openai_helper.py` for example API wrappers.
