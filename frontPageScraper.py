from bs4 import BeautifulSoup as BS

def getSchools() -> dict:
    schools = {}
    with open("frontPage.txt", "r", encoding="utf-8") as f:
        html = f.read()

    soup = BS(html, "html.parser")
    aList = soup.find_all("a", class_="DetailCardHighSchools__AnchorStyled-zfywu8-7 gXAAll")

    for link in aList:
        schools[link.string] = link["href"]
    return schools
