function busquedaBinaria(arreglo, objetivo) { // AA1, intervalo cerrado
  let izquierda = 0; // primer candidato
  let derecha = arreglo.length - 1; // último candidato
  while (izquierda <= derecha) { // aún hay candidatos
    const medio = Math.floor((izquierda + derecha) / 2); // pivote inferior
    if (arreglo[medio] === objetivo) return medio; // coincidencia
    if (arreglo[medio] < objetivo) izquierda = medio + 1; // descarta izquierda
    else derecha = medio - 1; // descarta derecha
  }
  return -1; // intervalo vacío
}
// Stryker disable all
if(typeof module!=='undefined') module.exports={busquedaBinaria};
if(typeof describe==='function'){
  const fc=require('fast-check');
  function conContrato(a,v,f=busquedaBinaria){
    if(!Array.isArray(a)||!Number.isFinite(v)||Array.from(a).some((x,i)=>!Number.isFinite(x)||x<a[i-1])) throw Error('entrada');
    const r=f(a,v);
    if(r===-1?a.includes(v):!Number.isInteger(r)||a[r]!==v) throw Error('salida');
    return r;
  }
  const numero=fc.integer({min:-50,max:50});
  const lista=fc.array(numero).map(a=>a.sort((x,y)=>x-y));
  const opciones={numRuns:500,seed:34};
  it('equivale a búsqueda lineal',()=>fc.assert(fc.property(lista,numero,(a,x)=>(conContrato(a,x)!==-1)===a.includes(x)),opciones));
  it('encuentra inserción',()=>fc.assert(fc.property(lista,numero,(a,x)=>conContrato([...a,x].sort((u,v)=>u-v),x)>=0),opciones));
  it('rechaza entradas',()=>{
    for(const a of [null,[2,1],[NaN],['1'],Array(2)]) expect(()=>conContrato(a,1)).toThrowError('entrada');
    expect(()=>conContrato([],Infinity)).toThrow();
  });
  it('detecta falsos negativos y positivos',()=>{
    expect(()=>conContrato([1],1,()=>-1)).toThrow();
    expect(()=>conContrato([],1,()=>0)).toThrow();
    expect(conContrato([],2)).toBe(-1);
    expect(conContrato([2,2],2)).toBeGreaterThanOrEqual(0);
  });
}
