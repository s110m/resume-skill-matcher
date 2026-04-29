import sys
import os
import pandas as pd
import streamlit as st

sys.path.append(os.path.abspath("src"))

from matcher import rank_skills


st.set_page_config(
    page_title="Resume Skill Matcher",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 Resume Skill Matcher using Word2Vec")

st.write(
    "Paste a job description below. The app will suggest the most relevant skills "
    "using Word2Vec embeddings and cosine similarity."
)

job_description = st.text_area(
    "Job Description",
    height=250,
    placeholder="Paste job description here..."
)

top_k = st.slider("Number of skills to show", 5, 20, 10)

if st.button("Find Relevant Skills"):
    if job_description.strip() == "":
        st.warning("Please enter a job description.")
    else:
        results = rank_skills(job_description, top_k=top_k)

        df = pd.DataFrame(results)
        df["score"] = df["score"].round(4)

        st.subheader("Top Matching Skills")
        st.dataframe(df, use_container_width=True)

        st.bar_chart(df.set_index("skill")["score"])