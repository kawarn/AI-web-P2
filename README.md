# AI-web-P2

## Task

The Task was to create a search engine like google were you can search sometihing and as a response get websites that include the words searched.

## First Steps / crawler

For that we first build a crawler using BeautifulSoup, which from a given root searches the links extending from there and scans the content for the search words. 
To work properly it than saves the links already searched, so to not go in circles.
Than we check the status code, limit the links scand and only allow html sites so that we dont get an error later.
Originaly we also prepared the search words in the crawler, but latter moved that into the main programm.
From the Links found we extract the url, the title and the content, to single them out and also to display them later.

## Main Programm

After the crawler worked, we startet to look at the controlling part, the main.py. There we first worked with a fixed input which we later changed to an input trough the html frontend. There the search words get seperated, and stript of any extra characters or spaces, so that we can search for every word individualy in the sites provided by the crawler. 