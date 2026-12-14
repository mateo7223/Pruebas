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
 for i,b in enumerate(d.find_elements('tag name','button')):
    b.click()
    print(b.text,len(d.find_elements('tag name','tr')))
    if i in [0,4,6]: d.save_screenshot(f'evidencias/panel{i}.png')
    if i==4:
        d.find_element('tag name','input').send_keys('Tecnología')
        assert 1<len(d.find_elements('tag name','tr'))<27
for f in ['comparacion','modelo','metricas']:
 x=json.load(open(f+'.json'))
 if f=='comparacion':print(x['resumen'],x['p'],x['Friedman'])
 elif f=='modelo':print([[round(a[k],3) for k in ['log','exp','esperanza','R','MAE','MAE_base']] for a in x])
 else:print([(a['prueba'],a['tiempo_ms']) for a in x['ejecucion']])
