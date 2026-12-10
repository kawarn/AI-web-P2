from whoosh import index
from whoosh.qparser import QueryParser
import subprocess
import sys
import os

from flask import Flask, request, render_template

# ----- Crawler einmal starten -------------------------------------
if not os.path.exists("indexdir") or not os.listdir("indexdir"):
    print("Starting crawler...")

    try:
        subprocess.run([sys.executable, "crawler.py"], check=True)
        print("Crawler finished!")
    except subprocess.CalledProcessError:
        print("Crawler failed! Frontend will not start.")
        exit()

    print("Crawler finished!")

# ----- variables --------------------------------------------------

search_words = []
special_chars = '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~„“”‚‘’–—…«»'
ix = index.open_dir("indexdir")

# ------ functions -------------------------------------------------

# search function
def search (words):
    if not words:
        return []

    search_string = " ".join(words)

    with ix.searcher() as searcher:
        print("Number of indexed pages:", searcher.doc_count())
    #  for clean in search_words_clean:

        # find entries with the input words and save them into an array
        query = QueryParser("content", ix.schema).parse(search_string)
        results = searcher.search(query, limit = 30)

        matches = []
        for r in results:
            matches.append({
                "url": r["url"],
                "title": r["title"]
            })

        return matches
   
# ------ flask app -------------------------------------------------

# create a Flask app
app = Flask(__name__)

# define the routes for the app
@app.route("/")
def index():
    return render_template("start.html")

# defines the route for the search page
@app.route("/search")
def r_search():
    print("DIE SUCHROUTE WURDE AUFGERUFEN!")

    # Input aus HTML auslesen
    query = request.args.get("q", "")

    # Input aufteilen
    search_words = query.split()

    search_words_clean = []

    for word in search_words:
        zwischen = word.strip(special_chars)
        if zwischen != "":
            search_words_clean.append(zwischen.lower())

    # Suche ausführen
    matches = search(search_words_clean)

    return render_template("results.html", results=matches, search_words_clean=search_words_clean)

if __name__ == "__main__":
    app.run(debug=True)
   

