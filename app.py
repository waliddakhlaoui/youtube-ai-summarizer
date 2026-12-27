
import streamlit as st

from text_processor import clean_text, split_into_chunks
from youtube_service import extract_video_id, get_transcript
from ai_service import summarize_transcript, combine_summaries

st.set_page_config(
    page_title="YouTube AI Summarizer",
    page_icon="▶",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>

.stApp {
    background: #071511;
    color: #F0F5F2;
}

.block-container {
    max-width: 1050px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}

.hero {
    text-align: center;
    padding: 45px 0 35px 0;
}

.hero h1 {
    font-size: 46px;
    font-weight: 750;
    color: #F0F5F2;
    letter-spacing: -1.5px;
    margin-bottom: 12px;
}

.hero h1 span {
    color: #34D399;
}

.hero p {
    color: #9BAFA5;
    font-size: 17px;
}

.section-label {
    color: #34D399;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 10px;
}

div[data-testid="stTextInput"] input {
    background: #0B1F18;
    border: 1px solid #28513D;
    border-radius: 10px;
    color: white;
    min-height: 50px;
}

div[data-testid="stTextInput"] input:focus {
    border-color: #34D399;
    box-shadow: 0 0 0 1px #34D399;
}

div[role="radiogroup"] {
    gap: 18px;
}

div[role="radiogroup"] label {
    background: #0B1F18;
    border: 1px solid #28513D;
    border-radius: 9px;
    padding: 10px 18px;
}

div[role="radiogroup"] label:has(input:checked) {
    background: #123D2B;
    border-color: #34D399;
}

.stButton > button {
    width: 100%;
    min-height: 52px;
    background: #34D399;
    color: #071511;
    border: none;
    border-radius: 10px;
    font-size: 16px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #6EE7B7;
    color: #071511;
    border: none;
    transform: translateY(-2px);
}

.result-title {
    color: #34D399;
    font-size: 22px;
    font-weight: 700;
    margin-top: 35px;
}

div[data-testid="stExpander"] {
    background: #0B1F18;
    border: 1px solid #28513D;
    border-radius: 10px;
}

.stProgress > div > div > div {
    background: #34D399;
}

.footer {
    text-align: center;
    color: #668073;
    font-size: 12px;
    margin-top: 55px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">
    <h1>YouTube <span>AI</span> Summarizer</h1>
    <p>Turn long videos into clear, structured summaries in seconds.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- INPUT SECTION ----------------

st.markdown('<div class="section-label">VIDEO SOURCE</div>',
            unsafe_allow_html=True)

video_url = st.text_input(
    "YouTube video URL",
    placeholder="Paste your YouTube video link here...",
    label_visibility="collapsed"
)

st.markdown("<br>", unsafe_allow_html=True)

st.markdown('<div class="section-label">SUMMARY LENGTH</div>',
            unsafe_allow_html=True)

summary_length = st.radio(
    "Choose summary length",
    ["Short", "Medium", "Detailed"],
    index=1,
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown("<br>", unsafe_allow_html=True)

summarize_button = st.button("Generate Summary")


# ---------------- SUMMARIZATION PROCESS ----------------

if summarize_button:

    try:
        video_id = extract_video_id(video_url)

        with st.spinner("Retrieving video transcript..."):
            transcript = get_transcript(video_id)

        cleaned_transcript = clean_text(transcript)
        chunks = split_into_chunks(cleaned_transcript)

        progress_bar = st.progress(0)

        with st.spinner("AI is analyzing and summarizing the video..."):
            summaries = summarize_transcript(
                chunks,
                summary_length=summary_length,
                progress_callback=progress_bar.progress
            )

        progress_bar.empty()

        with st.spinner("Preparing your final summary..."):
             final_summary = combine_summaries(summaries)
             

        st.success("Your summary is ready!")

        st.markdown(
            '<div class="result-title">Your Video Summary</div>',
            unsafe_allow_html=True
        )

        st.markdown(final_summary)

        with st.expander("Video Information"):
            st.write("Video ID:", video_id)
            st.write("Total characters:", len(cleaned_transcript))
            st.write("Total chunks:", len(chunks))

        with st.expander("Individual Chunk Summaries"):
            for i, summary in enumerate(summaries):
                st.markdown(f"**Chunk {i + 1}**")
                st.write(summary)

    except ValueError as e:
        st.error(str(e))

    except Exception as e:
        error_message = str(e).lower()

        if "transcript" in error_message:
            st.error(
                "Could not retrieve the transcript. "
                "This video may not have captions available."
            )

        elif "quota" in error_message or "429" in error_message:
            st.error("Gemini API limit reached. Please wait before trying again.")

        elif "api key" in error_message or "401" in error_message:
            st.error("There is a problem with the Gemini API key.")

        else:
            st.error("Something went wrong while processing this video.")
            st.caption(f"Technical details: {e}")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    Powered by Gemini AI · Built with Streamlit
</div>
""", unsafe_allow_html=True)
