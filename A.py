import feedparser
import pandas as pd 
url = "https://www.cert.ssi.gouv.fr/avis/feed/"
rss_feed = feedparser.parse(url)
data ={
    "Titre" : [],
    "Description" : [],
    "Lien" : [],
    "Date" : []
}
for entry in rss_feed.entries:
    data["Titre"].append(entry.title)
    data["Description"].append(entry.description)
    data["Lien"].append(entry.link)
    data["Date"].append(entry.published)
df = pd.DataFrame(data)
print(df["Lien"])