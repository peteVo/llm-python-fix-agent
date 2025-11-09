# LLM-Based Python Code Fixing Agent

This project implements an **LLM-based agent** that fixes buggy Python code and evaluates its quality using the **Python subset of HumanEvalFix** (or a small representative subset).

## Overview

- Framework: **LangGraph** (ReAct-style agent)
- Model: **Qwen3-0.6B** (lightweight open-source)
- Sandbox: **Docker** for safe code execution
- Evaluation: **pass@1** metric on HumanEvalFix

## Structure

```
llm-python-fix-agent/
│
├── agent/
│ ├── fix_agent.py # Core LLM code fixer
│ ├── check_file.py # Run agent on a file
│ ├── sandbox.py # Docker sandbox
│
├── evaluation/
│ └── run_evaluation.py # Evaluate on HumanEvalFix
│
├── buggy.py # Example buggy script
└── requirements.txt
```

## Setup

```bash
git clone https://github.com/<your-username>/llm-python-fix-agent.git
cd llm-python-fix-agent
conda create -n fix-agent python=3.10 -y
conda activate fix-agent
pip install -r requirements.txt
```

## Usage

Fix a single file
```bash
python agent/check_file.py buggy.py
```
Run evaluation

```bash
python evaluation/run_evaluation.py
```

Results are saved in ```evaluation/results.json.```

## Metrics

Evaluation uses the **pass@1** metric (functional correctness) based on the HumanEvalFix benchmark.

## Author

Trọng Phát Võ — Computer Science student passionate about programming, AI, and bioinformatics.