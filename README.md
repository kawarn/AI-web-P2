# AI-web-P2

## Worked on by:

Karolina Warnecke
Lando Roth

## Task

The Task was to create a search engine simmilar to google were you can search sometihing and as a response get websites that include the words searched.

## First Steps / crawler

For that we first build a crawler using BeautifulSoup, which from a given root searches the links extending from there and scans the content for the search words. 
To work properly it than saves the links already searched, so to not go in circles. The Links and their content are than safet by the whoosh index.
Than we check the status code, limit the links scand and only allow html sites so that we dont get an error later.
Originaly we also prepared the search words in the crawler, but latter moved that into the main programm.
From the Links found we extract the url, the title and the content, to single them out and also to display them later.

## Main Programm

After the crawler worked, we startet developing the controlling part, the main.py. There we initially worked with a fixed input which we later exchanged with a user input trough the html frontend. There the search words get seperated, and stript of any extra characters or spaces, so that we can search for every word individualy in the sites provided by the crawler. 
To perform the searches, we use the Whoosh library. The crawler stores the URLs, titles and content of the collected websites in an index called indexdir. The main program then opens the index and uses a search function to search for the entered words. Whoosh finds matching websites, and we collect their URLs and titles in a list to display them later in the html results page.

## HTML frontend

The start html is started after the crawler, and just resives the user input in a more userfriendly way.
For the HTML pages we maily orientated us from the examples given and worked from there. To connect the search function with the user frontend, we used Flask. 
In the start page, we added a button to start the search, centered and zoomed in on the page and at last worked in the returned word from the result page into the search bar.
After the search words are given, the main programm processes the words and than opens the result page.
There the matching links are represented with the titel of the page it links to at header. 
To the result page we also added style elements, like margin at the bottom to seperate the individual links and the top to seperate it a little from the tittle of the page. We also added a back to search button, so to allow going back to the start page. We also displayed the words searched by the user as a button, so that when the user clicks on them, he goes back to the start page, to for example correct spelling without having to put in everything again.

