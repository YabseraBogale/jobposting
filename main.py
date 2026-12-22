# track by h3 from index 0 to 49
from bs4 import BeautifulSoup

from requests import get

url = "https://etcareers.com/s/it-jobs-in-ethiopia"
try:
    req = get(url)
    print(req.content)

except Exception as e:
    print(e)
