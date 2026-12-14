"""Catálogo de AA2. Reproducción y priorización de los casos originales."""
import csv, itertools as it, json, random
from allpairspy import AllPairs
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

FACTORES = {
    "Categoría": ["Libros", "Tecnología", "Hogar", "Ropa", "Deportes"],
    "Precio máximo": ["25000 COP", "50000 COP", "100000 COP", "200000 COP", "Sin límite"],
    "Orden": ["Relevancia", "Precio ascendente", "Precio descendente", "Más recientes", "Mejor valorados"],
    "Disponibilidad": ["En stock", "Todas"],
    "Entrega": ["Domicilio", "Retiro"],
}
universo=list(it.product(*FACTORES.values()))

def generar_pairwise():
    casos=[dict(zip(FACTORES,f)) for f in AllPairs(list(FACTORES.values()))]
    with open('casos_pairwise.csv',encoding='utf-8-sig') as f:
        originales=list(csv.DictReader(f))
    assert casos==[{k:c[k] for k in FACTORES} for c in originales]
    assert len(set().union(*(set(it.combinations(c.items(),2)) for c in casos)))==139
    return casos

def riesgo(c):
    return (.4*(c['Disponibilidad']=='En stock')+.3*(c['Entrega']=='Domicilio')
            +.2*(c['Precio máximo']!='Sin límite')+.1*(c['Categoría']=='Tecnología'))

# Inventario de laboratorio. Cada fila contiene categoría, entrega, precio,
# existencias, fecha relativa, valoración y relevancia.
productos=[(cat,env,p,stock,i,(i*3)%7,(i*5)%9)
           for cat in FACTORES['Categoría'] for env in FACTORES['Entrega']
           for i,p in enumerate([15000,25000,50000,100000,200000,250000])
           for stock in (True,False)]

def consultar(c,defectos=False):
    cat,precio,orden,disp,env=(c[k] for k in FACTORES)
    limite=float('inf') if precio=='Sin límite' else int(precio.split()[0])
    # Dos regresiones controladas: excluir el precio límite a domicilio
    # y ofrecer agotados en retiro de tecnología.
    estricto=defectos and env=='Domicilio'
    omitir=defectos and env=='Retiro' and cat=='Tecnología'
    filas=[p for p in productos if p[0]==cat and p[1]==env
           and (p[2]<limite if estricto else p[2]<=limite)
           and (disp=='Todas' or p[3] or omitir)]
    indice=[6,2,2,4,5][FACTORES['Orden'].index(orden)]
    return sorted(filas,key=lambda x:x[indice],reverse=orden!='Precio ascendente')

def ensayo(c):
    return int(consultar(c)!=consultar(c,True))

def priorizar(casos):
    reserva={tuple(c.values()) for c in casos}
    muestra=random.Random(34).sample([x for x in universo if x not in reserva],300)
    historial=[dict(zip(FACTORES,x)) for x in muestra]
    y=[ensayo(c) for c in historial]
    v=DictVectorizer()
    modelo=LogisticRegression(max_iter=2000).fit(v.fit_transform(historial),y)
    prob=modelo.predict_proba(v.transform(casos))[:,1]
    filas=[dict(ID=f'CP-{i:02}',**c,riesgo=riesgo(c),probabilidad=p,
                prioridad=.6*p+.4*riesgo(c),fallo=ensayo(c))
           for i,(c,p) in enumerate(zip(casos,prob),1)]
    auc=roc_auc_score([f['fallo'] for f in filas],prob)
    return dict(casos=sorted(filas,key=lambda c:-c['prioridad']),pares=139,total=len(universo),
                auc=auc,historial=[dict(c,fallo=t) for c,t in zip(historial,y)])

if __name__=='__main__':
    datos=priorizar(generar_pairwise())
    print(len(datos['casos']),datos['auc'],datos['casos'][0])
    with open('combinatoria.json','w',encoding='utf8') as f:
        json.dump(datos,f,ensure_ascii=False,indent=2)
