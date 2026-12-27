from dotenv import load_dotenv
from google import genai

# Load the API key from .env
load_dotenv()

# Create a Gemini client
client = genai.Client()



def summarize_chunk(chunk, summary_length="Medium"):

    instructions = {
        "Short": "Create a very short summary containing only the essential ideas.",
        "Medium": "Create a balanced summary containing the important ideas and explanations.",
        "Detailed": "Create a detailed summary covering the important concepts, explanations, and examples."
    }

    prompt = f"""
    Summarize the following YouTube transcript.

    Instructions:
    - {instructions[summary_length]}
    - Remove unnecessary repetition.
    - Use clear and simple language.
    - Do not invent information.

    Transcript:
    {chunk}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


def summarize_transcript(chunks, summary_length="Medium", progress_callback=None):

    summaries = []

    for i, chunk in enumerate(chunks):

        summary = summarize_chunk(chunk, summary_length)

        summaries.append(summary)

        if progress_callback:
            progress_callback((i + 1) / len(chunks))

    return summaries

def combine_summaries(summaries):

    combined_text = "\n\n".join(summaries)

    prompt = f"""
    You are summarizing a YouTube video.

    Below are summaries of different parts of the same video.

    Create one complete and coherent summary.

    Instructions:
    - Combine related ideas.
    - Remove repeated information.
    - Preserve all important points.
    - Organize the summary into clear paragraphs.
    - Do not invent information.

    Summaries:
    {combined_text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
