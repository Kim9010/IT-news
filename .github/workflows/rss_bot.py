import os
import requests
import feedparser

CLIENT_ID = os.environ["CLIENT_ID"]
CLIENT_SECRET = os.environ["CLIENT_SECRET"]
BOT_ID = os.environ["BOT_ID"]
USER_ID = os.environ["USER_ID"]
RSS_URL = os.environ["RSS_URL"]

def get_access_token():
    url = "https://auth.worksmobile.com/oauth2/v2.0/token"
    data = {
        "grant_type": "client_credentials",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope": "bot"
    }
    res = requests.post(url, data=data)
    res.raise_for_status()
    return res.json()["access_token"]

def get_latest_news(feed_url, limit=5):
    feed = feedparser.parse(feed_url)
    return feed.entries[:limit]

def send_message(token, title, link):
    url = f"https://www.worksapis.com/v1.0/bots/{BOT_ID}/users/{USER_ID}/messages"
    headers = {
        "Content-Type": "application/json; charset=UTF-8",
        "Authorization": f"Bearer {token}"
    }
    data = {
        "content": {
            "type": "text",
            "text": f"📰 {title}\n{link}"
        }
    }
    res = requests.post(url, headers=headers, json=data)
    print(res.status_code, res.text)

def main():
    token = get_access_token()
    news_list = get_latest_news(RSS_URL)

    for item in news_list:
        send_message(token, item.title, item.link)

if __name__ == "__main__":
    main()
