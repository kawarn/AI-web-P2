# ------ imports ---------------------------------------------------

import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin
# from whoosh import index
import os, os.path
from whoosh.index import create_in
from whoosh.fields import *
from whoosh.qparser import QueryParser
# from flask import Flask, request, render_template

# ------ variables -------------------------------------------------

in_word = "web"
search_words = []
search_words_clean = []
special_chars = '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~„“”‚‘’–—…«»'
lists = []
wordsandlists = []
visited = set()

# ------ functions -------------------------------------------------

# search function
def search (words):
    if not words:
        return []

    search_string = " ".join(words)

    with ix.searcher() as searcher:
    #  for clean in search_words_clean:

        # find entries with the input words and save them into an array
        query = QueryParser("content", ix.schema).parse(search_string)
        results = searcher.search(query)
        return[r["url"] for r in results]
    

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
root = "https://info.cern.ch/hypertext/WWW"
start_url = "http://info.cern.ch/hypertext/WWW/TheProject.html"

# what to crawl next:
agenda = [start_url]

# agenda = [root] # what to crawl next

while agenda:
    url = agenda.pop()
    if url in visited:
        continue
    visited.add(url)

    # Get the page
    r = requests.get(
        url,
        headers={"User-Agent": "AIWebPageCheck/1.0"},
        timeout=15,
    )

    # Check the status code and skip if not 200 OK
    print("Get", r.status_code, r.url)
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
            print("Found ", target) # !! delete after testing !!
            agenda.append(target)

    # writer add document (create new file for exactly one crawled web page)
    # variable for writer 
    p_url = r.url
    p_title = soup.title.string if (soup.title and soup.title.string) else ""
    p_text = soup.get_text()

    # add
    writer.add_document(url=p_url, title=p_title, content=p_text)

# writer commit (add document to indexdir)
writer.commit()

# ------ searching  ------------------------------------------------

# word input & cleaning
search_words = in_word.split()
for word in search_words:
    zwischen = word.strip(special_chars)
    if zwischen != "":
        search_words_clean.append(zwischen)


# processing & output
matches = search(search_words_clean)

for m in matches:
    # print("Fertig gecrawlt. Besuchte Seiten:", len(visited), "| Treffer:", matches) # TEST !!
    print (m)

# # ------ flask app -------------------------------------------------

# # create a Flask app
# app = Flask(__name__)

# # define the routes for the app
# @app.route("/")
# def index():
#     return render_template("start.html")

# # defines the route for the search page
# @app.route("/search")
# def r_search():
#     query = request.args.get("q")
#     if not query:
#         return render_template("results.html", results=[])
#     matches = search(query.split())
#     return render_template("results.html", results=matches)