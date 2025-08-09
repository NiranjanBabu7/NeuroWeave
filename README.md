# NeuroWeave PoC

## Overview  
NeuroWeave is a proof-of-concept local AI system enabling basic cross-species communication using multimodal signal simulation and GPT-based translation. It demonstrates how gpt-oss-style models can be used offline to translate between biological signals and human language.

## Getting Started

### Backend Setup  
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload --host 0.0.0.0 --port 8000
