"""Parqueadero AA2. Fallos sembrados en una versión de laboratorio."""
import json, random, itertools as it
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
FACTORES=dict(vehiculo="automóvil SUV motocicleta camioneta furgoneta camión".split(),
 pago="efectivo débito crédito transferencia QR".split(), minutos=[30,60,120,240,480,1440],
 cliente="regular abonado corporativo".split(), tarifa="normal preferencial promocional".split())
universo=list(it.product(*FACTORES.values()))
def pares(c):
    return set(it.combinations(enumerate(c),2))
def generar_pairwise():
    candidatos={c:pares(c) for c in universo}
    faltan=set().union(*candidatos.values())
    assert len(faltan)==207
    salida=[]
    while faltan:
        c=max(candidatos,key=lambda x:len(candidatos[x]&faltan))
        faltan-=candidatos.pop(c)
        salida.append(dict(zip(FACTORES,c)))
    assert len(set().union(*(pares(tuple(c.values())) for c in salida)))==207
    return salida

def riesgo(c):
    # Mayor exposición económica, conciliación externa y descuentos.
    return (.4*(c['minutos']>=480)+.3*(c['pago'] in ['QR','transferencia'])
            +.2*(c['tarifa']!='normal')+.1*(c['vehiculo']=='camión'))

def ensayo(c):
    base=c['minutos']/60
    esperado=base*dict(normal=1,preferencial=.8,promocional=.7)[c['tarifa']]
    # Versión defectuosa: pierde descuentos QR y trunca estancias de un día.
    obtenido=base if c['pago']=='QR' else esperado
    return int((0 if base==24 else obtenido)!=esperado)

def priorizar(casos):
    reserva={tuple(c.values()) for c in casos}
    muestra=random.Random(34).sample([x for x in universo if x not in reserva],600)
    historial=[dict(zip(FACTORES,x)) for x in muestra]
    y=[ensayo(c) for c in historial]
    v=DictVectorizer()
    modelo=LogisticRegression(max_iter=2000).fit(v.fit_transform(historial),y)
    prob=modelo.predict_proba(v.transform(casos))[:,1]
    filas=sorted([dict(c,riesgo=riesgo(c),probabilidad=p,prioridad=.6*p+.4*riesgo(c),fallo=ensayo(c))
                  for c,p in zip(casos,prob)],key=lambda c:-c['prioridad'])
    return dict(casos=filas,pares=207,total=len(universo),auc=roc_auc_score([f['fallo'] for f in filas],prob[[casos.index({k:f[k] for k in FACTORES}) for f in filas]]),
                historial=[dict(c,fallo=t) for c,t in zip(historial,y)])
if __name__=='__main__':
    datos=priorizar(generar_pairwise())
    print(len(datos['casos']),datos['auc'],datos['casos'][0])
    with open('combinatoria.json','w',encoding='utf8') as f:
        json.dump(datos,f,ensure_ascii=False,indent=2)
