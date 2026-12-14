"""Auditoría independiente de las salidas de la evaluación."""
import json,itertools
from pathlib import Path

def leer(nombre):
    return json.loads(Path(nombre+'.json').read_text(encoding='utf8'))

c=leer('combinatoria')
campos=['Categoría','Precio máximo','Orden','Disponibilidad','Entrega']
def firma(x):
    return tuple(x[k] for k in campos)
reserva=list(map(firma,c['casos']))
assert not set(reserva).intersection(map(firma,c['historial']))
assert len(set(reserva))==26
conteo=0
for i,j in itertools.combinations(range(5),2):
    vistos={(a[i],a[j]) for a in reserva}
    assert len(vistos)==[5,5,5,2,2][i]*[5,5,5,2,2][j]
    conteo+=len(vistos)
assert conteo==139
m=leer('metricas')
assert len(m['ejecucion'])==11 and all(x['estados']==['passed']*5 for x in m['ejecucion'])
assert len(leer('evidencias/etapas'))==8 and all(x['estado']=='OK' for x in leer('evidencias/etapas'))
assert all(len(x)==10 for x in leer('comparacion')['datos'].values())
assert all(0<=x['R']<=1 and len(x['validacion'])==4 for x in leer('modelo'))
print('OK | 139 pares | 26 casos independientes de entrenamiento | 55 pruebas | 8 etapas | 3 módulos')

import csv
with open('casos_pairwise.csv',encoding='utf-8-sig') as f:
    originales=list(csv.DictReader(f))
orden=sorted(c['casos'],key=lambda x:x['ID'])
assert all(all(x[k]==v for k,v in ref.items()) for ref,x in zip(originales,orden,strict=True))
assert len(c['historial'])==300
for nombre,filas in [('AA2',orden),('Prioridad',c['casos'])]:
    print(nombre, sum(x['fallo'] for x in filas[:10]),'fallos en las primeras diez filas de',sum(x['fallo'] for x in filas),'fallos totales')

mut=m['cobertura_vs_defectos'][0]
assert mut['Survived']==mut['NoCoverage']==0 and mut['Killed']+mut['Timeout']==18
assert mut['puntaje']==100
assert all(leer('evidencias/coverage-summary')['total'][k]['pct']==100 for k in ['branches','statements','lines','functions'])
print('Stryker',mut['Killed'],'por pruebas,',mut['Timeout'],'por tiempo, 0 supervivientes. Cobertura 100 %.')
