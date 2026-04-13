import requests
import feedparser

print("yellow world!")

my_headers = {"User-Agent": "homelab-rss/1.0"}

r = requests.get("https://www.reddit.com/r/stocks/.rss", headers=my_headers)
print(r.status_code)

rss_feed = feedparser.parse(r.content)

for entry in rss_feed.entries:
    print(entry.title)
    print(entry.link)