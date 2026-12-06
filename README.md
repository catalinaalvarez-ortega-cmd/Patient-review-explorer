# Patient Review Explorer

## Project Overview

The aim of this project is to develop an NLP-based application for exploring and analysing patients experiences with medical treatments.

## Corpus

- Name: [Drug Reviews (Druglib.com)](https://doi.org/10.24432/C55G6J)
- Source: UCI Machine Learning Repository
- Size : 4,143 documents (4,142 after preprocessing).
- I chose this corpus because I am interested in applying NLP to medical data. In addition, this project is particularly interesting to me because it combines several NLP approaches, including emotion detection, medical entity extraction, sentiment analysis, and semantic search. 

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/catalinaalvarez-ortega-cmd/Patient-review-explorer.git
cd Patient-review-explorer
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Download and load the corpus

Download the Drug Reviews dataset from the UCI Machine Learning Repository:

```bash
python download_corpus.py
```

Load the corpus and display its basic statistics:

```bash
python load_corpus.py
```

### 5. Run the TF-IDF baseline search

Enter a search query to retrieve the five most relevant patient reviews based on cosine similarity:

```bash
python baseline_search.py "difficulty sleeping"
```

### 6. Set up and run the local LLM

Download and install [Ollama](https://ollama.com/download).

Download the Qwen 2.5 7B model:

```bash
ollama pull qwen2.5:7b
```

Run the Python script to test the local LLM:

```bash
python llm_check.py
```

## Week 1 Progress

This week, I created a GitHub repository and set up my Python environment. I chose the Drug Reviews dataset because I am interested in applying NLP to medical data. During preprocessing, I encountered missing values and removed one empty document. I implemented a TF-IDF search system and tested different queries to identify its strengths and limitations. Finally, I tested a local language model using Ollama and observed its limitations when answering a question without access to the corpus.