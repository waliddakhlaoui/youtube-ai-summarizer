
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable
)

ytt_api = YouTubeTranscriptApi()

video_id = "OTwp3xtd4dg"

try:
    # Retrieve the transcript
    transcript = ytt_api.fetch(video_id)

    # Combine all text segments
    full_text = " ".join(
        snippet.text for snippet in transcript
    )

    print(full_text)
    print("\nTotal characters:", len(full_text))

except TranscriptsDisabled:
    print("This video does not provide accessible transcripts.")

except NoTranscriptFound:
    print("No transcript was found for this video.")

except VideoUnavailable:
    print("This video is unavailable.")

except Exception as e:
    print("An unexpected error occurred:", e)
