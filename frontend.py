from whoosh import index
from whoosh.qparser import QueryParser

from flask import Flask, request, render_template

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

    with ix.searcher() as searcher:#
        print("Number of indexed pages:", searcher.doc_count())
    #  for clean in search_words_clean:

        # find entries with the input words and save them into an array
        query = QueryParser("content", ix.schema).parse(search_string)
        results = searcher.search(query)
        return[r["url"] for r in results]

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

    return render_template("results.html", results=matches)

if __name__ == "__main__":
    app.run(debug=True)

# # ------ searching  ------------------------------------------------

# # word input & cleaning
# in_word = request.args.get("q")
# search_words = in_word.split()
# for word in search_words:
#     zwischen = word.strip(special_chars)
#     if zwischen != "":
#         search_words_clean.append(zwischen)


# # processing & output
# matches = search(search_words_clean)

# if matches != []:
#     print("Found", len(matches), "matches for:", search_words_clean)
#     for m in matches:
#         # print("Fertig gecrawlt. Besuchte Seiten:", len(visited), "| Treffer:", matches) # TEST !!
#         print (m)
# else:
#     print("No matches found for:", search_words_clean)
    

