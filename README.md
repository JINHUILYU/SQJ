# NL2LTL: Transforming Natural Language Requirements into Linear Temporal Logic with Large Language Models

A research framework for converting natural language requirements to Linear Temporal Logic (LTL) expressions using large language models, featuring multiple generation approaches and automated evaluation mechanisms.

## 📌 Project Overview

This system converts natural language descriptions to Linear-time Temporal Logic (LTL) expressions through multiple LLM-driven approaches:

1. **End-to-End Generation** (`end2end.py`) - Direct LTL generation with similarity-based example selection
2. **Collaborative Multi-Agent Framework** (`llm_collab_framework.py`) - Multi-agent consensus mechanism with refinement, voting and arbitration
3. **Automated Validation** (`checker.py`, `answer_check.py`) - LTL formula equivalence checking using Spot LTL tools
4. **Result Processing** (`extract_ltl_from_result.py`) - Extract and analyze LTL formulas from model outputs

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Chrome/Chromium browser (for Spot LTL validation)
- API keys for supported LLM providers

### 1. Environment Setup

```bash
# Clone repository
git clone https://github.com/xxx.git
cd nl2ltl

# Create virtual environment
conda create -n nl2ltl python=3.12
conda activate nl2ltl

# Alternative with venv
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate.bat  # Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Create a `.env` file in the project root:

```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_API_URL=https://api.openai.com/v1

# DeepSeek Configuration  
DEEPSEEK_API_KEY=your_deepseek_api_key_here
DEEPSEEK_API_URL=https://api.deepseek.com
```

### 4. Run Examples

```bash
# End-to-end single question processing
python end2end.py

# Collaborative multi-agent processing
python llm_collab_framework.py

# Batch processing with result validation
python answer_check.py
```

## 🏗 Project Structure

```
nl2ltl/
├── config/
│   └── prompts/
│       └── base_prompt.txt      # Main prompt template for LTL generation
├── data/
│   ├── input/                   # Input datasets (Excel format)
│   │   ├── aerospace-dataset.xlsx
│   │   ├── nl2spec-dataset.xlsx
│   │   └── ...
│   ├── output/                  # Generated results and evaluations
│   │   ├── end2end/             # End-to-end generation results
│   │   └── collaborative/       # Multi-agent collaboration results
│   └── examples.xlsx            # Few-shot examples for similarity matching
├── end2end.py                   # Direct LTL generation with example selection
├── llm_collab_framework.py      # Multi-agent collaborative framework
├── checker.py                   # LTL formula equivalence checker
├── answer_check.py              # Batch validation using Spot LTL
├── extract_ltl_from_result.py   # Extract LTL formulas from model outputs
└── requirements.txt             # Python dependencies
```

## 🛠 Core Components

### 1. End-to-End Generation (`end2end.py`)

Direct natural language to LTL conversion with similarity-based example selection:

- Uses sentence transformers for semantic similarity
- Selects top-5 most similar examples from training data
- Supports batch processing of datasets
- Configurable LLM models (OpenAI, DeepSeek, etc.)

### 2. Collaborative Framework (`llm_collab_framework.py`)

Multi-agent consensus mechanism with four phases:

1. **Initial Generation** - Three agents independently generate LTL formulas
2. **Refinement** - Agents review and improve their answers based on others' responses  
3. **Voting** - Agents vote for the best answer among refined solutions
4. **Arbitration** - Final decision-making when voting results in ties

### 3. Auxiliary Tools

- **`checker.py`** - Core Spot LTL web scraper for formula equivalence checking
- **`answer_check.py`** - Batch validation with retry mechanisms and progress saving
- **`extract_ltl_from_result.py`** - Extract LTL formulas from model response text

## 📊 Supported Datasets

The framework supports various input formats:

- **nl2spec dataset** - Standard benchmark for NL to LTL conversion
- **Custom datasets** - Excel format with 'NL' or 'Requirement' columns
- **Examples database** - Training examples for few-shot learning

## 🔧 Configuration

### Environment Variables

```bash
# Required API configurations
OPENAI_API_KEY=your_openai_key
OPENAI_API_URL=https://api.openai.com/v1
DEEPSEEK_API_KEY=your_deepseek_key  
DEEPSEEK_API_URL=https://api.deepseek.com
```

### Model Selection

Edit the model configuration in each script:

```python
# In end2end.py or llm_collab_framework.py
model="deepseek-chat"        # DeepSeek-V3
# model="deepseek-reasoner"  # DeepSeek-R1  
# model="gpt-3.5-turbo"      # GPT-3.5-turbo
# model="gpt-4o"             # GPT-4o
# model="o3"                 # GPT-o3
```

## 📖 Usage Examples

### Single Question Processing

```python
from end2end import end2end

# Simple usage
question = "Globally, if a is true, then b will be true in the next step."
result = end2end(question)
print(result)
```

### Batch Processing

```python
# Configure batch processing in end2end.py
batch = True
# Processes data/input/nl2spec-dataset.xlsx
# Outputs to data/output/end2end/results.xlsx
```

### Collaborative Processing

```python
from llm_collab_framework import collaborative_decision

question = "Globally, if a is true, then b will be true in the next step."
result = collaborative_decision(question)
```

### Validation Workflow

```python
from answer_check import process_excel

# Validate generated results against reference formulas
process_excel(
    "data/output/results.xlsx",
    "data/output/results_validated.xlsx"
)
```

## 🎯 Research Applications

This framework supports various research scenarios:

- **Comparative Studies** - Evaluate different LLM models on NL2LTL tasks
- **Consensus Mechanisms** - Study multi-agent collaboration for improved accuracy
- **Prompt Engineering** - Experiment with different prompt templates and strategies
- **Dataset Analysis** - Process and evaluate large-scale requirement datasets

## 🚨 Requirements

- Python 3.8+
- Chrome/Chromium browser (for Spot LTL validation)
- Internet connection (for LLM APIs and Spot LTL website)
- Sufficient API credits for batch processing

## 📝 Citation

If you use this framework in your research, please cite:

```bibtex
@article{nl2ltl2024,
  title={NL2LTL: Transforming Natural Language Requirements into Linear Temporal Logic with Large Language Models},
  author={Your Name},
  journal={Conference/Journal Name},
  year={2025}
}
```