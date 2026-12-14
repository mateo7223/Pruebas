import json
from pathlib import Path
from selenium import webdriver
import p2s2_pipeline as p
p.dashboard(json.load(open('evidencias/etapas.json')))
o=webdriver.ChromeOptions()
o.add_argument('--headless')
o.add_argument('--window-size=1450,1020')
with webdriver.Chrome(options=o) as d:
    d.get(Path('dashboard.html').resolve().as_uri())
    assert not d.find_elements('css selector','nav,input,button,small,#kpi')
    sections=d.find_elements('tag name','section')
    assert len(sections)==7
    for i,(s,n) in enumerate(zip(sections,[8,1,11,7+2,26,3,3])):
        assert len(s.find_elements('css selector','tbody tr'))==n
        if i in (0,4,6):
            if i: d.execute_script("arguments[0].scrollIntoView()",s)
            d.save_screenshot(f'evidencias/panel{i}.png')
        print(s.find_element('tag name','h2').text,n)
    assert 'CP-16' in sections[4].find_elements('css selector','tbody tr')[11].text
    col=sections[0].find_elements('tag name','th')[1]
    for desc in (False,True):
        col.click()
        values=[float(v.text.replace(',','.')) for v in sections[0].find_elements('css selector','tbody td:nth-child(2)')]
        assert values==sorted(values,reverse=desc)
    assert not d.get_log('browser')
