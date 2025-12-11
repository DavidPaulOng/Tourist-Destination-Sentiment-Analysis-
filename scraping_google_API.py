from googleapiclient.discovery import build
import pandas as pd

API_KEY = '[API KEY]'
VIDEOS = {
    "the strip, las vegas" : "_KEb4P3t9Ec",
    "times square, new york" : "9FO3z-PfPoE",
    "central park, new york " : "RYyl6hvHfQo",
    "union station, washington" : "",
    "niagara falls, new york" : ""
}

def video_comments(video_id, pages):
    youtube = build('youtube', 'v3', developerKey=API_KEY)
    next_page_token = None
    data = {
        "authorDisplayName" : [],
        "textDisplay" : [],
        "likeCount" : [],
        "publishedAt" : [],
        "totalReplyCount" : [],
        "videoId" : []

    }

    for i in range(pages):
        response = youtube.commentThreads().list(
            part='snippet',
            videoId = video_id,
            pageToken = next_page_token,
            maxResults = 1
        ).execute()
        for item in response['items']:
            data["authorDisplayName"].append(item['snippet']['topLevelComment']['snippet']['authorDisplayName'])
            data["textDisplay"].append(item['snippet']['topLevelComment']['snippet']['textDisplay'])
            data["likeCount"].append(item['snippet']['topLevelComment']['snippet']['likeCount'])
            data["publishedAt"].append(item['snippet']['topLevelComment']['snippet']['publishedAt'])
            data["totalReplyCount"].append(item['snippet']['totalReplyCount'])
            data["videoId"].append(item['snippet']['topLevelComment']['snippet']['videoId'])
        
        next_page_token = response.get("nextPageToken")

        if not next_page_token:
            print(f"Available comments is less than {i * 100}")
            break

    return pd.DataFrame(data)

for name, id in VIDEOS.items():
    data = video_comments(id, pages = 15)
    data.to_csv(name+".csv")

