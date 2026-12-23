# track by h3 from index 0 to 49
from bs4 import BeautifulSoup

from requests import get

url = "https://etcareers.com/s/it-jobs-in-ethiopia"
try:
    req = get(url)
    if req.status_code == 200:
        parse = BeautifulSoup(req.content, "html.parser")
        result = parse.find_all("ul", id="places-results")
        for data in result:
            print(data.text)


except Exception as e:
    print(e)
