"""
Simple Streamlit UI for the Multi-Agent Research Assistant.

Run with:
    streamlit run app.py
"""
import streamlit as st
from crew import run

st.set_page_config(page_title="Multi-Agent Research Assistant", page_icon="🔎")

st.title("🔎 Multi-Agent Research Assistant")
st.caption("Local RAG + web search, powered by Ollama and CrewAI — fully offline-capable.")

topic = st.text_input(
    "Research topic",
    placeholder="e.g. How is RAG being adopted in enterprise AI systems?",
)

run_button = st.button("Run research crew", type="primary", disabled=not topic)

if run_button:
    with st.status("Planner → Researcher → Writer working...", expanded=True) as status:
        st.write("Planning sub-questions...")
        report = run(topic)
        status.update(label="Done", state="complete")

    st.markdown("## Report")
    st.markdown(report)

    st.download_button(
        "Download report as Markdown",
        data=report,
        file_name="research_report.md",
        mime="text/markdown",
    )

st.divider()
st.caption(
    "Tip: put your own PDFs / notes in `data/sample_docs` and run "
    "`python ingest.py` before using this app — the Researcher agent "
    "checks your local knowledge base before searching the web."
)
