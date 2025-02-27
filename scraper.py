import yaml
from driver import *
import json 

base_url = "https://www.marathonbet.com/en/?cppcids=all&liveTab=sport26418"
def get_reactData():
    html , status = get_html(base_url)
    if status != 200:
        print('Error: ', status)
        exit()
    website_base_data = Soup(html)
    # extract variable "reactData" from the script tag
    react_data = website_base_data.find_all('script', type='text/javascript')
    react_data = []
    for script in website_base_data.find_all('script', type='text/javascript'):
        if 'reactData' in script.text:
            react_data.append(script)
            break
    if len(react_data) == 0:
        print('Error: reactData not found')
        return None
    react_data = react_data[0].text.split('reactData = ')[1]
    react_data = react_data.split(';\n')[0]
    react_data = json.loads(react_data)
    return react_data


