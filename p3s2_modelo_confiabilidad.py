"""Escenario sintético. Semanas 9 a 12 reservadas para validación."""
import json
import numpy as np
from scipy.optimize import curve_fit

MODULOS={
 'Búsqueda':([4,7,10,12,14,15,16,17,18,19,19,20],4,.45),
 'Pedidos':([3,6,8,10,11,12,13,14,14,15,16,16],1,.35),
 'Filtros':([5,9,12,15,17,19,21,22,23,24,25,26],3,.20)}
def modelo_estocastico(t,a,b):
    return a*(1-np.exp(-b*t))
def modelo_logaritmico(t,a,b):
    return a*np.log1p(b*t)
def predecir(nombre,datos):
    y,c,u=datos
    def ajustar(n):
        t=np.arange(1,n+1)
        return [curve_fit(f,t,y[:n],p0=(20,.15),bounds=(0,np.inf))[0]
                for f in (modelo_logaritmico,modelo_estocastico)]
    def incrementos(t,params):
        return np.array([f(t,*p)-f(t-1,*p) for f,p in zip((modelo_logaritmico,modelo_estocastico),params)])
    factor=(1+.05*(c-2))*(1+u-1/3)
    test=incrementos(np.arange(9,13),ajustar(8)).mean(axis=0)*factor
    real=np.diff(y[7:])
    params=ajustar(12)
    l,g=incrementos(13,params)
    tasa=(l+g)*factor/2
    return dict(modulo=nombre,log=l,exp=g,esperanza=tasa,R=np.exp(-tasa),
                MAE=np.mean(abs(test-real)),MAE_base=np.mean(abs(real-1)),
                complejidad=c,uso=u,serie=y,ajuste=np.array(params).tolist(),validacion=test.tolist())
if __name__=='__main__':
    salida=[predecir(k,v) for k,v in MODULOS.items()]
    print(salida)
    with open('modelo.json','w') as f:
        json.dump(salida,f,indent=2,allow_nan=False)
