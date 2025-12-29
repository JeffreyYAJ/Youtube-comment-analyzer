from googleapiclient.discovery import build
import os

def get_video_comments(api_key: str, video_id: str, max_results=50) -> list[str]:
    os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"
    youtube = build("youtube", "v3", developerKey=api_key)
    request = youtube.commentThreads().list(part="snippet",videoId=video_id,maxResults=max_results)
    comments = []
    index = 1

    while request:
        response = request.execute()
        for item in response.get("items", []):
            text = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
            comments.append(f"{index}. {text}")
            index += 1

        request = youtube.commentThreads().list_next(request, response)

    return comments
