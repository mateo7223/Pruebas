function busquedaBinaria(arreglo, objetivo) { // AA1, intervalo cerrado
  let izquierda = 0; // primer candidato
  let derecha = arreglo.length - 1; // último candidato
  while (izquierda <= derecha) { // aún hay candidatos
    const medio = Math.floor((izquierda + derecha) / 2); // pivote inferior
    const actual = arreglo[medio]; // una lectura por iteración
    if (actual < objetivo) izquierda = medio + 1; // descarta izquierda
    else if (actual === objetivo) return medio; // conserva el pivote de AA1
    else derecha = medio - 1; // descarta derecha
  }
  return -1; // intervalo vacío
}
// Stryker disable all
if(typeof module!=='undefined') module.exports={busquedaBinaria};
if(typeof describe==='function'){
  const fc=require('fast-check');
  function validarEntrada(a,v){
    if(!Array.isArray(a)||!Number.isFinite(v)) throw Error('entrada');
    if(Array.from(a).some((x,i)=>!Number.isFinite(x)||x<a[i-1])) throw Error('entrada');
  }
  function validarSalida(a,v,r){
    if(r===-1){
      if(a.includes(v)) throw Error('salida');
    }else if(!Number.isInteger(r)||a[r]!==v) throw Error('salida');
  }
  // Observa únicamente el algoritmo, sin contar la validación lineal.
  function vigilar(a){
    let restantes=Math.ceil(Math.log2(a.length+1));
    return new Proxy(a,{get(datos,k){
      if(k==='length') return datos.length;
      if(!Object.hasOwn(datos,k)) throw RangeError('índice fuera de rango');
      if(--restantes<0) throw Error('se excedió el límite de lecturas');
      return datos[k];
    }});
  }
  function conContrato(a,v,f=busquedaBinaria){
    validarEntrada(a,v);
    const r=f(vigilar(a),v);
    validarSalida(a,v,r);
    return r;
  }
  it('respeta límites y reconoce el pivote',()=>{
    expect(busquedaBinaria(vigilar([]),1)).toBe(-1);
    expect(busquedaBinaria(vigilar([4]),4)).toBe(0);
    expect(busquedaBinaria(vigilar([1,3,5]),3)).toBe(1);
    expect(()=>vigilar([])[0]).toThrowError(RangeError);
    const una=vigilar([7]);
    expect(una[0]).toBe(7);
    expect(()=>una[0]).toThrowError('se excedió el límite de lecturas');
  });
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
