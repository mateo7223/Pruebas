// Parte 1 · Sección 3: métricas avanzadas de calidad de las pruebas.
// Complejidad ciclomática por prueba, pruebas inestables (flaky), tiempo de ejecución y relación cobertura/defectos.
// Ejecutar: node p1s3_metricas.js   (antes: npm run cobertura y npm run mutacion)
const fs = require('fs'); // leer y escribir archivos


const ARCHIVOS = ['p1s1_framework_hibrido.spec.js', 'p1s2_busqueda_avanzada.spec.js']; // pruebas a medir
const REPETICIONES = 5; // veces que se ejecuta cada suite para detectar inestabilidad

// ---------------- 1. Complejidad ciclomática por prueba ----------------
function complejidadPorPrueba(archivo) {
  const ast=require('espree').parse(fs.readFileSync(archivo,'utf8'),{ecmaVersion:'latest'});
  const filas=[];
  function visitar(n,cb){
    if(!n||typeof n!=='object')return;
    cb(n);
    Object.values(n).forEach(x=>visitar(x,cb));
  }
  visitar(ast,n=>{
    if(n.type!=='CallExpression'||n.callee.name!=='it')return;
    let ciclomatica=1;
    visitar(n.arguments[1],x=>{
      if(['IfStatement','ForOfStatement','WhileStatement','LogicalExpression','ConditionalExpression','CatchClause','ForStatement'].includes(x.type))ciclomatica++;
    });
    filas.push({archivo,prueba:n.arguments[0].value??'cadena (plantilla)',ciclomatica});
  });
  return filas;
}

async function ejecutarVarias() {
  const historial = {}; // nombre de la prueba → { estados: [], tiempos: [] }
  for (let i = 0; i < REPETICIONES; i++) { // repite la suite
    const ronda=JSON.parse(require('child_process').execFileSync(process.execPath,['ronda.js']));
    for(const r of ronda){
      const h=historial[r.nombre]??={estados:[],tiempos:[]};
      h.estados.push(r.estado);
      h.tiempos.push(r.ms);
    }
  }
  return Object.entries(historial).map(([prueba,{estados,tiempos}])=>{
    if(estados.length!==REPETICIONES)throw Error(prueba);
    return {prueba,inestable:new Set(estados).size>1,fallas:estados.filter(x=>x!=='passed').length,tiempo_ms:tiempos.reduce((a,b)=>a+b)/REPETICIONES,estados,tiempos};
  });
}
function coberturaVsDefectos(){
  const c=require('./coverage/coverage-summary.json');
  return Object.entries(require('./reports/mutation/mutation.json').files).map(([archivo,f])=>{
    const {lines,branches}=Object.entries(c).find(([k])=>k.endsWith(archivo))[1];
    const estados={Killed:0,Timeout:0,Survived:0,Ignored:0,NoCoverage:0};
    for(const m of f.mutants) estados[m.status]=(estados[m.status]??0)+1;
    const detectados=estados.Killed+estados.Timeout;
    const evaluados=detectados+estados.Survived+estados.NoCoverage;
    if(!evaluados)throw Error('Sin mutantes evaluados');
    return {archivo,lineas:lines.pct,ramas:branches.pct,...estados,puntaje:100*detectados/evaluados};
  });
}
(async () => {
  const metricas = {
    complejidad: ARCHIVOS.flatMap(complejidadPorPrueba),
    ejecucion: await ejecutarVarias(),
    cobertura_vs_defectos: coberturaVsDefectos(),
  };
  fs.writeFileSync('metricas.json', JSON.stringify(metricas, null, 2)); // lo usa el dashboard
  console.log(metricas);
  if (!metricas.complejidad.length || !metricas.ejecucion.length) { 
    console.error('Faltan métricas por implementar');
    process.exit(1);
  }
})();

