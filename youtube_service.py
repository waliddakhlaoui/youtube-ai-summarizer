
from urllib.parse import urlparse, parse_qs

from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url):
    parsed_url = urlparse(url.strip())

    # Standard YouTube URL
    if parsed_url.hostname in ("www.youtube.com", "youtube.com", "m.youtube.com"):
        video_id = parse_qs(parsed_url.query).get("v")

        if video_id:
            return video_id[0]

    # Short YouTube URL
    elif parsed_url.hostname == "youtu.be":
        video_id = parsed_url.path.strip("/")

        if video_id:
            return video_id.split("/")[0]

    raise ValueError("Please enter a valid YouTube URL.")


def get_transcript(video_id):
    ytt_api = YouTubeTranscriptApi()

    transcript = ytt_api.fetch(video_id)

    full_text = " ".join(
        snippet.text for snippet in transcript
    )

    return full_text
