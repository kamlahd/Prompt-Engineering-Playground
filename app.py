import streamlit as st
import pandas as pd
import json
import time
import re

from services.prompt_generator import build_prompts
from services.ai_service import ask_ai, evaluate_responses


st.set_page_config(
    page_title="Prompt Engineering Playground",
    page_icon="🧠",
    layout="wide"
)


st.title("🧠 Prompt Engineering Playground")

st.write(
    "Compare Zero-shot, One-shot, Few-shot and Reasoning prompting techniques."
)


task = st.text_area(
    "Enter your task:",
    height=120,
    placeholder="Example: Create a Python function to reverse a string."
)


if st.button("🚀 Compare Techniques"):

    if not task.strip():
        st.warning("Please enter a task.")
        st.stop()

    # Generate prompts
    with st.spinner("Generating prompts..."):
        prompts = build_prompts(task)

    st.divider()
    st.subheader("📝 Generated Prompts")

    tabs = st.tabs(list(prompts.keys()))

    responses = {}
    performance = []

    for tab, (technique, prompt) in zip(tabs, prompts.items()):

        with tab:

            st.markdown(f"## {technique}")
            st.markdown("### Prompt")
            st.code(prompt)

            start = time.time()

            with st.spinner(f"Generating {technique} response..."):
                response = ask_ai(prompt)

            end = time.time()
            response_time = round(end - start, 2)

            responses[technique] = response

            st.markdown("### Response")
            st.write(response)

            performance.append(
                {
                    "Technique": technique,
                    "Response Time (sec)": response_time,
                    "Prompt Size (words)": len(prompt.split())
                }
            )

    st.divider()

    # -----------------------------
    # Response Quality Analysis
    # -----------------------------

    st.subheader("📊 Response Quality Analysis")

    with st.spinner("Evaluating answer quality..."):
        evaluation = evaluate_responses(task, responses)

    try:
        clean_result = re.sub(r"```json|```", "", evaluation).strip()
        quality_data = json.loads(clean_result)

        quality_df = pd.DataFrame(quality_data)

        # Sub-scores the model is asked to grade individually.
        sub_score_columns = [
            "Correctness",
            "Task Fulfillment",
            "Solution Quality",
            "Instruction Following",
        ]

        for col in sub_score_columns:
            if col in quality_df.columns:
                quality_df[col] = pd.to_numeric(quality_df[col], errors="coerce")

        # Recompute Quality Score ourselves instead of trusting the model's
        # own arithmetic. This keeps the weighting formula exact and
        # consistent, and avoids compounding an LLM math mistake on top of
        # an LLM judgment call.
        weights = {
            "Correctness": 0.4,
            "Task Fulfillment": 0.3,
            "Solution Quality": 0.2,
            "Instruction Following": 0.1,
        }

        quality_df["Quality Score"] = sum(
            quality_df[col] * weight for col, weight in weights.items()
        ).round(2)

        st.dataframe(quality_df, use_container_width=True)

        if "Quality Score" in quality_df.columns:

            top_score = quality_df["Quality Score"].max()
            top_techniques = quality_df[quality_df["Quality Score"] == top_score]

            if len(top_techniques) > 1:
                # Genuine tie: say so instead of silently picking the
                # first row, which is misleading.
                names = ", ".join(top_techniques["Technique"])
                st.success(
                    f"""
🏆 Best Technique(s) (tied):

{names}


Quality Score:

{top_score}/10
"""
                )
            else:
                best = top_techniques.iloc[0]
                st.success(
                    f"""
🏆 Best Technique:

{best['Technique']}


Quality Score:

{best['Quality Score']}/10


Reason:

{best['Reason']}
"""
                )

    except Exception as error:
        st.error("Could not analyze responses.")
        st.write(evaluation)
        st.write(error)

    st.divider()

    # -----------------------------
    # Performance Comparison
    # -----------------------------

    st.subheader("⚡ Performance Comparison")

    performance_df = pd.DataFrame(performance)

    st.dataframe(performance_df, use_container_width=True)

    st.divider()

    st.subheader("📌 Technique Summary")

    st.info(
        """
Zero-shot:
No examples are provided.
Tests direct model understanding.


One-shot:
Uses one example to show the expected behavior.


Few-shot:
Uses multiple examples to improve pattern recognition and consistency.


Reasoning:
Encourages analysis before the final answer.
Useful for complex multi-step problems.
"""
    )
