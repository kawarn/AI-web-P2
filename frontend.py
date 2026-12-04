from flask import Flask, request, render_template
import crawler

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
    matches = crawler.search(query.split())
    return render_template("results.html", results=matches)