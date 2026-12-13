"""Auditoría independiente de las salidas de la evaluación."""
import json,itertools
from pathlib import Path

def leer(nombre):
    return json.loads(Path(nombre+'.json').read_text(encoding='utf8'))

c=leer('combinatoria')
campos=['vehiculo','pago','minutos','cliente','tarifa']
def firma(x):
    return tuple(x[k] for k in campos)
reserva=list(map(firma,c['casos']))
assert not set(reserva).intersection(map(firma,c['historial']))
assert len(set(reserva))==36
conteo=0
for i,j in itertools.combinations(range(5),2):
    vistos={(a[i],a[j]) for a in reserva}
    assert len(vistos)==[6,5,6,3,3][i]*[6,5,6,3,3][j]
    conteo+=len(vistos)
assert conteo==207
m=leer('metricas')
assert len(m['ejecucion'])==9 and all(x['estados']==['passed']*5 for x in m['ejecucion'])
assert len(leer('evidencias/etapas'))==8 and all(x['estado']=='OK' for x in leer('evidencias/etapas'))
assert all(len(x)==10 for x in leer('comparacion')['datos'].values())
assert all(0<=x['R']<=1 and len(x['validacion'])==4 for x in leer('modelo'))
print('OK | 207 pares | 36 casos independientes de entrenamiento | 45 pruebas | 8 etapas | 3 módulos')

