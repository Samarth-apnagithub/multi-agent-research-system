
import streamlit as st
from pipeline import run_pipeline

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ResearchAI | Multi-Agent Research",
    page_icon="🧠",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background-color: #0B1020;
    color: #FFFFFF;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.hero {
    text-align: center;
    padding: 35px 10px;
}

.hero h1 {
    font-size: 48px;
    font-weight: 800;
    color: #FFFFFF;
}

.hero p {
    color: #9CA3AF;
    font-size: 17px;
}

.agent-card {
    background: #151D30;
    border: 1px solid #27334A;
    padding: 20px;
    border-radius: 14px;
    margin-bottom: 12px;
}

.stButton button {
    background: #6558F5;
    color: white;
    border-radius: 10px;
    height: 48px;
    font-weight: 600;
    border: none;
    width: 100%;
}

.stTextInput input {
    background-color: #151D30;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>ResearchAI 🧠</h1>
    <p>Multi-Agent Intelligence & Research Platform</p>
</div>
""", unsafe_allow_html=True)


# ---------------- RESEARCH INPUT ----------------

st.markdown("### Start your research")

topic = st.text_input(
    "Research Topic",
    placeholder="e.g. Latest developments in Artificial Intelligence"
)

start = st.button("🚀 Start Research")


# ---------------- AGENT WORKFLOW ----------------

st.markdown("---")
st.markdown("### Your AI Research Team")

col1, col2, col3, col4 = st.columns(4)

agents = [
    ("🔎", "Search Agent", "Finds reliable sources"),
    ("📖", "Reader Agent", "Extracts detailed content"),
    ("✍️", "Writer Agent", "Creates research reports"),
    ("🛡️", "Critic Agent", "Reviews report quality")
]

for col, agent in zip(
    [col1, col2, col3, col4], agents
):
    with col:
        st.markdown(f"""
        <div class="agent-card">
            <h2>{agent[0]}</h2>
            <b>{agent[1]}</b>
            <p style="color:#9CA3AF">{agent[2]}</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- RUN PIPELINE ----------------

if start:

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:

        try:
            with st.spinner(
                "Your AI agents are working on your research..."
            ):
                result = run_pipeline(topic)

            st.success("Research completed successfully!")

            # SEARCH RESULTS
            with st.expander("🔎 Search Agent Results"):
                st.write(result["search_results"])

            # SCRAPED CONTENT
            with st.expander("📖 Reader Agent Results"):
                st.write(result["scraped_content"])

            # FINAL REPORT
            st.markdown("---")
            st.markdown("## 📄 Final Research Report")

            st.markdown(result["report"])

            # CRITIC FEEDBACK
            st.markdown("---")
            st.markdown("## 🛡️ Critic Review")

            st.write(result["feedback"])

            # DOWNLOAD REPORT
            report_text = str(result["report"])

            st.download_button(
                label="⬇️ Download Research Report",
                data=report_text,
                file_name="research_report.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Research failed: {str(e)}")


# ---------------- FOOTER ----------------

st.markdown("---")
st.caption(
    "ResearchAI | Powered by Multi-Agent Intelligence"
)
