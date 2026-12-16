import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_access_token():
    response = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["GOOGLE_CLIENT_ID"],
        "client_secret": os.environ["GOOGLE_CLIENT_SECRET"],
        "refresh_token": os.environ["GOOGLE_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    }, timeout=10)
    return response.json()["access_token"]

def fetch_google_reviews():
    account = os.environ["GOOGLE_ACCOUNT_ID"]
    location = os.environ["GOOGLE_LOCATION_ID"]
    token = get_access_token()
    response = requests.get(
        f"https://mybusiness.googleapis.com/v4/accounts/{account}/locations/{location}/reviews",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    google_reviews = response.json().get("reviews", [])
    
    stars = {"ONE": 1, "TWO": 2, "THREE": 3, "FOUR": 4, "FIVE": 5}
    reviews = []

    for g in google_reviews:
        if "reviewReply" in g:
            continue
        reviews.append({
            "id": g["reviewId"],
            "reviewer_name": g["reviewer"]["displayName"],
            "rating": stars[g["starRating"]],
            "text": g.get("comment", ""),
            "created_at": g["createTime"],
        })

    return reviews

def post_google_reply(review_id, text):
    account = os.environ["GOOGLE_ACCOUNT_ID"]
    location = os.environ["GOOGLE_LOCATION_ID"]
    token = get_access_token()
    url = f"https://mybusiness.googleapis.com/v4/accounts/{account}/locations/{location}/reviews/{review_id}/reply"
    response = requests.put(url, headers={"Authorization": f"Bearer {token}"}, json={"comment": text}, timeout=10)
    response.raise_for_status()