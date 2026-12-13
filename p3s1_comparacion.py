"""Comparación emparejada. Los tiempos humanos son escenarios editables."""
import csv,json,subprocess,time
from pathlib import Path
from selenium import webdriver
from scipy import stats
import numpy as np

def roi(dev,mant):
    costo=dev+6*mant
    return (6*4*1-costo)/costo  # 4 ciclos/mes, un minuto manual por caso

def navegador():
    opciones=webdriver.ChromeOptions()
    opciones.add_argument('--headless')
    resultados={}
    with webdriver.Chrome(options=opciones) as d:
        d.get(Path('ensayo.html').resolve().as_uri())
        with open('casos_sin_codigo.csv',encoding='utf8') as f:
            for n,l,v,r in list(csv.reader(f,delimiter=';'))[1:]:
                a=list(map(int,l.split()))
                t=time.perf_counter()
                campo=d.find_element('id','datos')
                campo.clear()
                campo.send_keys(json.dumps([a,int(v),int(r)]))
                d.find_element('tag name','button').click()
                x,fallas=json.loads(d.find_element('tag name','output').text)
                assert x==int(r)
                resultados[n]=[(time.perf_counter()-t)*1000,fallas]
    return resultados

if __name__=='__main__':
    datos={k:json.loads(subprocess.check_output(['node','csv.js',*args])) for k,args in [('CSV',[]),('Jasmine',['--jasmine'])]}
    datos['Selenium']=navegador()
    nombres=list(datos['CSV'])
    resumen=[]
    series=[]
    for (k,filas),(dev,mant) in zip(datos.items(),[(3,1),(6,1.5),(10,3)]):
        tiempos=[filas[n][0] for n in nombres]
        series.append(tiempos)
        matriz=[filas[n][1] for n in nombres]
        assert matriz==[datos['CSV'][n][1] for n in nombres]
        rho=stats.spearmanr(tiempos,list(map(sum,matriz))).statistic
        resumen.append(dict(tecnica=k,media_ms=np.mean(tiempos),varianza=np.var(tiempos,ddof=1),
            rho=rho,detectados=int(np.max(matriz,axis=0).sum()),dev_sim_min=dev,mant_sim_min_mes=mant,roi_proyectado=roi(dev,mant)))
    q,p=stats.friedmanchisquare(*series)
    salida=dict(resumen=resumen,Friedman=q,p=p,alfa=.05)
    print(salida)
    Path('comparacion.json').write_text(json.dumps(dict(**salida,datos=datos),indent=2,allow_nan=False))
