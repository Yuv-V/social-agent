import os
import requests
from dotenv import load_dotenv

load_dotenv()

META_TOKEN = os.getenv("META_ACCESS_TOKEN")
IG_USER_ID = os.getenv("IG_USER_ID")


def post_instagram(caption, image_url):
    url = f"https://graph.facebook.com/v19.0/{IG_USER_ID}/media"

    payload = {
        "image_url": image_url,
        "caption": caption,
        "access_token": META_TOKEN
    }

    res = requests.post(url, data=payload)
    creation_id = res.json().get("id")

    publish_url = f"https://graph.facebook.com/v19.0/{IG_USER_ID}/media_publish"

    publish_payload = {
        "creation_id": creation_id,
        "access_token": META_TOKEN
    }

    return requests.post(publish_url, data=publish_payload).json()

def publish(content, media_url, platform="instagram"):
    caption = content["instagram"]["caption"]

    if platform == "instagram":
        return post_instagram(caption, media_url)