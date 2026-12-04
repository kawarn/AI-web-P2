# from whoosh.fields import *
from whoosh import index
from whoosh.qparser import QueryParser

from flask import Flask, request, render_template
# import crawler

# ----- variables -------------------------------------------------
in_word = "web"
search_words = []
search_words_clean = []
special_chars = '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~„“”‚‘’–—…«»'
ix = index.open_dir("indexdir")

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
    query = request.args.get("q")
    if not query:
        return render_template("results.html", results=[])
    matches = search(query.split())
    return render_template("results.html", results=matches)