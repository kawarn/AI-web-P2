# ------ imports ---------------------------------------------------

import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin

import os, os.path
from whoosh.index import create_in
from whoosh.fields import *

# ------ variables -------------------------------------------------

lists = []
wordsandlists = []
visited = set()

# ------ index implementation --------------------------------------

schema = Schema(url=ID(stored=True), title=TEXT(stored=True), content=TEXT)

# if no indexdir file: make one
if not os.path.exists("indexdir"):
    os.mkdir("indexdir")


# Create an index in the directory indexdr (the directory must already exist!)
ix = create_in("indexdir", schema)
writer = ix.writer()

# ------ crawler skeleton ------------------------------------------

# where to start crawling
root = "http://info.cern.ch/hypertext/WWW"
start_url = "http://info.cern.ch/hypertext/WWW/TheProject.html"

# what to crawl next:
agenda = [start_url]

max_pages = 200

while agenda and len(visited) < max_pages:
    url = agenda.pop()
    if url in visited:
        continue
    visited.add(url)

    # Get the page
    try:
        r = requests.get(
        url,
        headers={"User-Agent": "AIWebPageCheck/1.0"},
        timeout=5,
    )
    except requests.RequestException as e:
        print("Could not access:", url)
        print("Error:", e)
        continue

    # Check the status code and skip if not 200 OK
    # print("Get", r.status_code, r.url)
    if r.status_code != 200:
        continue

    # only read html pages 
    if "text/html" not in r.headers.get("Content-Type", ""):
        continue

    # Parse the page and find all links
    soup = BeautifulSoup(r.content, "html.parser")
    for link in soup.select("a[href]"):
        # Get the absolute URL of the link, and remove any fragment
        target, _ = urldefrag(urljoin(r.url, link["href"]))
        if (target == root or target.startswith(root + "/")) and target not in visited:
            # print("Found ", target) # !! delete after testing !!
            agenda.append(target)

    # writer add document (create new file for exactly one crawled web page)
    # variable for writer 
    p_url = r.url
    p_title = soup.title.get_text(strip=True) if soup.title else ""
    p_text = soup.get_text().lower()  # convert to lower case for better search results

    print("GEFUNDENER TITEL:", repr(p_title)) #später löschen

    # add
    writer.add_document(url=p_url, title=p_title, content=p_text)

# writer commit (add document to indexdir)
writer.commit()