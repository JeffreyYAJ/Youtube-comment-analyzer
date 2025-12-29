from services.youtube_service import get_video_comments
from services.ai_service import analyze_comments
from config.settings import YOUTUBE_API_KEY, GEMINI_API_KEY

def analyze_video(video_id: str):
    comments = get_video_comments(YOUTUBE_API_KEY, video_id)

    if not comments:
        return {"error": "No comments found"}

    return analyze_comments(GEMINI_API_KEY, comments)
