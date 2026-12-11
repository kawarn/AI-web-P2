# AI-web-P2

## Worked on by:

- Karolina Warnecke
- Lando Roth

## Task

The Task was to create a search engine simmilar to google were you can search something and as a response get websites that include the words searched.

## First Steps / crawler

For that, we first build a crawler using BeautifulSoup, which searches the links extending from a given root and scans the content for the search words. 
To work properly it saves the links already searched, so to not go in circles. The Links and their content are than saved by the whoosh index.
We check the status code, limit the links scanned and only allow html sites so that we dont get an error later.
Originally we also prepared the search words in the crawler, but later moved that into the main programm.
From the links found we extract the url, title and content, to single them out and also to display them later.

## Main Programm

With our crawler working, we startet developing the controlling part - the main.py. There we initially worked with a fixed input which we later exchanged with an user input through the html frontend. There the search words get seperated, and stripped of any extra characters or spaces, so that we can search for every word individually in the sites provided by the crawler. 
To perform the searches, we use the Whoosh library (https://whoosh.readthedocs.io/en/latest/searching.html). The crawler stores the URLs, titles and content of the collected websites in an index called indexdir. The main program then opens the index and uses a search function to search for the entered words. Whoosh finds matching websites, and we collect their URLs and titles in a list to display them later in the html results page.

## HTML frontend

After the crawler is run, we get a Link to the html start page, which just receives the user input in a more userfriendly way.
For the HTML pages we mainly orientated us from the examples given and worked from there. To connect the search function with the user frontend, we used Flask (https://flask.palletsprojects.com/en/stable/tutorial/templates/). 
In the start page, we added a button to start the search, centered and zoomed in on the page and at last inserted the returned word (which we get back from the result page) into the search bar.
After the search words are given, the main programm processes the words and than opens the result page. There the result links are represented, with the website-title as a header and the belonging link below. 

To the result page we also added style elements and some things to make it more userfriendly : 
- margin at the bottom, to seperate the individual links
- margin at the top of the page, to seperate the links a bit from the title of the page
- a "back to search" button, to allow going back to the start page
- display the user input as a link, which brings them back to the start page (so the user is able to correct spelling without putting in every word again)
