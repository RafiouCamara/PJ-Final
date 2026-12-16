import feedparser
import pandas as pd 
import requests
import re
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
#print(df["Lien"])

url = "https://www.cert.ssi.gouv.fr/alerte/CERTFR-2024-ALE-001/json/"
response = requests.get(url)
b_cves = response.json()
#Extraction des CVE reference dans la clé cves du dict data
ref_cves=list(b_cves["cves"])
#attention il s’agit d’une liste des dictionnaires avec name et url comme clés
# Extraction des CVE avec une regex
cve_pattern = r"CVE-\d{4}-\d{4,7}"
cve_list = list(set(re.findall(cve_pattern, str(b_cves))))
Cves = {
    "CVE": cve_list
}
df_cves = pd.DataFrame(Cves)
print(df_cves)