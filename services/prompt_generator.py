from services.ai_service import (
    generate_one_example,
    generate_few_examples
)


def build_prompts(task):

    one_example = generate_one_example(task)

    few_examples = generate_few_examples(task)

    return {

        "Zero-shot":

        f"""
Solve the following task.

Task:

{task}
""",

        "One-shot":

        f"""
Use the following example to understand the expected input and output behavior.

{one_example}


Now solve the task:

{task}
""",

        "Few-shot":

        f"""
Learn the pattern from these examples.

{few_examples}


Now solve the task:

{task}
""",

        "Reasoning":

        f"""
Solve this task.

Follow these steps:

1. Understand the requirements.
2. Determine the best approach.
3. Consider possible edge cases.
4. Provide the final answer.

Task:

{task}
"""

    }
