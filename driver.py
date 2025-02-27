
import requests
from bs4 import BeautifulSoup
# configure the driver to use headless Chrome
import json 
def get_html(url):
    response = requests.get(url=url, headers={'User-Agent': 'Mozilla/5.0'})
    if response.status_code == 200:return response.text , response.status_code
    else:return None , response.status_code
    
def Soup(html): return BeautifulSoup(html, 'html.parser')


def get_match_odds(match_html):
    soup = Soup(match_html)
    match_info =  {}
    match_odds = {}
    table = soup.select_one("div > div > div.coupon-row")
    if table is None:
        return None
    match_info['uid'] = table['data-event-treeid']
    match_info['label'] = table['data-event-name']
    match_info['url'] = "/en/live/" + table['data-event-treeid']
    
    match_info["team-x"] = table.select_one("table > tbody > tr:nth-child(1) > td:nth-child(2) > div.member-names-view > span:nth-child(1) > span").text.strip()
    match_info["team-y"] = table.select_one("table > tbody > tr:nth-child(1) > td:nth-child(2) > div.member-names-view > span:nth-child(2) > span:nth-child(2)").text.strip()
    match_info["score"] = table.select_one("table > tbody > tr:nth-child(1) > td:nth-child(2) > div.score-and-time > span.score-state").text.strip()
    match_info["match_time"] = table.select_one("table > tbody > tr:nth-child(1) > td:nth-child(2) > div.score-and-time > span.time").text.strip()
    match_results = table.select_one(" table > tbody > tr:nth-child(2) > td.coefficients > table > tbody > tr.coefficients-row")
    for result in match_results.select("td.price" ):
        match_odds[clean_text( result.select_one("span.left-simple").text)] = clean_text( result.select_one("span.right-simple").text)
    match_info['odds']={"match_results": match_odds}
    sub_tables = table.select(".market-inline-block-table-wrapper")
    markets_odds = []
    for sub_table in sub_tables:
        market_odds = {}
        market_odds['market_name'] = clean_text(sub_table.select_one("div.name-field").text)
        market_cells = sub_table.select(" table.td-border > tbody > tr:nth-child(1) > th")
        headers = []
        for cell in market_cells:
            if clean_text(cell.text) != "":
                headers.append(clean_text(cell.text))
                
            else:headers.append("condition")  
        market_odds['headers'] = headers
        market_odds['odds'] = [[clean_text(box.text) for box in row.select("td")] for row in sub_table.select("table.td-border > tbody > tr")[1:]]
        markets_odds.append(market_odds)
    match_info['markets'] = markets_odds
        
    return match_info
        
    
# clean text from \n and the long spaces
def clean_text(text):
    text = text.replace("\n" , "").strip()
    while True :
        
        text = text.replace("  " , " ")
        if  "  " not in text:
            break
    return text



