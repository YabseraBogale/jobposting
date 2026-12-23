# track by h3 from index 0 to 49
from bs4 import BeautifulSoup

from requests import get

url = "https://etcareers.com/s/it-jobs-in-ethiopia"
try:
    req = get(url)
    if req.status_code == 200:
        parse = BeautifulSoup(req.content, "html.parser")
        result = parse.find_all(
            "li",
        )
        for data in result:
            link = data.find_all("a")
            for l in link:
                print(l["href"])

    else:
        print("Error with code", req.status_code)


except Exception as e:
    print(e)
