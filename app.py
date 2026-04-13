import requests
import feedparser

from flask import Flask, render_template
from datetime import datetime

# def time_ago(entry)

app = Flask(__name__)
@app.route("/")
def hello_world():
    header = {"User-Agent": "homelab-rss/1.0"}
    r = requests.get("https://www.reddit.com/r/stocks/.rss", headers=header)
    print(r.status_code)

    rss_feed = feedparser.parse(r.content)
    print(rss_feed.entries[0].published_parsed)
    return render_template("index.html", posts=rss_feed.entries[:25])

if __name__ == "__main__":
              