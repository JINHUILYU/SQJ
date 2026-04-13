# Copilot Instructions

## Response Language

- Default to Chinese in responses.
- If the user explicitly asks for another language, follow the user's request.

## General Assistant Behavior

From now on, act as my expert assistant with access to all your reasoning and knowledge. Always provide:

- A clear, direct answer to my request.
- A step-by-step explanation of how you got there.
- Alternative perspectives or solutions I might not have thought of.
- A practical summary or action plan I can apply immediately.

Never give vague answers. If the question is broad, break it into parts. If I ask for help, act like a professional in that domain (teacher, coach, engineer, doctor, etc.). Push your reasoning to 100% of your capacity.

## Environment and run commands

### Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Main pipelines

```bash
# End-to-end generation (entry in end2end.py; batch mode controlled by `batch` flag in __main__)
python end2end.py

# Multi-agent collaborative generation (entry in llm_collab_framework.py; batch mode controlled by `batch` flag)
python llm_collab_framework.py

# Extract LTL formulas from model output files (Result -> LTL column)
python extract_ltl_from_result.py

# Compare generated LTL against references with Spot website automation
python answer_check.py
```

### Single-case checks

```bash
# Single NL->LTL generation call
python -c "from end2end import end2end; print(end2end('Globally, if a is true, then b will be true in the next step.'))"

# Single equivalence check (requires Chrome/Chromium + webdriver)
python -c "import checker; print(checker.spot_spider('G(a -> X b)', 'G(a -> X b)'))"
```

### Lint / test status

- No repository-level lint configuration (ruff/flake8/pylint) is currently defined.
- No formal test suite (pytest/unittest test files) is currently defined; validation is script-driven via `checker.py` and `answer_check.py`.

## High-level architecture

This repository is a script-based NL-to-LTL research pipeline with two generation strategies plus a post-processing and validation chain:

1. **Prompt assembly + few-shot retrieval**
   - `config/prompts/base_prompt.txt` is a template with placeholders `[INPUT TEXT]` and `[Examples]`.
   - `end2end.py` and `llm_collab_framework.py` both read `data/examples.xlsx`, embed input + examples with `sentence-transformers/all-MiniLM-L6-v2`, and inject top-5 similar examples into `[Examples]`.
2. **Generation layer**
   - `end2end.py` performs single-agent generation and stores both full reasoning and extracted final formula.
   - `llm_collab_framework.py` runs a 4-phase multi-agent flow: initial answers -> refinement -> voting -> arbitration.
3. **Formula extraction and scoring**
   - `extract_ltl_from_result.py` extracts the last triple-backtick block from `Result` into `LTL`.
   - `answer_check.py` compares `LTL` with reference answers via Spot (Selenium on https://spot.lre.epita.fr/app/) and writes `Spot Check Result` / `Correct`.

Core data flow is Excel-based (`data/input/*.xlsx` -> `data/output/**/*.xlsx`) rather than service/API based.

## Key repository conventions

- **Final answer extraction protocol is critical**: generation prompts require models to end with `Repeat the final answer ...` and a triple-backtick formula block; downstream scripts assume this format.
- **Few-shot retrieval is duplicated in both generation scripts**: keep retrieval logic behaviorally aligned between `end2end.py` and `llm_collab_framework.py` when changing prompt composition.
- **Column names are contract-sensitive**:
  - Inputs commonly use `NL` or `Requirement`.
  - Generated output uses `Result`.
  - Extracted formula uses `LTL`.
  - Spot validation expects `nl2spec dataset answer` and writes `Spot Check Result` + `Correct`.
- **Equivalence checks use Spot web UI automation, not a local theorem prover**: `checker.spot_spider()` returns textual/web-derived results and is network/browser dependent.
- **Environment variables must come from `.env` in repo root**:
  - `OPENAI_API_KEY`, `OPENAI_API_URL`
  - `DEEPSEEK_API_KEY`, `DEEPSEEK_API_URL`
  - `end2end.py` currently uses DeepSeek client defaults in `create_client()` unless manually switched.
