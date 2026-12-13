const fs=require('fs');
global.busquedaBinaria=require('./p1s2_busqueda_avanzada.spec').busquedaBinaria;
const medir=require('./defectos');
const filas=fs.readFileSync('casos_sin_codigo.csv','utf8').trim().split(/\r?\n/).slice(1);
const salida={};
function registrar(nombre,a,v,r,j){
  const inicio=performance.now();
  const [x,d]=medir(a,v,r);
  if(j)expect(x).toBe(r);
  if(x!==r)throw Error(nombre);
  salida[nombre]=[performance.now()-inicio,d];
}
const j=process.argv.includes('--jasmine');
if(j){
  const runner=new (require('jasmine'))();
  // Registrar los casos en el entorno Jasmine recién creado.
  runner.exitOnCompletion=false;
  runner.env.clearReporters();
  runner.env.addReporter({jasmineDone:r=>{
    console.log(JSON.stringify(salida));
    if(r.overallStatus!=='passed')process.exitCode=1;
  }});
  for(const fila of filas){
    const [n,l,v,r]=fila.split(';');
    it(n,()=>registrar(n,l?l.split(' ').map(Number):[],+v,+r,true));
  }
  runner.env.execute();
}else{
  for(const fila of filas){
    const [n,l,v,r]=fila.split(';');
    registrar(n,l?l.split(' ').map(Number):[],+v,+r,false);
  }
  console.log(JSON.stringify(salida));
}
