import os
import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound
import google.generativeai as genai
from dotenv import load_dotenv
import textwrap
from fpdf import FPDF
import io
from io import BytesIO


# Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash-lite")

# App UI
st.set_page_config(page_title="YouTube Notes Generator", layout="centered")
st.title("📝 YouTube Summary App")

# Input for YouTube link
youtube_link = st.text_input("🔗 Enter YouTube video link")

# Language and style options
language_map = {
    "English": "en", "Hindi": "hi", "Spanish": "es", "French": "fr", "German": "de",
    "Arabic": "ar", "Chinese (Traditional)": "zh-Hant", "Dutch": "nl", "Italian": "it",
    "Japanese": "ja", "Korean": "ko", "Portuguese": "pt", "Russian": "ru", "Thai": "th"
}
selected_lang = st.selectbox("🌐 Choose language for summary", list(language_map.keys()))
style = st.radio("📄 Choose summary style", ["Bullet Points", "Paragraph"])

# Transcript fetcher
def get_transcript(video_url, lang_code):
    try:
        video_id = video_url.split("v=")[1].split("&")[0]
        transcript = YouTubeTranscriptApi.list_transcripts(video_id)
        try:
            translated_transcript = transcript.find_transcript([lang_code])
        except:
            translated_transcript = transcript.find_transcript(['en']).translate(lang_code)
        transcript_data = translated_transcript.fetch()
        return " ".join([entry.text for entry in transcript_data])
    except (TranscriptsDisabled, NoTranscriptFound) as e:
        st.error(f"Transcript Error: {e}")
        return None
    except Exception as e:
        st.error(f"An error occurred: {e}")
        return None

# Gemini summary generator
def generate_summary(text, lang, style):
    prompt = f"""
    Summarize the following transcript in {lang}.
    Return the summary in {'bullet points' if style == 'Bullet Points' else 'paragraph'} format.

    Transcript:
    {text}
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"Model Error: {e}")
        return None

# PDF exporter
def export_pdf(text):
    pdf = FPDF()
    pdf.add_page()

    # Set font
    font_path = os.path.join("fonts", "DejaVuSans.ttf")
    pdf.add_font("DejaVu", "", font_path, uni=True)
    pdf.set_font("DejaVu", size=12)

    max_width = pdf.w - 2 * pdf.l_margin
    avg_char_width = pdf.get_string_width("A") or 1
    max_chars = int(max_width / avg_char_width)

    for line in text.split('\n'):
        wrapped_lines = textwrap.wrap(line, width=max_chars, break_long_words=True)
        for wrapped_line in wrapped_lines:
            pdf.cell(0, 10, wrapped_line, ln=True)

    # Output to memory stream (no .encode())
    pdf_output = io.BytesIO()
    pdf_output.write(pdf.output(dest='S'))  # already bytes
    pdf_output.seek(0)
    return pdf_output

# Main Logic
if st.button("Generate Summary"):
    if youtube_link:
        transcript_text = get_transcript(youtube_link, language_map[selected_lang])
        if transcript_text:
            summary = generate_summary(transcript_text, selected_lang, style)
            if summary:
                st.success("✅ Summary generated successfully!")

                # Display summary first
                with st.expander("📄 Generated Summary", expanded=True):
                    st.markdown(summary)

                # Then show editing area
                edited_text = st.text_area("✏️ Edit the summary if needed:", value=summary, height=300)

                # Download button
                pdf_data = export_pdf(edited_text)
                st.download_button("⬇️ Download as PDF", data=pdf_data, file_name="summary.pdf", mime="application/pdf")
    else:
        st.warning("Please paste a YouTube link.")
