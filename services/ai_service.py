import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Create a .env file with GROQ_API_KEY=your_key"
    )

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-20b"


def ask_ai(prompt, temperature=0.3):
    """
    Send a prompt to the model and return the text response.
    Wrapped in try/except so one failed call doesn't crash the whole app.
    """
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
        )
        return response.choices[0].message.content
    except Exception as error:
        return f"[Error generating response: {error}]"


def generate_one_example(task):
    """
    Generate ONE example that demonstrates the task's expected behavior.

    NOTE: We intentionally do NOT force an "Input: / Output:" format here.
    That format only makes sense for tasks that literally transform an
    input into an output (e.g. "reverse a string"). For open-ended tasks
    (e.g. "design a fraud detection system", "explain X"), forcing that
    shape produces artificial, unhelpful examples that can confuse the
    model instead of guiding it. So we let the model choose the example
    format that naturally fits the task.
    """

    prompt = f"""
You are helping build a one-shot prompting example.

Task the user wants solved:

{task}

Write ONE short, realistic example that demonstrates what a good response
to this exact task looks like.

Rules:
- Choose whatever format naturally fits the task (Input/Output pairs for
  transformation-style tasks, a short Q&A for conceptual tasks, a mini
  worked example for design/analysis tasks, etc.). Do not force an
  Input/Output format if it doesn't fit.
- The example must demonstrate the SAME kind of task, not solve the
  actual task itself.
- Keep it short and clearly separated from any instructions.
"""

    return ask_ai(prompt)


def generate_few_examples(task):
    """
    Generate THREE examples, same reasoning as generate_one_example above:
    let the format match the task instead of forcing Input/Output.
    """

    prompt = f"""
You are helping build a few-shot prompting set.

Task the user wants solved:

{task}

Write THREE short, realistic examples that demonstrate what a good
response to this exact task looks like.

Rules:
- Choose whatever format naturally fits the task (Input/Output pairs for
  transformation-style tasks, a short Q&A for conceptual tasks, a mini
  worked example for design/analysis tasks, etc.). Do not force an
  Input/Output format if it doesn't fit.
- All three examples must demonstrate the SAME kind of task, not solve
  the actual task itself.
- Keep each example short and clearly separated from the others.
"""

    return ask_ai(prompt)


def evaluate_responses(task, responses):
    """
    Ask the model to score each technique's response.

    Fixes vs. the original version:
    - Responses are formatted as clearly labeled, readable sections
      instead of a raw Python dict (which had escaped \\n characters and
      quotes that made it harder for the model to separate answers).
    - temperature=0 for more consistent, repeatable grading.
    - Quality Score is recomputed in Python from the sub-scores (see
      app.py) instead of trusting the model's own arithmetic.
    """

    formatted_responses = "\n\n".join(
        f"--- {technique} ---\n{answer}" for technique, answer in responses.items()
    )

    prompt = f"""
You are an expert evaluator for AI generated answers.

Your job is to compare the QUALITY of answers produced by different prompting techniques.

Task:

{task}

Answers (each clearly labeled):

{formatted_responses}

Evaluate the answers only.

Do NOT consider:
- Prompt length
- Number of words
- Response length
- Amount of explanation

A short correct answer can be better than a long answer.

Evaluation criteria:

1. Correctness (40%)
Is the answer technically/factually correct?

2. Task Fulfillment (30%)
Does it completely satisfy the requested task?

3. Solution Quality (20%)
Is the approach appropriate, efficient, and useful?

4. Instruction Following (10%)
Did it follow the user's requirements?

Scoring:

Give each criterion a score from 0 to 10.
Judge each answer independently and on its own merits before comparing.

Important:

- Compare answers fairly.
- Do not assume Reasoning is always better.
- Do not assume Few-shot is always better.
- The best technique depends on the actual answer quality.
- If two answers are genuinely equal in quality, it is fine to give them equal scores.

Return JSON only, no preamble, no markdown fences:

[
{{
"Technique":"Zero-shot",
"Correctness":0,
"Task Fulfillment":0,
"Solution Quality":0,
"Instruction Following":0,
"Reason":""
}},
{{
"Technique":"One-shot",
"Correctness":0,
"Task Fulfillment":0,
"Solution Quality":0,
"Instruction Following":0,
"Reason":""
}},
{{
"Technique":"Few-shot",
"Correctness":0,
"Task Fulfillment":0,
"Solution Quality":0,
"Instruction Following":0,
"Reason":""
}},
{{
"Technique":"Reasoning",
"Correctness":0,
"Task Fulfillment":0,
"Solution Quality":0,
"Instruction Following":0,
"Reason":""
}}
]
"""

    return ask_ai(prompt, temperature=0)
