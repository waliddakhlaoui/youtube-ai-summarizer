# YouTube AI Summarizer

An AI-powered web application that automatically generates summaries of YouTube videos using their transcripts and Google's Gemini AI.

## Overview

YouTube AI Summarizer allows users to enter a YouTube video URL and receive an AI-generated summary of its content.

The application retrieves the video's transcript, processes the text, divides it into smaller chunks, and uses Gemini AI to generate a coherent summary.

## Features

- Extract YouTube video IDs from URLs.
- Retrieve available video transcripts.
- Clean and preprocess transcript text.
- Split long transcripts into manageable chunks.
- Generate AI-powered summaries using Google Gemini.
- Choose between three summary lengths: Short, Medium, and Detailed.
- Display summarization progress.
- Handle common errors, including unavailable transcripts and API limits.
- Dark-themed Streamlit interface.

## Technologies Used

- Python 3.11
- Streamlit
- Google Gemini API
- YouTube Transcript API
- python-dotenv

## Project Structure

```text
youtube-summarizer/
├── app.py
├── ai_service.py
├── youtube_service.py
├── text_processor.py
├── test_ai.py
├── test_chunking.py
├── test_cleaning.py
├── test_transcript.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd youtube-summarizer
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment.

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## API Configuration

This project requires a Google Gemini API key.

1. Create an API key through Google AI Studio.
2. Create a `.env` file in the project root directory.
3. Add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key or `.env` file to GitHub.

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## How It Works

1. The user enters a YouTube video URL.
2. The application extracts the video ID.
3. The YouTube Transcript API retrieves the transcript.
4. The text processor cleans the transcript and divides it into chunks.
5. Gemini AI summarizes each chunk.
6. The application combines the individual summaries into a final summary.
7. The result is displayed through the Streamlit interface.

## Future Improvements

- Display video titles and thumbnails.
- Allow users to download summaries.
- Improve summary formatting with key points and takeaways.
- Add caching to avoid repeated processing.

## Author

Developed as a practical project to explore Python, AI integration, natural language processing, and web application development.