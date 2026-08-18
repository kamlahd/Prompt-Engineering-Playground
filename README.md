# 🧠 Dynamic Prompt Engineering Playground

## Project Overview

Dynamic Prompt Engineering Playground is a Streamlit-based application designed to experiment with and compare different prompt engineering strategies.

The application allows users to enter any task and automatically generates multiple prompting approaches:

- Zero-shot Prompting
- One-shot Prompting
- Few-shot Prompting
- Reasoning Prompting

Each technique generates a response, then the responses are evaluated and compared based on answer quality.

---

# Objectives

The main objectives of this project are:

- Understand the impact of different prompting techniques on AI responses.
- Compare multiple prompting strategies on the same task.
- Automatically generate suitable examples for One-shot and Few-shot prompting.
- Analyze response quality using an AI evaluation system.
- Build a practical playground for experimenting with Large Language Models (LLMs).

---

# Features

## Prompting Techniques

### Zero-shot Prompting
Tests the model's ability to solve a task without examples.

### One-shot Prompting
Provides one example to demonstrate the expected behavior.

### Few-shot Prompting
Provides multiple examples to help the model identify patterns.

### Reasoning Prompting
Encourages structured thinking before generating the final answer.


## Dynamic Example Generation

The system automatically creates examples that match the user's task.

Examples are generated according to the task type instead of forcing a fixed format.


## Response Quality Evaluation

Generated answers are evaluated using:

- Correctness
- Task Fulfillment
- Solution Quality
- Instruction Following

The final Quality Score is calculated using a weighted formula inside Python to ensure consistent scoring.


---

# Technologies and Frameworks

## Programming Language

- Python


## Frameworks and Libraries

- Streamlit
- Groq API
- python-dotenv
- Pandas


## AI Model

- OpenAI GPT OSS 20B through Groq API


---

# Installation and Setup


## 1. Clone Repository

```bash
git clone <repository-url>

cd Prompt-Engineering-Playground